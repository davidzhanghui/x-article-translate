# Mirage AgentVFS 解读（三）：纯用户态虚拟 Shell、三级计算沙箱与动态路由（概要总结 · 原文归档 · 评论洞察）

> **原稿语言**：中文（跳过翻译，完整收录原文）
> **作者**：ssldy (@xiangnong111)
> **发布时间**：2026-12-23T11:06:59.000Z
> **原文链接**：https://x.com/xiangnong111/status/2135693648092442662
> **配套本地文件**：[原始抓稿](./mirage-agentvfs-part3-virtual-shell-sandbox.md) ｜ [独立评论区报告](./comments-summary.md)

![Cover](./images/cover.jpg)

---

## 第一部分：整篇文章概要总结

### 1.1 一句话定位

这是 Mirage / AgentVFS 源码解读系列的第 3 篇，聚焦执行面架构：**如何不给每个 Agent 起容器、不调宿主机 `/bin/bash`，靠单进程事件循环 + Rust AST + 64 KB `BytePipe` 内存管道跑通复合 Bash 命令**，并按 `route_policy` 将任务动态路由至 L1（进程内解释器/WASM）、L2（容器）或 L3（MicroVM/GPU）三级计算沙箱。

### 1.2 核心观点

- **纯用户态 Shell 靠“1 个基础进程 + 异步协程”替代容器**：命令行先由 `mirage-rs::parse_shell` 编译为 Bash AST，再由异步求值器分发至控制流/管道/重定向模块，完整还原 Bash 顺序展开、`$?`/`PIPESTATUS` 及取消时 `StatusSnapshot` 回滚。
- **64 KB 有界管道 `BytePipe` 实现背压与用户态 SIGPIPE**：模仿 Linux 默认管道水位（4 × 16 KB），流过 10 GB 日志常驻内存仅几十 KB；下游 `head -n 5` 早停会级联触发 `PipeClosed` 并立即掐断 S3 下载流，精确还原 `141` 退出码。
- **四道硬闸门 + 三张内存“内核表”兜底多租户安全**：`BytePipe`（64 KB）、`ByteSpool` 磁盘溢写（1 MiB）、Workspace 硬预算（96 MiB + 32 MiB 读缓存 ≈ 128 MiB/Workspace）与单响应封顶（64 MiB）共同防 OOM；文件描述符表、写时复制 `context.fork()` 与虚拟进程表 `ProcessTable` 全在内存中维护，天然免疫 Fork 炸弹。
- **三级沙箱统一收敛 `{ stdout, stderr, exit_code }`**：L1（Monty / WASI / Pyodide / QuickJS，<1 ms）、L2（Docker / K8s，百毫秒~1 秒）、L3（E2B / Firecracker / GPU，百毫秒~数秒）按需混用。
- **跨机器管道“单段远端执行，全链流式粘合”**：如 `cat /s3/train.csv | python3 /jobs/gpu/train.py | tee /s3/result.log`，首尾读写留在 Mirage 进程内，仅将重计算段送往远程 GPU 并通过 `BytePipe` 流式衔接，密钥无需进沙箱。

### 1.3 方法论

```mermaid
flowchart LR
  A["复合命令行"] --> B["Rust AST (mirage-rs::parse_shell)"]
  B --> C["Policy 路由 (pre_execute / pre_command)"]
  C --> D["五级分派 (Builtins -> MachineVFS -> Virtual CLI -> External -> UNKNOWN)"]
  D --> E1["L1 in_process (<1 ms): Monty/WASI/Pyodide/QuickJS"]
  D --> E2["L2 Container (0.1~1 s): Docker / K8s"]
  D --> E3["L3 MicroVM / GPU: E2B / Firecracker / EC2-GPU"]
  E1 & E2 & E3 --> F["BytePipe 64 KB 流式粘合 -> {stdout, stderr, exit_code}"]
```

