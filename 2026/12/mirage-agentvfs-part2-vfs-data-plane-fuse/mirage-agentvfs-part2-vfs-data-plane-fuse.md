# Mirage AgentVFS 解读（二）：VFS 数据面引擎、FUSE 回环与跨生态挂载

- **Author:** ssldy (@xiangnong111)
- **Published:** 2026-12-23T11:06:20.000Z
- **Source:** https://x.com/xiangnong111/status/2135693482572517630

![Cover](./images/cover.jpg)

---
## Inspiration

这个项目之所以叫 **Mirage（海市蜃楼）**，源于它最核心的设计思路：它实现了一套以 Linux 语法为基础的类操作系统，但并不会给每个 Agent 单独开启一个真实的终端或容器。对 Agent 来说，它看到的是一台完整的终端环境，根目录下挂着本地文件路径、/mcp 服务以及 /s3、/gmail、/slack、/repo 等各类外部路径，输入 ls、grep、cat、cp 就能直接操作。而在底层，宿主机只是在普通进程的用户态里，用 **KB 级内存**（一个 Workspace 约 100 KB，一个 Session 约 10 KB）按需拼出这层视图，云端数据留在原地，没有真实终端的启动与常驻成本。

用极轻的内存去撑起一台“看起来完整”的终端，直接带来高并发与多租户优势——单进程就能挂起上千个权限各异的会话，也省去了云端数据反复同步和过期的麻烦。落到具体实现上，这套数据面引擎需要依次解决几个关键问题：无状态的云端 API 怎么对接 Unix 文件原语、外部原生软件要读本地路径怎么桥接、多租户视图怎么防越权绕过，以及现有的 MCP Server 和远程代码沙箱怎么融入同一棵目录树。

## BaseVFS：砍掉文件句柄的两层抽象与查询下推

