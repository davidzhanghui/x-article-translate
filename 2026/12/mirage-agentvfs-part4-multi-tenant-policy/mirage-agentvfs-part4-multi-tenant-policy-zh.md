# Mirage AgentVFS 解读（四）：多租户隔离、9 钩子 Policy 防线与人工审批（概要总结 · 原文归档 · 评论洞察）

> **原稿语言**：中文（跳过翻译，完整收录原文）
> **作者**：ssldy (@xiangnong111)
> **发布时间**：2026-12-23T11:07:41.000Z
> **原文链接**：https://x.com/xiangnong111/status/2135693824571977880
> **配套本地文件**：[原始抓稿](./mirage-agentvfs-part4-multi-tenant-policy.md) ｜ [独立评论区报告](./comments-summary.md)

![Cover](./images/cover.jpg)

---

## 第一部分：整篇文章概要总结

### 1.1 一句话定位

这是 Mirage / AgentVFS 源码解读系列的收官篇（第 4 篇），拆解其面向生产环境的安全治理底座：**单进程三层多租户隔离（Workspace → Profile → Session）、内置 9 大生命周期钩子 Policy 引擎、Rust Fail-Closed 多策略归并器，以及支持内联阻塞与异步挂起的人工审批（Ask）状态机与出网治理**。

### 1.2 核心观点

- **三层轻骨架 + 最小信息暴露**：Workspace（~100 KB）→ Profile（门禁卡）→ Session（~10 KB）支撑 100 工作区 + 1,000 并发会话仅占约 20 MB 核心骨架；被 `hide` 路径从 `ls`/`VFS.md` 抹除并盲猜返回 `ENOENT`，多实例 Virtual CLI（如 `gh-oss`/`gh-corp`）彻底杜绝切错账号串号。
- **内置 Policy 引擎胜过外层 Tool-Call 字符串检查**：嵌在 Shell 展开层、VFS 调度器与网络出口内部，看得见展开后的真实命令、`grep -r` 触达的每个文件，且统一覆盖 SDK / MCP / HTTP / SSH / FUSE 全入口。
- **9 大钩子 + `ctx` 严密信任边界**：1 个建库前钩子 `pre_workspace` + 4 对运行期钩子（`execute`/`command`/`vfs`/`network`）；`line`/`argv`/`cwd`/`env` 只能当“待审声明”，鉴权必须锚定宿主机注入的 `session_id`/`profile`/`mounts`/`readonly: true` 变量。
- **Rust 五级归并遵循 6 条安全铁律**：内置规则 → Profile 声明 → 沙箱化 Policy Scripts（跑在 Monty）→ 初始化 `policies=[]` → 运行期 `ws.policies.add()`；核心铁律含 **Fail-Closed 默认拒绝**、`Any Deny beats any Ask`、`All Asks must pass`、`Limit` 取最严值、多条 `Route` 冲突直接转 `Deny`。
- **双模式 Ask 状态机 + 防哈希碰撞**：支持 `on_ask` 内联阻塞与无回调异步挂起重试，配合 `Scope.ONCE`/`Scope.SESSION`；12 位 `decision_id` 仅作标识，核验由 Rust `approval_query("covers")` 逐字段比对。

### 1.3 方法论

```mermaid
flowchart LR
  A["多入口请求 (SDK/MCP/HTTP/SSH/FUSE)"] --> B["三层隔离 (Workspace -> Profile -> Session)"]
  B --> C["9 钩子 Policy (pre/post: execute, command, vfs, network + pre_workspace)"]
  C --> D["5 级评估 + Rust Fail-Closed 归并"]
  D -- "DENY" --> E["ENOENT / EACCES / exit 126"]
  D -- "ASK" --> F["Decisions 状态机 (内联 on_ask / 异步 ask_id)"]
  D -- "ALLOW / Route / Limit" --> G["路由后出网白名单校验 -> 执行"]
```