| 护栏 / Runtime | 关键参数 / 启动开销 | 核心能力与安全边界 |
| :--- | :--- | :--- |
| `BytePipe` / `ByteSpool` | 64 KB / 1 MiB 内存溢写 | 双向唤醒背压、早停 `PipeClosed`、大中间结果自动 spill 磁盘 |
| Workspace 预算 / 单响应 | 96 MiB (+32 MiB 缓存) / 64 MiB | 超限仅抛 `MemoryExhausted` 终止单条失控命令，保住宿主机 |
| `Monty` (L1) | 共享 4 worker 池，支持 Workers | Python 子集，不支持三方包和网络；远程模式回调 ~98 ms |
| `WASI` / `Pyodide` (L1) | ~40 MiB / ~50 MiB | 完整 CPython / 科学计算包；Pyodide 无强恶意代码隔离 |
| `QuickJS` (L1) | quickjs-ng WASI（不含 Workers） | ES2023 + 高频 Node API，无 npm、无外网 |

### 1.4 关键启示与实操避坑

- **Pyodide 不等于安全隔离沙箱**：执行不可信代码时必须将其路由下沉到 L2（加固容器）或 L3（Firecracker/E2B MicroVM），切勿依赖 Pyodide 抵御恶意代码。
- **合理规划 L1 `max_memory` 下限**：WASI CPython 启动即占约 40 MiB，`max_memory` 不可设低于该值；Monty 远端模式单次文件回调约 98 ms，适合轻计算少文件操作，切忌用于遍历目录。
- **通过 `route_policy` 精准省 GPU 成本**：按访问路径（如 `/jobs/gpu/`）或库依赖（含 `torch`）做行级或单命令级路由，既保住轻脚本毫秒响应，又避免让 GPU 为 `ls`/`cat`/I/O 等待空转付费。

---

## 第二部分：文章完整原文

# Mirage AgentVFS 解读（三）：纯用户态虚拟 Shell、三级计算沙箱与动态路由

第 2 篇讲完了数据面：Mirage 在普通进程的用户态里，用 KB 级内存把 S3、Gmail、MCP 和远程沙箱挂成了同一棵目录树。数据通路接好之后，紧接着就是执行面的两个核心问题。