翻开 Mirage 数据面的核心基类 [BaseVFS](https://github.com/strukto-ai/mirage/blob/main/python/mirage/vfs/base.py#L57-L70)，最显眼的一处设计是里面压根没有 open() 和 close()，只有直接传路径调用的异步 read(path) 和 write(path, data)。

传统 Linux 系统先通过 open() 拿文件描述符、读写完再 close()，但 Mirage 底层接的 S3、Gmail、Slack 等服务是无状态的 HTTP API，服务端本来就没有文件句柄的概念。单进程同时跑上千个会话时，在中间层硬维护一堆句柄状态只会制造内存开销和泄漏。把打开、读写、关闭压成一次异步调用，既贴合云端请求生命周期，又保留了上层需要的四项契约：树形路径、统一原语、字节流输出，以及标准错误码（不存在报 ENOENT，无权限报 EACCES，不支持报 ENOTSUP）。

在这组极简原语之上，Mirage 拆出了清晰的两层结构：

- **上层命令复用**：ls（readdir + stat）、cat（read）、find（递归 readdir）、cp（源端 read + 目标端 write）全部基于这几个由API包装成的基础命令(readdir、read、write、stat) 组装，不关心底层接的是什么服务；
- **底层适配器按服务扩展**：每接入一个新数据源，只需继承 BaseVFS 实现对应的原语映射，上层几十个命令和管道组合自动可用。

![Figure 1](./images/figure-01.jpg)

挂载外部服务时，在内存里记下顶层前缀(如 /s3、/gmail、/postgres)，所有子路径都在访问时按需生成。不同后端的映射方式分两种：

后端类型
	
代表服务
	
路径与内容映射方式


对象与文件存储
	
AWS S3、阿里云 OSS、Cloudflare R2、MinIO
	
对象 Key 直接拼在挂载前缀后，保留原扩展名；底层统一走 GetObject / PutObject，兼容 S3 协议的多云厂商直接复用 `S3AliasVFS`。


无文件概念的 SaaS 与数据库
	
Gmail、Slack、Google Docs、Postgres
	
按虚拟目录模板组织路径，在 read() 时实时将 API 响应渲染成带后缀的文本文件。

具体看两个例子：

Gmail 适配器（[gmail.py](https://github.com/strukto-ai/mirage/blob/main/python/mirage/vfs/gmail/gmail.py#L29-L48)）把邮件映射成 /gmail/<label>/<yyyy-mm-dd>/<subject>__<id>.gmail.json，带附件时动态展开同名子目录，只有真正读附件路径才拉字节流；

Postgres 则把表映射为 /postgres/<schema>/<table>/rows.jsonl，方便上层直接用 grep 和 jq 按行过滤。

不过，如果只靠 readdir + read 硬扫，遇到大邮箱会出现问题。收件箱里有 20,000 封邮件时执行 grep "发票" /gmail/INBOX，逐封拉下来匹配肯定会撞上限流和超时。BaseVFS 为此留了一组可选的**查询下推（Pushdown）**钩子：files_containing、lines_containing 和 batch_read。像 Gmail、Slack 或自定义数据库这类自带服务端搜索的后端，实现 files_containing() 后，grep 会走下推路径（[grep_pushdown.py](https://github.com/strukto-ai/mirage/blob/main/python/mirage/commands/builtin/grep_pushdown.py)），直接把关键词交给云端原生搜索接口，先筛出命中的几封再精准 read()；普通 S3 或内存盘则自动回退到标准扫描，上层命令写法完全不变。

## 默认纯用户态，必要时再套 FUSE 外壳

默认模式（backend: workspace）下，Mirage 全程跑在普通进程的用户态内存里，不碰 Linux 内核，也不需要 root 权限。macOS、Windows、无特权容器甚至浏览器环境都能直接运行，大约 80% 的**日常检索和文本整理**靠这一层就能跑通。

纯用户态的边界出现在调用**外部原生程序**的时候。一旦脚本里执行 `pandas.read_csv("/s3/raw/orders.csv")`、ffmpeg 转码、pytest 跑测试，或者开发者想用本机 VS Code 打开目录，这些独立进程底层的 open() 系统调用会直接发给操作系统内核——本地磁盘里压根没有内存中的 /s3，内核立刻报 No such file or directory。远程无状态容器也是同理：提前拷几个 GB 数据太慢，把云端 API Key 下发进不可信容器风险太高，都需要文件系统层桥接。

开启 FUSE 挂载到 /mnt/s3 后，原生 /bin/ls /mnt/s3 的调用链会走出一个 **U 型回环**：

![Figure 2](./images/figure-02.jpg)

1. /bin/ls 向 Linux 内核发起标准的 open() 和 getdents64() 系统调用；
2. 内核 VFS 查挂载表，发现 /mnt/s3 归 FUSE 驱动管理，经 /dev/fuse 把请求转发回用户态的 MirageFS；
3. MirageFS 经 MountCore 调到底层 S3VFS.readdir()，向 AWS S3 发起 HTTPS 请求；
4. 云端返回的目录项原路经 /dev/fuse 回到内核，最终打印在终端里。

Mirage 内置的 ls / grep / cat / jq 和宿主机的 /bin/ls 处于完全隔离的执行命名空间：宿主机 bash/zsh 照常走系统 PATH，Mirage 不修改宿主环境；Agent 在虚拟终端里输入的命令由虚拟 Shell 按优先级分派（先过 Policy，再判断沙箱路由，再走内置命令或 Virtual CLI），找不到且未配置沙箱的外部命令直接返回 command not found，不会落到宿主机裸跑。

为了不让操作系统兼容性拖慢内部通道，Mirage 在同一套 BaseVFS 底层上挂了两套不同重量的外壳：

- **轻量直调外壳**：供虚拟 Shell 使用，直接异步调 read / readdir，不维护句柄，开销最低；
- **完整 Linux 外壳（FUSE +** [**MountCore**](https://github.com/strukto-ai/mirage/blob/main/python/mirage/mount/core.py#L82-L90)**）**：对外挂载时启用，通过 FileTable 维护文件句柄 fh。外部程序写文件往往分成多次 4 KB 小块，而 S3 不支持原地局部覆写，MountCore 会把零散写入先攒在句柄缓冲里，等 close() 触发 flush / release 时一次性 PutObject 提交；如果程序落盘前立刻重读该句柄，overlaid() 会叠加未落盘缓冲，确保读到刚写进去的字节。

![Figure 3](./images/figure-03.jpg)

有两处落地细节需要注意。

Gmail、Slack、Postgres 这类现场渲染的动态文件在打开前无法预知精确字节数，挂 FUSE 时需要 direct_io 配合打开时水合才能读全；macOS 15.4+ 的 fskit 和只读 nfs 缺乏 direct_io，读取这类动态文件可能得到空内容。

第 1 篇提到的 Virtual CLI 同样不依赖本机客户端二进制，在用户态由三部分拼成：CommandSpec（参数定义与自动 --help）、Accessor（宿主机内存凭证）和异步 Handler（发上游请求并吐出紧凑 JSON 流）。

## 活文件视图、Workspace / Session / Store 与记忆归属

除了挂载外部云服务，Mirage 还沿用了 Linux /proc 和 /dev 的思路，把 4 类运行时自身状态也做成了动态只读文件或伪设备：

虚拟路径
	
底层实现
	
作用


/.bash_history
	
`HistoryViewVFS`
	
从审计录制器 Observer 按需渲染的只读命令历史。Agent 可以 cat / grep 回溯操作，无法篡改审计记录。


/usr/bin
	
`BinViewVFS`
	
零存储动态目录，每次 ls /usr/bin 按当前 Session 权限现场列出可用命令。


VFS.md
	
`DocumentVFS`
	
由渲染函数实时生成的导览文档，按角色自动裁剪——无权访问的目录不会出现在当前角色的 VFS.md 中。


/dev/null
	
`DevVFS`
	
内存空设备，兼容大模型常写的 2> /dev/null，同时限制无界读取 /dev/zero 防止 OOM。

再看内部状态的切分。Mirage 把“共享底座”和“会话现场”拆得很清楚：

- **Workspace（约 100 KB）**：共享基础设施，存放挂载表（/s3、/slack、/gmail）、工具注册表、角色权限模板（Profile）和全局策略；
- **Session（约 10 KB）**：单个会话的轻量现场，仅保留当前工作目录 cwd、私有环境变量和绑定的 Profile，**不存放任何业务文件本体**；
- **store.sessions**：Session 状态的可插拔持久化后端，支持 ram（默认内存）、disk（本机落盘）、redis（多机负载均衡共享）和 s3（云端归档）；
- **store.logs**：独立审计流，由 Observer 打上 session_id 写入，默认带 8 MB 内存环形缓冲，可落盘或经 OpenTelemetry 推向 Langfuse、Datadog、Grafana。

基于这套分工，接入外层 Agent 框架时各类数据的存放位置也很明确：Mirage 专职负责虚拟终端与统一数据面，**短期对话消息流和上下文压缩摘要**留在外层推理框架（如 LangGraph、OpenAI Agents 或自研 Loop）与业务库里；**Agent 长期记忆、任务 Summary 和沉淀笔记**可以直接挂成 /memory 或 /notes 目录（底层可接 Disk、S3、Notion、Mem0VFS 或向量库），让模型用统一的 cat / grep / write 读写；**任务中途的大块草稿和临时输出**统一写进 /tmp 或 /workspace，不要塞进 Shell 环境变量——SessionState.vars 受 max_env 预算限制，且受管密钥 ManagedRef 不会以明文落进去。

![Figure 4](./images/figure-04.jpg)

## 千人共享一棵树：NamespaceView 零拷贝投影

假设一个 Workspace 同时挂了 /data/public/reports、 /data/finance/payroll，后台要服务 1,000 个来自客服、研发、财务不同岗位的 Agent。为每个角色复制一份目录树既吃内存又难同步。

Mirage 在 [namespace_view.py](https://github.com/strukto-ai/mirage/blob/main/python/mirage/view/namespace_view.py) 里用了**共享元数据 + 请求时实时过滤**的方案：整个投影层只维护 Workspace 全局挂载前缀表、全局软链接字典，以及每个 Session 独有、仅几百字节的可见性规则 Visibility（编译为 Rust 匹配器 [visibility_matcher](https://github.com/strukto-ai/mirage/blob/main/python/mirage/utils/hidden.py#L70-L91)）。

只做简单的“列目录时按前缀藏掉”很容易被钻空子，Mirage 在这一层堵住了四类具体漏洞：

1. **消除幽灵父目录**：假设对 Alice 隐藏了 /data/finance/payroll。她执行 ls /data 时，如果只拿 /data/finance 表面路径去匹配规则，空壳目录 finance/ 依然会露出来，直接泄露部门结构。NamespaceView 会向下检查该前缀对应的所有真实挂载点，只要下面没有任何可见目标，连 finance/ 一并隐去。
2. **软链接全链解析**：如果公开目录里存在软链接 /data/public/bonus -> ../finance/payroll，NamespaceView 会沿链路解开所有 .. 直到终点，终点命中隐藏规则就同步隐藏软链接本身；遇到循环软链接则按 POSIX 报 ELOOP。
3. **防盲猜探测与 mv 洗白**：Alice 盲猜 cat /data/finance/payroll/q4.csv 时，系统统一返回 **ENOENT（不存在）**，避免用 Permission denied 侧面证实文件存在。更隐蔽的绕过是把含隐藏子目录的父目录整个 mv 到公开前缀下，让原先的路径规则失效；执行 mv 前，[move_reveals](https://github.com/strukto-ai/mirage/blob/main/python/mirage/utils/hidden.py#L94-L131) 会预先推演目标路径，一旦会导致隐藏内容暴露就直接拒绝。
4. **精准性能降级（paths_scoped）**：遍历的子树下没有任何隐藏或策略规则时，直接走高速原生通道；只有子树下挂了规则，才局部切到逐项过滤，避免给普通目录增加无谓鉴权开销。

![Figure 5](./images/figure-05.jpg)

## 直接接管现成的 MCP Server：MCPVFS 与动态 CLI

手头已经跑稳的第三方 MCP Server 不用重写成 BaseVFS 适配器。Mirage 内置了标准客户端 [MCPAccessor](https://github.com/strukto-ai/mirage/blob/main/python/mirage/accessor/mcp.py#L399-L535)，直接把任意 MCP Server 拆成两条线挂进工作区：

- **Resources 与 Skills** 经 [MCPVFS](https://github.com/strukto-ai/mirage/blob/main/python/mirage/vfs/mcp/mcp.py#L42-L74) 映射为 /mcp 下的只读目录树，ls 调 list_resources() / list_skills()，cat 调 read_resource(URI)；
- **Tools** 经 [build_cli](https://github.com/strukto-ai/mirage/blob/main/python/mirage/commands/cli/mcp/build.py#L72-L100) 自动编译成 Virtual CLI，远端工具名转短横线子命令、平铺字段转 --flag、嵌套对象保留 JSON 参数。

把 postgres://prod/public/orders.sql 映射为 /mcp/resources/postgres/prod/public/orders.sql 时，MCPVFS 还专门处理了两个容易踩坑的 URI 边界。

一是**同名节点既是文件又是目录**——API 风格的服务常同时暴露 api://v1/users 和 api://v1/users/42，树形结构无法把 users 同时当文件和目录，Mirage 将 users 设为目录，把 api://v1/users 自身内容放进保留名 users/~value 下实现无损往返。

二是 **URL 编码绕过**——反向将路径还原成 URI 时会做正向编码回核，堵住通过 %73ecret.txt 绕过隐藏规则的漏洞。

把 MCP Tools 编译成动态 CLI 后，整个生命周期的网络往返也压得很紧：

阶段
	
触发动作
	
网络请求
	
内部过程


注册
	
ws.add_tools()
	
1 次
	
调 list_tools() 拉回远端 Schema，在本地内存编译为 CommandSpec 命令树。


探索与查帮助
	
读 SKILL.md 或跑 wiki --help
	
0 次
	
直接读内存 CommandSpec，按当前 Session 权限过滤无权子命令后输出。


执行
	
wiki read-structure --repo-name mirage
	
1 次
	
本地完成参数校验与 Policy 审批，再还原成 JSON 调用 client.call_tool()。

同一个接入进来的 MCP Server 也可以按配置切为**延迟加载的原生 Tool**（初始只暴露一个 tools_search，搜索后再按需注入 Schema）或 **Code Mode**（在沙箱脚本里直接当函数调用），一套配置适配多种交互形态。

![Figure 6](./images/figure-06.jpg)

## 远程沙箱里的代码仓：MachineVFS 与动静分离

引入 Docker、E2B、GPU 容器或 SSH 主机这类远程计算沙箱后，云端 VFS 和沙箱硬盘之间会出现**两个相反的数据流方向**：

- **云端 → 沙箱**：沙箱里的 python3 train.py 直接写 open("/s3/data.csv")，需要把 Mirage 的云端文件反向挂进沙箱。远程容器或云沙箱走 **SFTP + sshfs**，本机进程走 **FUSE**，进程内轻沙箱则走内存直调。
- **沙箱 → Mirage**：沙箱跑完测试生成了 test.log 和 report.xml，Agent 在 Mirage 终端里执行 ls /repo、cat /repo/test.log 或 cp /repo/report.xml /s3/reports/。把沙箱本地硬盘挂进 Mirage 目录树的，就是 **MachineVFS**。

MachineVFS 在路由表里只需登记一条 /repo: "@sandbox"，文件留在沙箱原盘不动，零搬迁、零额外部署。读写直接复用沙箱原有的 exec 通道做流式传输，大文件边读边吐不撑爆内存，且 grep / head / tail / wc -l 等命令可直接下推到沙箱本地跑完再返回。

遇到带几万个源码文件和 node_modules / .venv 的大型代码仓，切忌把代码放在云端 VFS 里再让沙箱通过 sshfs 跨网跑 pytest 或 npm test——构建和测试期间密集的小文件 stat 和写入会把网络延迟放大几十倍。正确做法是**动静分离**：把代码仓和依赖留在**沙箱本地 SSD**（镜像预烘焙、Docker -v 挂载或沙箱内 git clone --depth 1），通过 MachineVFS 挂为 /repo: "@sandbox"。路径全部落在沙箱内的 grep、git status、pytest 会整条下推到沙箱本地满速运行；只有跨源拷贝报告（cp /repo/junit.xml /s3/reports/）或读取云端测试集时，才走网络桥接。

MachineVFS 内部还带了三条防踩坑保护：

- **强制关闭读缓存（caches_reads = False）**：沙箱里的编译器和测试脚本会绕过 Mirage 直接改写本地磁盘，必须每次直读最新文件；
- **防自环挂载（shows_own）**：反向给沙箱挂载 sshfs 时，自动跳过本来就属于该沙箱本地盘的 MachineVFS，避免自己挂自己死循环；
- **多沙箱同名路径裁决**：默认建议按沙箱分前缀挂载（如 /box-a、/box-b）；若共享同一路径（如 /tmp），ls 合并去重、cat 取最新写入、rm 同步清理各处副本防止旧文件残留，且不在后台隐式跨机拷贝文件。

![Figure 7](./images/figure-07.jpg)

现在，Mirage 的数据面基本算是连通了：日常检索留在纯用户态内存里靠基础命令和下推跑出高并发，外部原生程序按需套上 FUSE 外壳，多租户靠 NamespaceView 零拷贝隔离，存量 MCP Server 和远程沙箱代码仓都能直接接入同一棵路径树。

数据通路铺平之后，接下来看执行面——第 3 篇《Mirage AgentVFS 解读（三）：纯用户态虚拟 Shell、三级计算沙箱与动态路由》会拆解纯用户态虚拟 Shell 如何用 Rust AST、64 KB BytePipe 背压管道和 4 道 OOM 闸门执行复杂管道，以及进程内 Monty / WASI / Pyodide / QuickJS、Docker/K8s 容器、E2B / MicroVM 这三级计算沙箱怎么按 route_policy 动态分流。