| 冲突/边界场景 | 裁决规则 | 关键设计意图 |
| :--- | :--- | :--- |
| 策略代码抛异常 / 超时 | Fail-Closed 默认拒绝 | 防止策略 Bug 意外放行危险动作 |
| Deny vs Ask | `Any Deny beats any Ask` | 人工批准不能绕过硬性禁止策略 |
| 多条 Ask / 多条 Limit | 全部通过 / 逐字段取最严值 | 杜绝审批绕过与宽松策略稀释上限 |
| 多条 Route 冲突 | 直接转 `Deny` | 避免静默覆盖导致算力或隔离漂移 |
| `network.routes` 重定向 | 策略在路由解析后校验真实目标；与 `host` 执行器互斥 | 防止通过路由表绕过出网白名单 |

### 1.4 关键启示与实操避坑

- **YAML 与代码构造函数默认 `mode` 相反**：`workspace.yaml` 中默认是 **`write`**，而 Python/TS 代码构造 `Workspace(...)` 默认是 **`read`（只读）**；上线前务必显式声明每个挂载的读写模式。
- **`post_vfs` 禁止截断 + `post_*` 不回滚副作用**：截断统一留到 `post_execute` 出口；破坏性写操作必须在 `pre_*` 阶段拦截，`post_*` 仅能扣留输出并阻断 `&&`/`pipefail`。
- **善用 `explain` 零副作用预检**：通过 `session.explain.shell(line)` 或 `mirage shell --explain` 预演 AST 策略判定且不消耗 `ONCE` 审批；注意它对 `hide` 路径故意不暴露隐藏事实，防探测。
- **HTTPS 与 `network.routes` 证书要求**：透明重定向后服务端证书仍须匹配 Agent 请求的原域名；且只要配了任何网络限制/路由，就严禁使用 `host` 本机执行器。

---

## 第二部分：文章完整原文

# Mirage AgentVFS 解读（四）：多租户隔离、9 钩子 Policy 防线与人工审批

## Background

一旦进入真实生产环境，紧接着就是安全与治理的四道硬门槛：成百上千个不同角色的 Agent 共享同一个 Mirage 进程时怎么防串台与越权？为什么常规框架在工具调用外层做的字符串拦截根本防不住 $(...)、xargs 和间接提示词注入？多条策略打架时按什么铁律裁决？遇到删库、合并 PR、外发邮件或关闭 P0 高优工单这类高危写操作，怎么把执行流安全挂起由人工审核？

## 单进程多租户隔离：三层权限边界与多实例防串号

给每个 Agent 单独起一台 Docker 容器，动辄吃掉 200 MB – 1 GB 内存和数秒冷启动；Mirage 之所以能用单个普通进程同时扛起上千个多租户会话，靠的是 **CPU 与内存两个维度的同时压缩**：

- **CPU 折叠 I/O 等待**：AI Agent 90% 以上的时间都在等大模型生成、等 SaaS API 返回或等远端沙箱结果。Mirage 全链路采用异步事件循环，一个会话挂起等待时立即调度下一个；
- **内存只留路由骨架**：每个实例绝不在本地复制业务文件，只保存极轻的内存状态——共享底座 Workspace 约 100 KB，单个 Session 仅约 10 KB。100 个 Workspace 加 1,000 个并发 Session 的核心内存骨架大约只有 20 MB。

在这层极轻的底座之上，Mirage 用 **Workspace → Profile → Session** 三层对象划出清晰的多租户隔离边界（可以类比为同一栋写字楼、不同岗位的门禁卡、以及每位员工工位上当前打开的文件夹）：

- **Workspace（共享基础设施底座）**：统一挂载 /s3、/slack、/gmail、/workspace 以及工具与受管凭证池；
- **Profile（角色门禁卡）**：定义某一类角色能看到哪些目录、哪些挂载点降级为只读、允许或禁止哪些命令与外网域名；
- **Session（独立并发工位）**：绑定一张 Profile，并独立持有私有工作目录指针 cwd 与环境变量表 env。哪怕两个 Agent 共享同一套挂载，各自执行 cd /s3/q1 和 cd /slack/eng 也只是改写自己几十字节的字符串指针，防止并发问题。