第一，既然默认没有为每个 Agent 起一台 Linux 容器，也不调用宿主机的 /bin/bash，那像 echo "hello $USER" && ls /s3/*.log | grep "error" > /tmp/out.txt 这样的复合命令，到底是怎么在纯用户态跑通的？第二，当任务超出 grep / jq 的文本筛选范围，Agent 需要真正执行 python3、node、pytest 甚至 PyTorch 训练时，代码应该落到哪一层沙箱里算、不同机器之间的数据流怎么接起来？

## 没有独立 OS：Rust AST 解析与异步协程求值

理解 Mirage 的虚拟 Shell，先把“两层操作系统”分清：最底层的物理宿主机 OS 当然存在，用来托起运行 Mirage 的那一个基础进程（Python / TypeScript / Rust 实现）；但**给每个 AI Agent 准备的独立 Linux 容器或子进程默认并不存在**。

Mirage 执行命令行时，不调宿主机 /bin/bash，不调内核 fork() 或 pipe()，也不创建真实 OS 子进程。整个运行时就是 **1 个基础进程 + 1 个异步事件循环**，成百上千个 Agent 的命令行在内存里拆成轻量协程交替运转。这样做顺带带来了三件事：单 Session 保持在 ~10 KB 内存和微秒级启动、Agent 天然碰不到真实宿主机 OS，以及在 Linux、macOS、Windows、浏览器甚至 Cloudflare Workers 上行为一致。

拿一条真实的复合命令来看它在纯用户态里的完整生命周期：

```markdown
echo "hello $USER" && ls /s3/*.log | grep "error" > /tmp/out.txt
```

整个执行具体分成四个part：

![Figure 1](./images/figure-01.jpg)

1. **Rust AST 解析**：命令字符串直接送进 mirage-rs::parse_shell 解析成完整的 Bash 抽象语法树（AST）。引号里的竖线（grep "a|b"）、嵌套命令替换 $(...)、heredoc（<<EOF）和别名展开没法靠简单的字符串 split("|") 糊弄过去；把词法和语法分析下沉到 Rust 既快，又不会卡住 Python 主事件循环。语法非法时按 Bash 规范直接返回 exit_code = 2。
2. **异步递归求值**：求值器按 AST 节点类型分发到对应协程模块——&& / if / for => control.py，管道 | => [pipes.py](https://github.com/strukto-ai/mirage/blob/main/python/mirage/workspace/executor/pipes.py)，重定向 > => 走 [redirect.py](https://github.com/strukto-ai/mirage/blob/main/python/mirage/workspace/executor/redirect.py)，简单命令=> command/command.py。
3. **Bash 顺序词法展开**：先查当前 SessionState.vars 展开 $USER，再调 VFS readdir 展开 /s3/*.log 通配符，最后剥离引号，确保和真实 Bash 的展开语义一致。
4. **状态码写回与取消回滚**：命令结束通过 record_status 同步更新 $?（last_exit_code）和 ${PIPESTATUS[@]}（pipe_status）。执行前还会拍下一份 StatusSnapshot，如果命令中途被外部取消，自动回滚退出码，避免污染会话现场。

## 64 KB 内存管道：BytePipe 背压、早停与四道 OOM 闸门

执行 cat /s3/10gb.log | grep "ERROR" | head -n 5 时，如果完整等待 cat 把 10 GB 文件全部拉进内存再交给 grep，单进程立刻就会 OOM。

Mirage 在 [pipes.py](https://github.com/strukto-ai/mirage/blob/main/python/mirage/workspace/executor/pipes.py#L163-L290) 里把三段命令拉起为 **3 个并发协程**，中间用 2 个有界内存管道 [BytePipe](https://github.com/strukto-ai/mirage/blob/main/python/mirage/io/pipe.py#L11-L219) 串成流水线。命令间传递的数据统一抽象为 [ByteSource = bytes | AsyncIterator[bytes]](https://github.com/strukto-ai/mirage/blob/main/python/mirage/io/types.py#L33)，短结果直接传 bytes，大结果流式迭代。

BytePipe 内部结构非常克制，只有四个核心字段：按 16 KB（CHUNK_SIZE）分块传递的双端队列 _chunks = deque()、与 Linux 内核默认管道缓冲一致的 **64 KB 水位上限（CAPACITY = 4 * 16 KB）**、负责双向唤醒的 asyncio.Event() 门铃 _changed，以及 _ended / _reader_closed 两个关闭标志。

在单线程事件循环里，三段协程靠四种接力动作完成零爆炸流转：

- **队列空 → 下游挂起**：grep 读到空队列时 await _changed.wait() 让出事件循环；
- **上游写入 → 入队唤醒**：cat 每次从 S3 流式读入 16 KB 塞进队列并触发 _changed.set()，唤醒 grep 消费；
- **水位满 64 KB → 背压暂停**：cat 写得比 grep 快、_bytes + 16 KB 触顶时原地挂起，等下游抽走腾出空间再继续拉流——哪怕流过 10 GB 日志，管道常驻内存依然锁死在几十 KB；
- **下游早停 → 级联掐断（用户态 SIGPIPE）**：head -n 5 收够 5 行退出时，在 finally 里调 close_reader()；上游 grep 下一次写入立刻撞上 PipeClosed 退出，并顺着链条在瞬间掐断最左端 cat 的 S3 HTTP 下载流。[broken_pipe.py](https://github.com/strukto-ai/mirage/blob/main/python/mirage/workspace/executor/broken_pipe.py#L50-L90) 还会精确还原 141 退出码以及 trap '' PIPE 下的 Broken pipe 报错格式。

![Figure 2](./images/figure-02.jpg)

四道防 OOM 闸门与内存里的三张“内核表”

因为成百上千个会话共享同一个宿主机进程内存，单靠管道背压还不够——如果某个 Agent 写了一条 sort 去排序一个超大文件，或者死循环往环境变量里塞字符串，照样可能拖垮整台进程。Mirage 在运行时里嵌了四道可配置的硬闸门：

![Figure 3](./images/figure-03.jpg)

护栏层级
	
源码锚点与默认上限
	
防 OOM 机制


① 单根管道水位
	
`io/pipe.py`：64 KB
	
触顶自动背压暂停上游拉流，管道绝不无限堆积。


② 可重放缓冲溢写
	
`io/spool.py`：1 MiB
	
ByteSpool 仅在内存留 1 MiB，超限自动 spill 到临时磁盘，把大体积中间数据甩出 RAM。


③ 工作区硬预算
	
`io/memory.py` & `config.py`：默认 96 MiB
	
搭配 32 MiB 读缓存，规划口径约 128 MiB / Workspace（2 GiB 机器稳跑 16 个满载工作区）。内存膨胀对象实时过 check_memory()，超限抛 MemoryExhausted 仅终止失控的单条命令，保住宿主机与其余 Agent。


④ 响应与局部封顶
	
`io/memory.py` & budget.py
	
单次回复封顶 64 MiB（MAX_BODY_BYTES）、RAM 日志环 8 MB、环境变量受 max_env 预算限制。

除了管道和内存闸门，Linux Shell 里原本依赖内核维护的三张表，Mirage 也全部搬进了进程内存：

Shell 能力
	
传统 Linux 内核机制
	
Mirage 纯用户态实现


重定向（>、>>、2>&1、3>f、/dev/fd/N）
	
进程文件描述符表（0/1/2/3+）
	
Session 内存字典 session.descriptors（`descriptors.py`）：按 Bash 从左到右顺序将通道改接到 VFS ByteWriter 或复制引用，命令本体无感知。


子 Shell 隔离（(cd /s3 && x=99)）
	
内核 fork() 写时复制子进程
	
context.fork()（`fork.py`）：微秒级内存克隆子 EvaluationContext 与子 SessionState（配合 Rust Arc 写时复制），括号内改动随协程结束即丢弃，父会话纹丝不动。


后台任务（cmd &、ps、kill、wait）
	
内核全局进程表与信号
	
内存 ProcessTable + JobTable + asyncio.Task（`background.py`）：分配虚拟 pid，受 session.processes.max 数量限制，彻底防 Fork 炸弹。

## 三级计算沙箱：进程内四款运行时、容器与 MicroVM

数据检索、文本过滤和 Virtual CLI 靠纯用户态 Shell 就能消化掉 80% 以上的任务，但 AI Agent 的真实工作负载往往高度分化：一会儿只是把一段 JSON 做个字段清洗（1 毫秒算完），一会儿要跑 pandas / pytest（需要完整 Python/Node 依赖），一会儿又要上 GPU 跑模型微调。

把这些任务全塞进大型容器太慢太贵，全留在宿主机进程里直接运行也不安全。Mirage 在 Machines / Runtimes 层对接了三级不同重量的计算沙箱：

层级
	
代表实现
	
启动耗时
	
隔离级别
	
适用场景与核心边界


L1：进程内沙箱（in_process）
	
Monty、WASI、Pyodide、QuickJS
	
< 1 ms
	
应用层解释器 / WASM 内存沙箱（无独立 OS 内核）
	
高频 JSON 清洗、轻逻辑脚本、管道数据转换、Code Mode 编排；无法装复杂 C 扩展（Pyodide 预编译包除外），无完整 Linux 系统调用。


L2：容器沙箱（Container）
	
Docker、Kubernetes Pod
	
百毫秒 ~ 1 秒
	
共享宿主机内核（Namespaces + cgroups）
	
完整语言生态、代码仓编译测试（pytest / npm test）、中型数据处理；多租户跑不可信代码时需额外加固内核隔离面。


L3：微虚拟机 / 远程高算力机
	
E2B、Firecracker、Daytona、EC2-GPU
	
百毫秒 ~ 数秒
	
独立硬件级内核隔离（MicroVM）或物理机隔离
	
不可信 Agent 的任意代码执行、重型 CPU 计算、GPU 训练与推理；成本高于前两级，适合按需启停。

无论底层命令最终走的是同进程函数直调、Docker / K8s API、E2B SDK 还是远程 SSH，Mirage 的执行分派层都把返回结果统一收敛成标准三元组 **{ stdout, stderr, exit_code }**，上层 Shell 管道和错误处理完全不用关心底层到底跑在哪台机器上。

![Figure 4](./images/figure-04.jpg)

拆开看 L1 进程内沙箱的 4 款内置 Runtime

L1 是 Mirage 非常有特色的一层：声明 provider: in_process 之后，解释器直接嵌在 Mirage 进程内执行 python3 或 node。这些脚本调用 open("/s3/data.csv") 时，**直接命中工作区的 VFS 挂载层，受同一套挂载读写模式、隐藏路径和 Policy 约束**，碰不到宿主机真实磁盘、环境变量或网络；而且工作区里安装的所有工具（含 MCP 工具）都可以在脚本里直接作为异步函数调用（例如 await mcp__gh__pr_list(state="open")），配合 store(key, value) / load(key) 就能跑 Code Mode。

具体到四款内置 Runtime，定位和边界各有侧重：

Runtime
	
运行语言与引擎
	
支持 SDK
	
特点与取舍


Monty
	
python3（Pydantic Monty，Python 子集）
	
Python & TypeScript（含浏览器 / Cloudflare Workers）
	
极轻且安全，共享 4 个 worker 进程池（空闲工作区 0 进程占用），内置 open / os / pathlib / json / csv / tomllib，不支持第三方包和网络；还支持 provider: remote 指向 Logfire Agent Sandboxes 远端执行（单次开会话 ~650 ms、每次文件回调 ~98 ms，适合计算轻且文件调用少的脚本，不适合遍历目录）。


WASI
	
python3（WebAssembly 版完整 CPython）
	
Python
	
拥有完整 Python 标准库（含 glob、shutil）并支持按字节范围（range）从挂载点读取；启动占用约 40 MiB（max_memory 不可低于此值），禁用 subprocess 与 socket。


Pyodide
	
python3（CPython + numpy 等科学计算包）
	
TypeScript（Node & 浏览器）
	
导入时按需加载预编译包或挂在 sys_path 里的纯 Python .whl（支持 deny_packages 禁下特定包），启动占用约 50 MiB；需注意它不提供面向恶意代码的强沙箱隔离，不可信代码应下沉到 L2/L3。


QuickJS
	
node / js（quickjs-ng WASI 构建）
	
Python & TypeScript（不含 Cloudflare Workers）
	
支持 ES2023 及高频 Node API（fs、path、process、Buffer、readline、require），-p 原生支持顶层 await；无 npm、无网络访问。

一个实用配置细节：只需几行 YAML 就能把 python3 和 node 同时接进工作区，且每个 Runtime 默认只认自己语言的解释器名（`@python` / `@js`）：

```markdown
mode: exec
machines:
  py:
    provider: in_process
    runtime: monty
    max_memory: 64M
  js:
    provider: in_process
    runtime: quickjs
    home: /path/to/quickjs
```

## 动态路由与跨机器管道：把重代码送走，把外壳留在原地

当工作区里同时配置了 L1 进程内 Monty、L2 Docker 容器 box 和 L3 远程显卡容器 gpu 时，Agent 敲下任意一行命令，Mirage 通过**策略路由 + 五级分派**机制自动决定去向。

用 route_policy 按路径、库依赖或会话动态分流

策略钩子支持两种粒度的路由（[policy/base.py](https://github.com/strukto-ai/mirage/blob/main/python/mirage/policy/base.py#L56-L72)）：

- **行级路由（pre_execute）**：把整条命令行派往指定机器。比如路径落入 /jobs/gpu/ 去 GPU 容器、落入 /jobs/ 去普通 CPU 容器，其余轻量脚本留在本地 Monty；也可以直接返回 {"kind": "route", "machine": ctx["session_id"]}，给每个 Agent 会话绑定专属容器。
- **单命令级路由（pre_command）**：同一行里只搬走某一个重命令。例如 ls; python3 train.py，ls 留在 Mirage 本地秒完，只有参数里带 torch 的 python3 被送去 GPU 机器。

```markdown
# 行级路由示例（route.py）：按访问路径自动分流到不同算力层
def pre_execute(ctx):
    paths = [p for c in ctx["commands"] for p in c["paths"]]
    if any(p.startswith("/jobs/gpu/") for p in paths):
        return {"kind": "route", "machine": "gpu"}
    if any(p.startswith("/jobs/") for p in paths):
        return {"kind": "route", "machine": "box"}
    # 返回 None 时交由默认 captures 留在本地 Monty 执行
```

如果策略钩子没有强行指派机器（或未放行被 deny / ask 拦截），分派器会按五级优先级依次查找归宿（[lookup.py](https://github.com/strukto-ai/mirage/blob/main/python/mirage/workspace/lookup/lookup.py)、[resolved.py](https://github.com/strukto-ai/mirage/blob/main/python/mirage/workspace/executor/command/resolved.py)、[routing.py](https://github.com/strukto-ai/mirage/blob/main/python/mirage/workspace/executor/command/routing.py)）：

1. **Shell 状态内置命令（cd / export、Shell 函数）**：留在当前 Session 内存原地修改状态；
2. **VFS 文件命令（ls / cat / grep）**：所有操作路径全部落在同一台沙箱的 MachineVFS 上时，整条下推到沙箱本地满速运行；跨源操作则留在 Mirage 进程内处理；
3. **Virtual CLI（gh / slack / wiki）**：留在 Mirage 进程内，直调宿主机内存里的凭证 Accessor 访问上游 API；
4. **外部程序（python3 / node / pytest / gcc）**：按机器 captures 匹配，轻量脚本留在 in_process 沙箱，重依赖与编译任务转发给 Docker / E2B / GPU；
5. **未命中任何目标（Consumer.UNKNOWN）**：直接返回 command not found。

**跨机器管道：单段远端执行，全链流式粘合**

这种路由设计最有意思的结果，是让 Agent 能用一根普通的 Unix 管道把不同机器上的算力串起来：

```markdown
cat /s3/train.csv | python3 /jobs/gpu/train.py | tee /s3/result.log
```

翻看 [command/external.py](https://github.com/strukto-ai/mirage/blob/main/python/mirage/workspace/executor/command/external.py#L78-L160) 第 87 行的注释，里面用一句话点明了实现原则：***"Execute one admitted program; its surrounding shell stays in Mirage."***

![Figure 5](./images/figure-05.jpg)

实际执行时，第 1 段 cat /s3/train.csv 和第 3 段 tee /s3/result.log 都留在 Mirage 进程内运行；只有被路由到 GPU 的第 2 段 python3 /jobs/gpu/train.py 通过 run_external() 送到远程 GPU 容器。Mirage 在宿主机侧把 BytePipe 1 的 64 KB 流式字节喂给远程进程的 stdin，再把远程 stdout 实时接回 BytePipe 2（连 2>&1 的合并顺序也一并透传保真）。对 Agent 来说，整条管道和在本机跑毫无区别；而在底层，数据无需提前落盘、凭据无需进沙箱，昂贵的 GPU 也只为真正需要它的那一段计算买单。

至此，Mirage 的数据面与执行面都已经合拢：日常检索靠纯用户态 Rust AST + 64 KB 内存管道和四道防 OOM 闸门稳跑高并发，轻脚本落进毫秒级进程内沙箱，重依赖和不可信代码通过动态路由无缝切进容器或 MicroVM。

数据能读、命令能跑、沙箱能算之后，生产落地最绕不开的一道关就是安全与风控。下一篇《Mirage AgentVFS 解读（四）：多租户隔离、9 钩子 Policy 防线与人工审批》将拆解 Mirage 的 9 大生命周期钩子、Fail-Closed 多策略归并规则、外网出站控制，以及高危动作挂起等待人工审批的完整状态机。

---

## 第三部分：评论区总结内容

### 1. 元信息与采样说明

- **原帖链接**：https://x.com/xiangnong111/status/2135693648092442662
- **作者**：ssldy（@xiangnong111）
- **采样视图**：`relevance`（0 条，未达 20 条阈值跳过 `recency` 视图）
- **去重总条数**：0 条（未触达 100 条上限）
- **说明**：本帖为作者同日连发系列（一至四篇）的第 3 篇，抓取窗口内暂无公开回复评论。

### 2. 总体概览与情绪分布

- **有效评论总计**：0 条
  - 实质人类讨论：0 条
  - 原作者回复：0 条
  - 简短互动 / 表情：0 条
  - AI Bot 召唤指令：0 条
  - 疑似引流广告：0 条

```mermaid
flowchart LR
  A["抓取去重 (0)"] --> B["暂无公开评论 (0)"]
```

**一句话核心结论**：抓取时该帖尚无读者留言，讨论热度目前集中在同系列第 1 篇（总览）与第 2 篇（数据面）。

### 3. 原作者官方补充

暂无评论区作者补充。

### 4. 核心讨论主题归类

暂无有效公开评论可供归类。

### 5. 实操建议 / 共识提炼

暂无评论区共识；可结合正文中的 `route_policy` 分流策略与 4 道 OOM 闸门设计直接落地评估。