第 2 篇已经拆解过 NamespaceView 的零拷贝投影与防绕过机制；落到日常权限与多账号处理上，Mirage 还配了两道非常实用的工程护栏：

![Figure 1](./images/figure-01.jpg)

隔离机制
	
传统做法的隐患
	
Mirage 工程做法与安全效果


存在性隐藏（hide → ENOENT）
	
目录列表里露出 secrets/，访问时返回 Permission denied（EACCES），反而向被注入的 Agent 暴露了敏感文件存在，同时无关路径污染上下文。
	
被 hide 的目录、文件与命令从 ls、find、VFS.md 和 session.tools.names() 中彻底抹除；盲猜访问统一报 No such file or directory（ENOENT），实现最小信息暴露。


多实例 Virtual CLI 别名
	
只注册一个 gh 或 slack 命令，靠参数或 auth switch 切账号，Agent 极易忘切导致把公司私有代码推到开源仓库、或把测试消息发进客户 VIP 群。
	
将同一服务注册为绑定独立宿主机凭证的多个实例（如 gh-oss / gh-corp、slack-internal / slack-vip），再由 Profile 直接 hide 掉当前角色无权的别名。Agent 碰不到明文凭据，也无从串号。

## 9 大生命周期钩子与 ctx 信任边界

很多 Agent 框架都在模型输出工具调用 JSON 之后加了一层校验钩子(类似于Pi中的Pre Tool钩子)。这种外层拦截在面对 Shell 工具时有一个致命短板——**它只看得到未展开的原始命令字符串**。只要 Agent 写出 cat $(ls /data | head -1)、find / -exec ...、xargs、eval 或环境变量拼接，外层正则和关键字检查就会失效；而且如果团队同时开放了 MCP、HTTP API、SSH 或 FUSE 入口，外层钩子无法触及其他通道。

Mirage 的做法是把 Policy 引擎嵌入**虚拟 Shell 展开层、VFS 总调度器与网络出口内部**：

对比维度
	
外层工具调用钩子（Tool-Call Check）
	
Mirage 内置 Policy 引擎


看到的命令
	
原始未展开字符串，极易被 $(...)、xargs、eval 与变量拼接绕过。
	
词法与变量展开后的每一条真实命令与参数，包含嵌套子命令与管道各段。


看到的文件
	
仅限命令字面里显式写出来的路径。
	
命令运行过程中实际触达的每一个文件路径（如 grep -r、cp -r、tar 展开打开的每个文件）。


覆盖的入口
	
仅对该 Agent Harness 自身封装的工具生效。
	
统一覆盖 SDK、MCP、HTTP、RPC、SSH、FUSE / FSKit / SFTP 全部入口。

四大拦截平面与 9 大生命周期钩子

翻开 [policy/base.py](https://github.com/strukto-ai/mirage/blob/main/python/mirage/policy/base.py#L29-L194)，Mirage 的 Policy 基类共提供 **4 对运行期钩子 + 1 个服务端建库前钩子**，子类只需覆盖自己关心的钩子：

拦截平面
	
生命周期钩子
	
触发时机
	
合法返回动作


服务端建库
	
pre_workspace
	
服务端 create / clone / load 构建 Workspace 之前（挂载与密钥尚未读取）
	
仅 Deny（HTTP 403）


整行命令
	
pre_execute / post_execute
	
一行 Shell 执行前 / 整行输出返回前
	
前：Deny / Ask / Route；后：Deny / Ask / Limit


单条子命令
	
pre_command / post_command
	
展开后的每条子命令或 Virtual CLI 执行前 / 后
	
前：Deny / Ask / Route；后：Deny / Ask


文件 I/O
	
pre_vfs / post_vfs
	
每次 VFS 读写调用前 / 后（涵盖 Shell、Runtime、FUSE、SFTP）
	
Deny（EACCES）或 Ask


网络出站
	
pre_network / post_network
	
每次外网连接发起前 / 传输结束后
	
前：Deny / Ask / Limit；后：仅审计或判传输失败

![Figure 2](./images/figure-02.jpg)

在写对应的policy时，有以下几个规则：

1. **post_vfs 不做输出截断:** [policy/base.py](https://github.com/strukto-ai/mirage/blob/main/python/mirage/policy/base.py#L125-L127) 里写明：*"Nothing cuts a result: a kernel or protocol mount reads in ranges and  must get each whole."* 执行 grep "error" /slack/eng/msgs.jsonl | head -n 5 时，grep 必须拿到完整字节流才能过滤，FUSE / NFS 按字节区间分块读也不能被半路腰斩。因此 post_vfs 只做“放行或整包 EACCES 拒绝”，**输出截断（Limit）只允许发生在最外层 post_execute 即将把终端结果交给大模型的边界**。
2. **post_* 绝不撤销已发生的副作用**：命令或写操作已经执行完，post_* 返回 Deny 或 Ask 只会扣留返回结果并将退出码置为 126（或对 VFS 抛 EACCES），从而阻断后续 && 与 pipefail 链路；防破坏性写入必须在 pre_* 阶段拦截。
3. **细粒度路径拒绝 Deny**：普通 Deny(reason) 会直接打断整条命令（exit 126）；带上 path=p 则仅让该路径报出对应文件错误（如 cat: /data/k: Permission denied，exit 1），命令或整行其余合法部分仍按 Unix 语义继续运行。
4. **ctx 信任边界与防重入**：策略收到的 ctx 中，line / argv / paths / walks / cwd / env 全由 Agent 操控（Agent 自己就能 cd、export 甚至 readonly NAME），**只能当“待审声明”，绝不能当身份凭据**；授权判断必须锚定宿主机注入的 session_id、caller.account、profile、mounts 以及由配置声明 readonly: true 的环境变量。此外，策略方法拿到的 ctx.session 与 ctx.vfs 均为**强制只读视图**（写文件报 EROFS、写变量报 EACCES），内部读取 /.bash_history 做审计也不会重入触发 Policy。

## Fail-Closed 多策略归并、沙箱化脚本与 explain 预检

Mirage 支持三种形态编写策略，按复杂度从轻量配置到深度编程自由组合：

- **声明式 Profile 规则**：直接在 workspace.yaml 的 profiles.<name> 下写 mounts、paths.hide、commands、network，适合静态角色模板；
- **编程式 Policy 类**：在 Python / TypeScript 宿主代码中继承 Policy（通过 Workspace(..., policies=[...]) 或 ws.policies.add(...) 挂入），适合需要结合业务数据库或动态上下文的复杂判定；
- **沙箱化 Policy Scripts**：在 Profile 的 policy下直接挂独立 Python 脚本（见 [policy/script.py](https://github.com/strukto-ai/mirage/blob/main/python/mirage/policy/script.py#L143-L196)），让多租户服务端不改宿主代码也能热配动态规则。脚本默认跑在带内存上限与求值超时的进程内 **monty** 沙箱（可选 wasi / pyodide），运行前由 script_context() 自动剥离宿主活对象句柄并拍平为纯 JSON 字典，且脚本可通过标准 open() 只读查看当前 Session 可见的 VFS 文件；未配置脚本的钩子零启动开销。

```markdown
profiles:
  reviewer:
    mounts:
      /repo: read
    paths:
      hide: [/repo/.env]
    commands:
      rm: deny
    policy:
      pre_command: [{ script: ./no_force_push.py }]
```

**五级评估链与 6 条 Rust 归并铁律**

当一个 Workspace 同时叠加了内置规则、Profile、脚本与多份编程式策略时，运行的层次是什么样的？Mirage 把归并状态机下沉至 Rust 核心（经 [policy/composition.py](https://github.com/strukto-ai/mirage/blob/main/python/mirage/policy/composition.py#L135-L336) 驱动），先按固定五级顺序收集意见：**① Built-in 内置检查**（挂载模式、hide、网络名单、route_policy）→ **② Profile 声明式规则** → **③ Profile Policy Scripts** → **④ Workspace 初始化 policies=[]** → **⑤ 运行期 ws.policies.add()**，再严格执行 6 条裁决铁律：

冲突或异常场景
	
Rust 归并器裁决规则
	
安全设计意图


策略抛异常
	
Fail-Closed 默认拒绝（标记 failed=True 并记录策略名）
	
策略代码出 Bug 或脚本超时绝不会意外放行危险操作。


Deny vs Ask
	
Any Deny beats any Ask
	
只要任意一条防线拒绝，人工批准另一条的 Ask 也绝不能重新放行。


多条 Deny
	
First Deny speaks（按 1→5 评估顺序）
	
由最先表态的防线给出确定的拒绝原因与来源策略。


多条 Ask
	
All Asks must pass（经 read_ask_rules 合并规则）
	
多部门或多维风控同时要求审批时，必须全部获批才放行。


多条 Limit
	
逐字段取最严值（max_bytes / max_lines / walk_limit / timeout）
	
新增宽松策略绝不会稀释已有防 OOM 与防刷屏上限。


多条 Route 冲突
	
指向不同机器直接转 Deny
	
报错 policies place the line on different machines，杜绝静默覆盖造成算力或隔离漂移。

**Explain 零副作用预检与终端拟真报错**

上线复杂策略后，运维或 Agent 常常想先问一句“这条命令能不能跑、会被哪条规则拦、会路由到哪台机器”。调用 `session.explain.shell(line)` 或 CLI mirage shell --explain（见 [docs/home/policy/explain.mdx](https://github.com/strukto-ai/mirage/blob/main/docs/home/policy/explain.mdx)），即可在不真正执行、不写文件、**不消耗 ONCE 审批**的前提下完成全链预演，拿到顶层 outcome（allow / deny / ask）、answers 列表以及逐条子命令的 AST 预测树 node。

explain 有三条刻意设计的边界：看不到 post_* 钩子（尚未产生输出）、看不到命令运行期动态打开的内部文件调用（需单独调用 explain.vfs），且**对 hide 隐藏路径故意表现得像普通未配规则的路径**，严防攻击者借预检接口探测敏感文件存在。

另外，命令行 stderr 始终保持贴近真实 Linux 终端（如 rm: Permission denied + exit 126、Read-only file system + exit 1、隐藏路径 No such file or directory）；策略自定义的 reason 保存在结构化 decision 记录中，由 Agent 工具层额外附上一行提示（policy denied: <reason> 或 requires approval: <reason> (ask <id>)），兼顾脚本兼容与大模型纠偏。

![Figure 3](./images/figure-03.jpg)

## 人工审批（Ask）状态机：内联阻塞、异步挂起与作用域控制

并非所有高危操作都该一刀切 Deny——业务往往允许 Agent 起草外部邮件、提交合并 PR 或关闭 P0 级工单，只是最后一步由人工确认。当策略返回 Ask(reason) 时，[policy/decisions.py](https://github.com/strukto-ai/mirage/blob/main/python/mirage/policy/decisions.py#L75-L245) 负责驱动完整的人工审批（HITL）状态机。

**确定性 ID 与防哈希碰撞借权**

每次触发 Ask 时，Mirage 先按 (session_id, cwd, *argv) 计算 12 位确定性摘要 decision_id，保证调用方重试同一命令时引用的是同一个 ask_id。但源码注释里专门点出一条安全边界：**decision_id 只用于标识记录，绝不靠截断哈希决定放行**；真正重试核验时，由 Rust approval_query("covers") 逐字段比对原始上下文与规则，彻底堵死构造哈希碰撞来“借权放行”的可能。

**双模式交互与三种作用域**

针对本地交互终端与无状态服务端两类部署形态，Decisions 原生支持两种审批流转模式：

- **模式 A：内联阻塞模式（配置了 on_ask 回调）**：当前命令协程原地挂起，调用宿主机提供的弹窗、Slack 按钮或终端 [y/N] 审批回调。如果等待审批期间整条命令被外部超时取消或强杀，[answered()](https://github.com/strukto-ai/mirage/blob/main/python/mirage/policy/decisions.py#L75-L115) 会立刻取消等待协程并返回 ABANDONED，让宿主清理审批弹窗、绝不留下僵尸请求；一旦批复 ALLOW，命令**无需重试、原地继续执行**，拒绝则返回 exit 126。
- **模式 B：异步挂起重试模式（未配 on_ask 或回调返回 None）**：适用于 HTTP / MCP / 多步异步工作流。当前请求立即返回 pending 状态与 ask_id；运维或用户在后台通过 ws.decisions、mirage workspace allow 或 POST /asks/{ask_id} 录入审批结果后，调用方再次发起同一动作，命中 covers() 即可放行。

审批结果配合 Scope 作用域，精准平衡安全性与审批疲劳：

审批结果
	
作用域（Scope）
	
生效与消耗机制
	
典型适用场景


Outcome.ALLOW
	
Scope.ONCE（默认）
	
仅放行本次或下一次重试，执行后立刻消耗。
	
关闭 P0 工单、合并 PR、删除生产数据等不可逆单次操作。


Outcome.ALLOW
	
Scope.SESSION
	
按 `ask_rule()` 合成规则（命令 / 路径 / 主机），覆盖当前 Session 后续同类动作。
	
批准本会话内访问某个外部 API 或执行某一类批处理脚本。


Outcome.DENY
	
当次生效
	
拒绝当前审批与该次重试；若 Agent 之后再次尝试，仍会重新触发审批。
	
驳回高危操作同时允许 Agent 修改参数后重新申请。

![Figure 4](./images/figure-04.jpg)

## 外网出站治理、虚拟网络路由与 Workspace 安全装配

数据面与命令面锁紧之后，最后一道防数据外泄的出口是网络层。Mirage 在 Workspace 与 Profile 配置里提供了一体化的声明式出网治理与虚拟网络路由（见 [docs/home/configuration/workspace.mdx](https://github.com/strukto-ai/mirage/blob/main/docs/home/configuration/workspace.mdx#L74-L110) 与 [route-network.mdx](https://github.com/strukto-ai/mirage/blob/main/docs/home/policy/route-network.mdx)）。

**出网黑白名单与 network.routes 路由后校验**

通过 allowed_domains 与 denied_domains，可以用精确域名、通配符、CIDR 网段和端口（如 `api.github.com:443`、*.slack.com、10.0.0.0/8、*:22）统一管控 curl、Virtual CLI、VFS 挂载与进程内运行时的外网连接。规则遵循两条铁律：**denied_domains 优先于 allowed_domains**；**Profile 只能收紧而不能放宽 Workspace 级的网络限制**。被拒连接模拟端口关闭，curl 统一以退出码 7 失败。

在多租户隔离或仿真评测场景里，不同 Workspace 往往希望 Agent 敲完全相同的服务地址（例如 curl localhost:5003/messages），底层却各自连向隔离的服务副本。network.routes 提供了类似容器端口映射的透明重定向：

```markdown
network:
  allowed_domains: ["127.0.0.1:61001"]
  routes:
    localhost:5003: 127.0.0.1:61001
profiles:
  staging:
    network:
      routes:
        localhost:5003: 127.0.0.1:61002
```

这里有两处非常关键的安全与协议边界：

- **策略校验发生在路由解析之后**：allowed_domains、denied_domains 与 pre_network 检查的都是**重定向后的真实目标地址**（如 127.0.0.1:61001），彻底堵死利用路由表绕过出网白名单的漏洞；HTTPS 场景下，服务端证书仍须匹配 Agent 输入的原域名；
- **与 host 本机执行器严格互斥**：只要 Workspace 配置了任何网络限制或 routes，host 执行器就会被拒绝运行——因为宿主机上的原生 OS 进程绕得开 Mirage 网络层，与其提供虚假的安全感，不如直接硬拦截。

**生产落地 Workspace 六大装配速查**

把前四篇的所有能力收口到一个可上线的 Workspace，其实只有 **mounts 是唯一必填项**，其余五大能力全部按需装配：

装配模块
	
核心配置项
	
职责与生产默认值


1. 数据与工具面
	
mounts（必填）、mode、read / write、tools、code_mode
	
挂载云端 VFS 与 @machine 沙箱目录；注册 MCP / OpenAPI / Virtual CLI。


2. 安全与治理
	
profiles / profile、policies、on_ask、network（含 routes）
	
角色门禁卡、9 钩子策略、人工审批回调、出网白名单与虚拟网络路由。


3. 算力与路由
	
machines、route_policy
	
挂载 L1 进程内与 L2/L3 远程计算沙箱，动态指派命令落点。


4. 预算与虚拟时钟
	
max_memory（96MB）、max_env（2MB）、max_body_bytes（64MB）、processes（128）、command_limits、system_time
	
防 OOM 与 Fork 炸弹硬上限；system_time 提供确定性虚拟时钟（同步影响 date、find -mtime、git 与进程内运行时）。


5. 存储与缓存
	
store（sessions / logs / execution）、cache、index
	
会话/审计日志的可插拔底座（ram / disk / redis / s3）与两级读加速缓存。


6. 凭证与连接
	
connections、secrets、env、workspace_id
	
多挂载共享受管账号连接、外部 Secret Store 指针与只读环境变量注入。

> **高频避坑点：YAML 与代码构造的默认 mode 相反**
> 在 workspace.yaml 配置文件中，mode 默认值为 **write**；而在 Python / TypeScript 代码里直接调用 Workspace(...) 构造函数时，默认值为 **read（只读保护）**。上线前务必显式声明每个挂载的读写权限，避免“开发脚本写不进报 EROFS”或“YAML 忘写只读导致生产挂载意外可写”。

![Figure 5](./images/figure-05.jpg)

至此，Mirage 的数据面、执行面与安全治理面已经完毕：千级多租户共享单进程 KB 级骨架靠 Profile、hide 与多实例 CLI 严密隔离，9 大生命周期钩子配合 Rust Fail-Closed 归并器守住命令、文件与网络全部入口，Ask 状态机把不可逆高危动作路由到人工处理。

---

## 第三部分：评论区总结内容

### 1. 元信息与采样说明

- **原帖链接**：https://x.com/xiangnong111/status/2135693824571977880
- **作者**：ssldy（@xiangnong111）
- **采样视图**：`relevance`（抓到 2 条，未达 20 条阈值跳过 `recency` 视图）
- **去重总条数**：2 条（未触达 100 条上限）
- **时间跨度（UTC）**：`2026-12-23T11:18:39Z` → `2026-12-23T11:19:02Z`
- **人工复核说明**：全部 2 条均为有效评论，无广告或推荐流无关贴。

### 2. 总体概览与情绪分布

- **有效评论总计**：2 条
  - 实质人类讨论：1 条（50%）
  - 原作者回复：1 条（50%）
  - 简短互动 / 表情：0 条
  - AI Bot 召唤指令：0 条
  - 疑似引流广告：0 条

```mermaid
flowchart LR
  A["有效评论去重 (2)"] --> B["实质人类讨论 (1)"]
  A --> C["原作者回复 (1)"]
```

**一句话核心结论**：读者高度肯定了 `hide -> ENOENT` 存在性隐藏、Fail-Closed 策略归并与高危人工审批的组合防线，评价其工程态度“是认真在防出事”。

### 3. 原作者官方补充

- **[@xiangnong111](https://x.com/xiangnong111/status/2135696680070807764)**（2026-12-23T11:19:02Z）：以“哈哈”回应读者认可。

### 4. 核心讨论主题归类

#### 主题 1：生产级安全防线的务实认可

- **[@souyou1878113](https://x.com/souyou1878113/status/2135696584696578191)**（2026-12-23T11:18:39Z）：点赞 `hide→ENOENT` 的干脆设计，认为叠加 Fail-Closed 策略归并和高危写操作人工审批（HITL），说明项目确实按真实防事故标准在做设计。

### 5. 实操建议 / 共识提炼

1. **以“最小信息暴露”作为权限隔离默认准则**：敏感路径与无权命令直接隐藏并在盲猜时返回 `ENOENT`，避免 `EACCES` 泄露拓扑。
2. **安全策略默认采用 Fail-Closed + 不可绕过归并**：配合高危写操作的人工审批挂起机制，能显著降低多租户 Agent 生产事故风险。
