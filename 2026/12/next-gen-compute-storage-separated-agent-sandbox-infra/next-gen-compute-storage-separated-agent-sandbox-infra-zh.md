# 我视野里的下一代存算分离 Agent Sandbox Infra（概要总结 · 原文归档 · 评论洞察）

> **原稿语言**：中文（跳过翻译，完整收录原文）
> **作者**：Max Xu (@maxxu33)
> **发布时间**：2026-12-20T17:43:07.000Z
> **原文链接**：https://x.com/maxxu33/status/2136766146883752244
> **配套本地文件**：[原始抓稿](./next-gen-compute-storage-separated-agent-sandbox-infra.md) ｜ [独立评论区报告](./comments-summary.md)

![Cover](./images/cover.jpg)

---

## 第一部分：整篇文章概要总结

### 1.1 一句话定位

作者结合 Agent 应用开发与 Sandbox Infra 实践，提出下一代存算分离 Agent 基础设施的核心范式：**将文件系统（FS）提升为常驻、可分支的 Agent State（Always-On Workspace），将完整内核操作系统（OS）还原为按需附着、可动态换规格的纯计算层（On-Demand Compute）**，并系统拆解了该路线的选型取舍、并发续跑语义与底座存储工程难题。

### 1.2 核心观点

- **传统“一任务一 VM”的空转浪费已难以为继**：Modal 数据显示典型 Agent Sandbox 超过一半生命周期 CPU 低于峰值 6%；E2B 的 auto-resume 哪怕只读一个文件也会唤醒整机并保活至少 5 分钟；在 GPT-6.3 Astra 等多模态任务引入 GPU 需求后，这种浪费成倍放大。
- **FS 应与对话记录平级，成为一等公民 Agent State**：以 Pi Durable 为例，结构化 JSON Document 能随对话事务提交与 fork，而工作目录里的 `plan.md` 却被锁在外部容器里造成状态割裂；将 FS 独立出来才能做到 Always-On、低成本直连读写与版本化分支。
- **对 `just-bash` 和 `Mirage` 两条中间层路线持保留意见**：
  - `just-bash`（用户态模拟壳 + VM 兜底）：长尾命令永远追不完，且容易出现静默语义分裂（如默认 `rg` 大小写策略不同）；
  - `Mirage`（虚拟终端中间件）：把路由与多机编排揉进代理层导致抽象泄漏（依赖扫描命令行猜算力规格），底层实例启停问题仍需底座自己解。
- **显式拆分暂停续跑的两套语义**：外部修改在 Compute 暂停期间将主干推进到 `W@v2` 时，不应试图把老进程内存与新文件自动合并，而是拆分为 `resume(A)`（绑定旧视图 `W@v1` 在隔离分支续跑）与 `attach(W@v2)`（起新进程挂载最新主干）。
- **挂载进 VM 时块设备仍是性能最稳的视图**：FUSE/virtio-fs 在小文件元数据密集操作下性能大幅劣化（Cloudflare Computer `npm install` 慢近 2 倍且回传耗时极长；Modal 改用 `virtio-blk` 后 `bun install` 从 12.5s 降至 1.07s），但块设备路线需攻克“高频 CoW 长链/死块”与“用户态离线写入”两大挑战。
- **衡量存算分离好坏的两大核心指标**：**附着延迟**（决定敢不敢按需拉起 VM）与**交接延迟**（决定活干完敢不敢立刻释放机器）。

### 1.3 方法论（路线对比与双原语架构）

```mermaid
flowchart LR
    H["Agent Harness<br/>(对话 / 计划 / 事务)"] -->|"直连 API: read/write/edit/fork<br/>(零算力占用)"| W["Always-On Workspace<br/>(FS 即 State，支持版本分支)"]
    H -->|"显式声明算力规格 exec<br/>(2 vCPU / GPU)"| C["On-Demand Compute<br/>(完整 Linux 内核 microVM)"]
    C <-->|"高速挂载 /workspace<br/>(块设备视图)"| W
```

| 路线 | 弹性与解耦方式 | 适用场景 | 主要顾虑 |
| --- | --- | --- | --- |
| 传统常驻 Sandbox | 一任务一 VM/容器，靠 timeout 休眠 | 早期快速落地、高强度连续编码 | 空转率高；读文件也会唤醒整机续期 |
| `just-bash`（模拟壳 + VM） | TS 重写 Bash 与常见命令拦轻操作 | 检索类、轻量文本与数据分析 | 难覆盖原生二进制；双栈存在静默语义分裂 |
| `Mirage`（虚拟终端中间件） | 统一 VFS + 虚拟 CLI + 命令级路由 | 多 SaaS 聚合接入、统一审计鉴权 | 中间件过重、抽象泄漏；未解底座生命周期 |
| **双态 Workspace + 按需 microVM** | **State 独立常驻，完整 Linux 按需附着** | **通用多模态、长周期 General Agent** | **底座存储工程难度高（CoW 长链与离线写）** |

### 1.4 关键启示与实操避坑

- **把算力规格决策留给上层显式声明**：不要在 Infra 层扫描命令行猜测是否需要 GPU，由 Harness 在发起 `exec` 时明确传入资源规格，Infra 专注压低附着与交接延迟。
- **关注两条可落地的底座存储思路**：
  - 用 **Flat 索引 + 按 chunk compaction** 化解高频 CoW 快照长链与死块（如 [GlideFS](https://github.com/beyondoss/glidefs) 的 `VolumeManifest` 方案）；
  - 探索将块设备作为底层版本化存储的一种挂载“视图”，同时支持用户态直读直写与分支提交（如早期项目 [Bowl](https://bowl.dev/)）。
- **警惕静默语义差异与内存/磁盘不一致**：维护模拟 shell 兜底方案容易踩坑（无报错但结果不同）；带高初始化成本内存快照的 VM 必须避免默认静默覆盖暂停期间的外部文件改动。
- **落地前先对齐真实收益边界**：当 GPU 正在后台渲染等计算本就活跃时，外置文件读写不会减少算力占用；真正的节流点在于消除“纯状态操作唤醒整机”和“长任务按峰值规格全程预留”。

---

## 第二部分：文章完整原文

# 我视野里的下一代存算分离 Agent Sandbox Infra

先直接说我现阶段最核心的一个想法：对 Agent 来说，**File System（FS）应该是 State 的一部分**，Agent 应该不需要启动 Sandbox 就能直接读写它的 State；而 **Operating System（OS）是开放的 General Compute**，理想状态下可以像 Serverless 一样按 tool call 按需附着、用完就还。

我曾经做过一段时间的 Agent 应用开发，现在在做 Agent Sandbox。这篇文章算是把最近产生的思考整理出来。

![Figure 1](./images/figure-01.jpg)
*传统模式把 FS 锁在虚拟机里，读写与执行都得唤醒整机；解耦后 FS 作为常驻 State 直连读写，OS 仅在执行程序时按需附着并挂载同一份 Workspace。*

之所以想把这两层拆开，背后其实还是云服务永恒的追求：把弹性做细，尽量减少 idle resource。过去一年，给每个任务或会话单独配一个容器或一台虚拟机，早期最省心。但规模上来以后，资源空转的问题就藏不住了。

Modal 在 2026 年 11 月披露过一组[数据](https://modal.com/blog/sandbox-bursting)：一个典型的 Agent Sandbox 在其生命周期内，有超过一半的时间 CPU 使用率低于峰值的 6%。大量时间花在模型思考、用户看结果和简单文件读取上。单纯靠 idle timeout 自动 pause 也不太够——比如在 [E2B 的 auto-resume 机制](https://docs.e2b.dev/sandbox/auto-resume)里，Sandbox 暂停后只要调一次 `sandbox.files.read()`，就会唤醒整台虚拟机并重启最短 5 分钟的保活周期。

更何况 Agent 对执行环境规格的需求还在往更重的地方走：像最近 [GPT-6.3 Astra](https://learn.chatgpt.com/docs/whats-new/gpt-63-astra) 火起来之后，大家开始觉得 Agent 也应该能搞 3D 艺术和场景渲染，这又对执行环境提出了 GPU 的需求。如果为了读一个文件，就得把整台机器甚至带 GPU 的实例拉起来再空转几分钟，这种资源浪费显然会越来越难以接受。

## FS 是 State，OS 是 Compute

过去做 Sandbox，大家大多习惯把文件系统当成虚拟机的附属品——机器在，文件就在；机器休眠，文件也被锁在虚拟机快照里。最近看 [Pi Durable](https://pi.dev/durable) 的设计时，这种绑定带来的别扭之处挺明显的。

Pi Durable 把一个长周期 Agent 的核心状态都做成了持久化存储：对话记录、进行中的工具任务 checkpoint，以及应用自定义的 [Document](https://github.com/earendil-works/pi/tree/main/packages/durable#your-own-state)（例如一份结构化的任务计划），全部在同一个存储事务里原子提交。跑 Harness 的进程挂了，新进程打开同一份 SQLite 或 Durable Object 存储就能接着往下跑，不用关心旧进程内存里留了什么。

更有意思的是它的 [conversation fork](https://github.com/earendil-works/pi/tree/main/packages/durable#more-conversations-and-forks) 机制：应用可以从历史对话的任意一条记录分叉出新会话，挂在会话上的 Document 甚至可以声明 asOf 策略，自动回退到分叉那一刻的状态。

可是在真实任务里，Agent 维护的计划、写到一半的代码、修改中的文稿，绝大多数都不会写成应用层的 JSON Document，而是直接落在工作目录里的 plan.md 和各类文件中。在 Pi Durable 里，文件并不归这套事务存储管，而是交给外部接入的 [ExecutionEnv](https://github.com/earendil-works/pi/tree/main/packages/durable#environment)（本地目录或某个容器）。

这就造成了一种有点割裂的局面：同一份计划，存成 JSON Document 就是一等公民的 Agent State，能跟着对话一起 checkpoint 和 fork；写成 plan.md 就变成了某台机器里的外部状态。对话回退到了分叉点，工作目录里的文件却已经改掉了。

我越来越觉得，把工作区文件划在 Agent State 之外不太顺手。对 Agent 来说，FS 本来就像 State 的一部分，而且是很好用的一套接口——模型既可以用它读写几 KB 的计划和配置，也可以让两个程序通过一个文件路径交换几 GB 的视频或模型权重，完全不用塞进 context。如果按 State 来理解它，它或许更适合和对话记录处在平级的地位：**Always-On、不依赖某台机器存活、支持低成本直接读写以及版本化分支。**

那 OS 对 Agent 又意味着什么？如果一个 Agent 的任务边界比较固定，把所有动作封装成专用 Tool 就够了，确实用不上 OS。General Agent 离不开 OS，是因为写应用的时候不太可能提前穷举用户会抛出来的每一种需求。

用户今天让 Agent 改两行脚本，明天可能要剪一段视频（FFmpeg）、做一次 3D 渲染（Blender）、拉一个没听过的开源仓库现场编译，或者起一个无头浏览器把两版方案排成 PDF。至少在目前，一套完整的 Linux 内核加上几十年的原生软件生态，还是我能想到最 general 的执行环境。这么看下来，OS 对 Agent 最值钱的地方，大概是按需提供开放的计算能力，而不一定是替它保管文件。

把这两层拆开这件事，前段时间读到 Cloudflare 的 [Your agent needs a computer, not a container](https://blog.cloudflare.com/cloudflare-computer/) 时我很有共鸣。之前在生产环境做 Agent 应用时，我也独立产生过很相似的想法——把文件系统放进 Durable Object 里作为常驻状态层，只有需要原生程序时才挂进 Linux 容器。

上周末我还顺手做了个小 demo UnDoc 来验证这种「Durable FS, On-Demand OS」的思路：读写文件直接走 SQLite 和 Durable Objects，只有真正执行 Bash 时才按 tool call 拉起运行在 Cloudflare Workers 里的 unkernel，跑完就立刻关掉 sandbox。

![Figure 2](./images/figure-02.jpg)
*Max Xu
@maxxu33
·
12月21日
发现 Cloudflare Workers 能跑 unkernel 后，我周末做了个小玩具 UnDoc，居然产生了很奇妙的化学反应。

核心理念是 Durable FS, On-Demand OS，UnDoc 算是一个小验证：

• 读写文件 → 直接走 SQLite 和 Durable Objects
• 执行 Bash → 才在 Worker 里启动 unkernel，tool call 结束后激进地关闭
显示更多
0:15
0:14
12
16
173*

## 为什么我对 just-bash 和 Mirage 有些保留

在“提升弹性”和“存算解耦”这个大方向上，行业里很快分出了两条路。我很认同 Cloudflare 把 Workspace 独立出来的思路，但对于在 Harness 和真实 Linux 之间再造一层“轻量模拟壳”或“重型虚拟终端”的路线，我个人稍微有些保留。

这条路线的两个典型代表是 Vercel 的 [just-bash](https://github.com/vercel-labs/just-bash/tree/main/packages/just-bash)（也是 Cloudflare Computer Isolate 执行层的底座）和 Strukto 的 [Mirage](https://docs.mirage.strukto.ai/home/introduction)。高策在《[小议 agent Harness 设计上的 tradeoff](https://gaocegege.com/Blog/genai/server-side-agent)》里也提到过先用轻量 JS runtime 拦掉大多数请求、必要时再 fallback 到 microVM 的思路。这种方案放在垂直场景里很合理，但放到 General Agent Sandbox Infra 底座上，我觉得还是有几个比较让人纠结的地方。

这里先叠个甲：我对这两条路有保留，并不是忌惮去干 dirty work。做 Infra 本来就是要去做那些难而正确的事情。我只是想聊聊，同样要投入大量工程精力，在我看来哪一套抽象方向会更“正确”一些。

**just-bash：用户态模拟 Linux 的长尾和双栈分裂**

just-bash 用 TypeScript 在进程内模拟 Bash 和几十个常用命令，再通过 WASM 接进 CPython、sqlite3，做轻量检索 Agent 确实很轻巧。但拿它给 General Agent 当轻量前置层，有两个绕不开的问题：

- 一是用户态重造 Linux 总有追不完的长尾，它自己也坦言没有 VM 隔离、Node worker 兜不住 WASM 的线性内存，剪视频、3D 渲染、原生编译这些重活最后还是得切回完整 VM；
- 二是“模拟壳 + 真 VM”的双栈结构容易出现静默语义分裂——比如 just-bash 的 [rg](https://github.com/vercel-labs/just-bash/tree/main/packages/just-bash#ripgrep-compatibility) 默认开启 smart-case，而原生 ripgrep 默认区分大小写，两边都不报错、结果却悄悄不同。

与其多维护一层模拟 shell，不如直接把读、写、列目录做成 Workspace 的一等文件 API 来绕开 VM；真要调 bash 时，给模型一个行为一致的真实 Linux 反而更省心。

**Mirage：很聪明的抽象，但做底层 Infra 可能太重了**

Mirage 更进一步，把 S3、Google Drive、Slack 等 SaaS 和后端机器统一挂成一棵虚拟文件树，由进程内虚拟终端拦截命令并下推到各平台搜索 API，减少 MCP tool 的 token 占用，这个产品思路很聪明。

但做通用底座，它在中间件层揉进了太多编排职责，抽象泄漏也比较明显：按它的[路由策略](https://docs.mirage.strukto.ai/home/policy/route-machine)和[多机示例](https://docs.mirage.strukto.ai/home/examples/multi-machine-terminal)，系统靠扫描命令行和脚本依赖来决定派给哪台机器（比如看到 torch 去 GPU），代码稍微拆模块或动态导入就容易误判，算力规格其实由上层 Harness 显式声明更稳妥；同时远端机器要靠 sshfs 或 [mirage-fuse](https://docs.mirage.strukto.ai/home/setup/machine/overview.md) 反挂工作区、用 `/tmp: "@gpu"` 区分各自环境，底层容器和 GPU 主机也仍需用户自行启停。

它更像架在现有沙箱之上的一层重代理栈，底座按需弹性和存算交接的问题还是得回到底层解。

如果把这几种思路放在一起对比，大概能看出各自的取舍：

**① 传统常驻 Sandbox**

- 弹性与解耦：一任务一 VM/容器，靠 timeout 自动休眠。
- 适合场景：早期快速落地、全程高强度编码。
- 主要顾虑：空转偏高；简单文件读写也会唤醒整机并续期。

**② just-bash（模拟壳 + VM 兜底）**

- 弹性与解耦：TS 重写 Bash 与常见命令，拦截轻操作。
- 适合场景：检索类、轻量文本与数据分析。
- 主要顾虑：难覆盖原生二进制生态；双栈容易出现静默语义差异。

**③ Mirage（虚拟终端中间件）**

- 弹性与解耦：统一 VFS + 虚拟 CLI + 命令级多机路由。
- 适合场景：多 SaaS 聚合接入、统一审计鉴权。
- 主要顾虑：中间件偏重，跨机 FUSE 与路由抽象有泄漏；未解决底座生命周期。

**④ 双态 Workspace + 按需 microVM**

- 弹性与解耦：State 独立常驻，完整 Linux 按 tool call 附着。
- 适合场景：通用多模态、长周期 General Agent。
- 主要顾虑：底座存储工程难度高。

## 两个原语：Always-On Workspace 与按需附着 Compute

我自己心目中的下一代 Agent Sandbox Infra 其实定义挺简单的，大概就两个边界比较清楚的原语：

- **Workspace（Always-On 的双态工作区）**：Agent State 的文件承载层，和 Pi Durable 里的对话记录、任务进度处于平级地位。没有虚拟机运行时，Harness 可以像操作 Durable Object 一样直接通过低成本 API 做 read、write、edit、list，并支持轻量级的版本快照与 fork。需要跑程序时，同一份 Workspace 又能作为标准目录挂载到 Linux 的 /workspace 下，让原生二进制程序不用改造就能直接打开文件。
- **Compute（按需附着、可换规格的完整内核 microVM）**：纯计算层，提供完整的 Linux 内核和硬件级隔离，但长期状态的生命周期不受这台 microVM 启停的影响。我理想中的 Compute 如果能把 pause 和 resume 做得足够快，快到系统有能力按 tool call 粒度按需唤醒、用完即还，那就很有意思了；同时每次 attach 到同一个 Workspace 时，可以按当前步骤的需要动态选配规格——预处理挂 2 vCPU，渲染再挂 GPU。

顺着这套模型看，弹性带来的资源利用率提升具体落在哪儿也会更清楚。当然，并不是把所有文件操作挪出 VM 都能减少资源占用。如果 Blender 正在后台渲染，GPU 机器本来就处于活跃状态，此时 Agent 读一百次进度文件，挪到外面并不会减少一秒钟的 GPU 占用。真正值得消掉的 idle resource，主要来自两类场景：

1. **为纯状态操作唤醒整机**：第二天用户回来，问昨天最后渲到了哪一帧，或者想先改两行配置参数。走 Workspace API 直接读写，底层无需启动任何虚拟机，GPU 实例压根不用起床。
2. **为整个长任务按峰值规格预留**：在一个完整的任务生命周期里，读配置、跑预处理脚本、改参数、等用户确认、正式渲染，每一步需要的硬件完全不同。把 Compute 和 Workspace 拆开后，系统不再需要在任务创建那一刻就赌一个峰值配置。

![Figure 3](./images/figure-03.jpg)
*同一个长任务横跨五步调用：Workspace 全程常驻可读写，Compute 仅在两次 exec 时按需附着并切换规格（2 vCPU 与 GPU），读写与等待期间零算力占用。*

在这条执行流里，Workspace 始终在线，Compute 只在真正需要 Linux 的两次 exec 中出现。以一个 3D 渲染任务为例，Agent 先附着一台 2 vCPU 的小实例，解压素材、检查模型依赖、生成场景文件，做完这些就把实例释放掉。接下来，Agent 可以直接通过 Workspace API 读写文件、调整渲染参数，在模型思考和等待用户确认的这段时间里，底层不需要保留任何计算实例。直到用户确认要正式渲染时，才给同一份 Workspace 附着一台带 GPU 的 microVM。

如果用户中途改变了主意，不打算渲染了，整个任务跑下来，连一张 GPU 都不用申请**。** 至于哪一步需要什么规格的算力，由 Harness 或 Agent 在发起 exec 时显式声明，Infra 这边专心把附着和唤醒做快就好，不用去猜命令里藏着什么意图。

## 拆开之后的新问题：暂停期间文件变了，怎么“继续”？

如果每一次 exec 都只是跑完即退的无状态短进程，上面两个原语就已经够用了。但落到真实生产场景，很快就会遇到另一个比较绕的问题：有些进程本身的冷初始化代价很高，例如 Blender 加载一个复杂 3D 场景要花十几分钟，或者一个 Python 进程已经在内存里载入了数 GB 的中间数据结构。这时候即便 FS 已经独立成了 Workspace，OS 进程内存里依然有值得保留的执行现场，我们还是希望能把这台 Compute pause 下来、下次直接 resume。

矛盾跟着就来了。既然 Workspace 是 Always-On 的，在 Compute A 暂停期间，Harness 或用户完全可能通过外部文件 API 修改了 scene.json（比如删掉了一个模型物体），让工作区从 W@v1 演进到了 W@v2。

如果此时把 Compute A 直接恢复回来，就算底层文件系统保证它下一次 open() 读到的是最新版，Python 或 Blender 内存里早已反序列化出来的旧对象也不会自动同步。更麻烦的是，如果进程退出时顺手把内存里的场景自动保存回磁盘，还会把外部刚刚做的修改悄悄覆盖掉。

![Figure 4](./images/figure-04.jpg)
*暂停期间外部修改把主干从 W@v1 推到 W@v2 后，显式拆开两种续跑语义：resume(A) 让原进程绑定 W@v1 在隔离分支续跑，attach(W@v2) 起新进程挂载最新主干。*

上交 IPADS 团队的 [DeltaBox](https://arxiv.org/html/2605.22781v3) 研究了如何在同一台 microVM 内将进程状态与受管文件系统配对做高速的 checkpoint 和回滚，把内存现场和文件视图锁在同一个时间点。顺着这个思路，我觉得 Infra 层比较稳妥的做法，或许不是试图把“老进程内存”和“外部新文件”自动合并，而是干脆把两种语义显式分开：

- **resume(A)** 明确意味着恢复当时的进程以及与它匹配的 W@v1 文件视图，在隔离分支上续跑，不悄悄覆盖主干。上层应用可以先恢复带内存快照的 VM，再用一段程序把这期间的 diff 写进去；
- 如果要基于外部刚改好的 **W@v2** 继续工作，就对 W@v2 发起一次新的 **attach** 起新进程。

至于某些原生支持热加载的应用要不要直连最新文件，留给上层按需选择就好，没必要设成默认行为。

## 落回底座：还要用块设备吗？

聊完原语落回存储底座，第一反应往往是用对象存储或 SQLite 做 Workspace，进 Linux 时挂一层 FUSE 就行了。但站在真实计算负载的视角看，我依然觉得**块设备是很稳妥的方案**——或者说，至少挂载在 VM 上读写的时候，它应该是一个块设备。

把块设备直接交给 Guest Linux，让内核用成熟的 ext4/xfs 驱动独占管理文件系统，无论是装依赖、编译大型代码库，还是顺序读写 GB 级视频素材，都能拿到接近本地盘的性能和完整的 POSIX 兼容性。

反过来，跨边界透传文件语义的 FUSE 或 virtio-fs，一旦碰到密集的小文件元数据操作，性能墙会来得很快。Cloudflare Computer 的[性能文档](https://github.com/cloudflare/computer/blob/main/docs/19_performance.md)给过一组很诚实的实测：在 standard-2 容器里对 cloudflare/sandbox-sdk（854 个包、36,675 个文件）跑一次完整 npm install，走 FUSE 挂载花了 124.7 秒，耗时接近容器本地 ext4（63.9 秒）的两倍。而且这个计时在命令返回时就停了，后面把三万多个文件同步回 Durable Object 的大头还没算进去——文档引用的 issue #179 里，单是一次 120 秒超时后的部分文件回传就又拖了约 3 分钟。

Modal 在做 [VM Sandboxes 文件系统](https://modal.com/blog/vm-sandbox-filesystem)时也撞上了同一堵墙：最初用 virtio-fs 透传宿主机文件系统，每次 chown 都要跨 VM 边界往返 3 次，一次递归 chown 的耗时从 4 秒增加到 1 分钟以上；后来换成基于 virtio-blk 的块方案 ImageFS-blk，让 Guest Linux 原生 ext4 在本地消化目录和权限元数据，bun install 的耗时直接从 12.5 秒降到了 1.07 秒，约为原来的 1/12。

但就像 Modal 在那篇文章里提到的，块设备也有它天然的缺陷：一旦宿主机只说“块”的语言，就失去了直接理解和操作虚拟机内文件系统的能力。因此底层到底选哪条路线，我还是保持 open mind，最终看实际性能做技术决策。但如果沿着块设备往“双态 Workspace”走，眼下至少绕不开两个比较硬的工程问题：

**挑战一：高频 CoW 快照的长链与死块**

如果系统按 tool call 粒度频繁 pause/resume，还要支持 Workspace 的历史版本与 fork，传统的“块设备 + CoW”方案会很快叠出几十甚至上百代增量快照。快照链一长，读取很久没改动过的文件就要跨多层溯源，读写性能会被读放大拖慢；同时，Agent 经常生成又删除大体积临时产物，只要老版本快照还在引用这些块，就会留下大量难以回收的死块，占掉存储空间并拉高 GC 复杂度。

这块其实已经有挺值得参考的项目，比如 [GlideFS](https://github.com/beyondoss/glidefs) 的 flat 索引方案。它不维护传统的父子快照依赖链，而是让每个卷和快照都直接持有一份扁平的 VolumeManifest，把 128 MiB 的 chunk 映射到对应的 S3 pack 上，fork 和快照只需拷贝这份轻量的 manifest；当单个 chunk 累积的 pack 数超过阈值（默认 16 个）或死块率超过 50% 时，再按 chunk 做 compaction 合并成单个 pack，旧 pack 交给独立的 GC 按引用扫描回收。这套 flat 索引加按 chunk 合并的思路，或许就是高频 CoW 长链和死块问题的一个可行解法，代价是存储 GC 变得复杂。

**挑战二：用户态离线操作块设备的写入难题**

当没有虚拟机运行时，宿主机或状态服务要在用户态直接响应 `workspace.read()` 和 workspace.write()，手里拿到的其实是一组底层块。只读解析相对可控，顺着文件系统的超级块和 inode 索引就能把数据拼出来；但要在用户态**离线写入**一个文件就难得多——一个文件可能分散在多个不连续的数据块上，任何内容或长度变化都会牵动 inode、目录项、extent 树、块分配位图和日志等一整套元数据，不仅容易写坏文件系统，还要处理与待恢复内存快照里内核 Page Cache 的一致性问题。

不过这个方向也已经冒出了一些很有意思的尝试，我觉得块设备也可以是底层存储的一种“视图”。比如 [Bowl](https://bowl.dev/) 虽然是一个非常早期的 Agent Sandbox 项目，但是让人耳目一新。它把版本化卷设计成既能通过 vhost-user-blk 以 CoW ext4 块设备挂进 Firecracker microVM，又能在没有沙箱运行时直接通过 bowl volume fs 读写文件并做分支提交。看上去它已经把这套双态 Workspace 的核心路径干出来了，很期待它接下来的发展。

## 写在最后

上面聊到的这两个底座问题，落到生产里肯定都不轻松，我自己也还在边做边摸索。至于底层最终是沿块设备一路啃到底，还是会冒出更巧妙的存储抽象，其实没必要现在就下定论。

如果真要挑一个落脚点，来判断一套存算分离的 Agent Sandbox Infra 到底好不好用，我自己会最先看两段延迟：一是**附着延迟**，从 exec 发出到 Linux 里的进程真正读到工作区第一份数据要多久，它决定了我们敢不敢在 tool call 触发高级计算需求时再去现挂 VM；二是**交接延迟**，从进程退出到机器可以安全释放、外部 API 也能读到完整结果要多久，它决定了活干完之后敢不敢立刻把机器还回去。

回看云计算过去十年的演进，云原生数据库（OLAP、OLTP）和大数据系统大多都走过“存算绑定 → 存算分离 → 走向 Serverless”这条路。Agent Sandbox 也许会有类似的拐点：把 FS 归还给 State，让 OS 回归按需附着的 Compute。只有把这两段切换延迟压到足够低，Agent 才真正有机会像 Serverless 一样按需使用算力。

这些想法我自己也还在不断推敲、验证。很多地方肯定不成熟。欢迎拍砖，一起聊聊。

---

## 第三部分：评论区总结内容

### 1. 元信息与采样说明

- **原帖链接**：https://x.com/maxxu33/status/2136766146883752244
- **作者**：Max Xu（`@maxxu33`）
- **采样视图**：`relevance`（111 条）+ `recency`（100 条）双视图合并去重
- **去重总条数**：122 条（按 `datetime` 降序截取最近 **100 条**，已触达 100 条上限）
- **时间跨度（UTC，采样窗口内）**：`2026-12-26T13:29:11.000Z` → `2026-12-27T15:49:09.000Z`

### 2. 总体概览与情绪分布

- **原作者回复**：25 条（25%）
- **实质人类讨论**：67 条（67%）
- **简短互动 / 情绪反馈**：6 条（6%）
- **AI Bot 召唤指令**：2 条（2%，均为 `@bot`）
- **疑似引流广告（已剔除）**：0 条（0%）

```mermaid
flowchart LR
    T["窗口精选 100 条 (总去重 122)"] --> H["实质讨论: 67 (67%)"]
    T --> A["原作者回复: 25 (25%)"]
    T --> S["简短互动: 6 (6%)"]
    T --> B["AI Bot 召唤: 2 (2%)"]
    T --> P["引流广告(已剔除): 0 (0%)"]
```

**一句话核心结论**：评论区罕见聚集了一批一线 Infra 与存储/文件系统作者（含 EROFS、Drive9、Sandswap 等团队），对“FS 是 State、OS 是 Compute”大方向高度认同，核心争论集中在 **tool call 粒度是否过度设计、LLM 偏爱 Bash 的惯性、块设备 vs 分层包格式（EROFS），以及并发写/事务边界/IO 搬运成本** 等生产级难题上。

### 3. 原作者官方补充（`@maxxu33` 重点回复精选）

作者在评论区高频回应了 25 次，补充了多项文章未展开的关键工程判断：

- **承认 LLM 调用惯性阻碍 Workspace API 落地**（[原评](https://x.com/maxxu33/status/2137140680745206248)）：由于 LLM 训练偏好组合使用 Bash/Python 工具，即使显式提供了 Workspace API，模型主动调用的倾向仍不理想。
- **区分 Agent 应用与 RL 场景的调度边界**（[原评](https://x.com/maxxu33/status/2137038819635683508)）：RL Sandbox 可以更激进、容忍少数 OOM（Pets vs Cattle），而本文立足于面向用户的 Agent 应用；收益最终取决于 Tool Call 分布中纯文件读写占比（[原评](https://x.com/maxxu33/status/2136818671507128765)）。
- **关于大 IO 与冷启动保活的现实折中**（[原评](https://x.com/maxxu33/status/2137040996945015168)、[原评](https://x.com/maxxu33/status/2137040139146998031)）：视频制作等重写入场景会产生数 GiB 脏块上传瓶颈；必须保活内存的场景依然存在，业务侧应做异步初始化尽快响应；实际工程上不会把挂卸做得过于极限（[原评](https://x.com/maxxu33/status/2137036598114156666)）。
- **关于并发写与强隔离**（[原评](https://x.com/maxxu33/status/2137037881940295753)、[原评](https://x.com/maxxu33/status/2137038975965724759)）：并发写的保守解法是严格保持单写者；生产环境不上强隔离“晚上会睡不着觉”。
- **对 EROFS multi-blob 增量分层格式的关注**（[原评](https://x.com/maxxu33/status/2136916498644164850)）：看到 EROFS 相关讨论后补充称，此前停留在只读 rootfs 印象，现在 multi-blob 增量打包已支持带完整目录结构并复用底层未改块，非常优雅。
- **对对话回滚联动的类比**（[原评](https://x.com/maxxu33/status/2137036923315097765)）：类似 Claude Code 在 Git 仓库里回滚对话时会询问是否同步回滚文件修改。
- **对 Mirage 与 FS 定位的补充**（[原评](https://x.com/maxxu33/status/2136825758593253506)）：认为 Mirage “万物皆文件”是为迁就模型 Bash 习惯，若训练转向 PTC 其价值会缩小；自己看重 FS 更多是为了吃到完整 Linux 生态红利。

### 4. 核心讨论主题归类

#### 4.1 高度共鸣：FS 归 State 成为共识，人机协作体验增益显著
- **`@gaocegege`**（[原评](https://x.com/gaocegege/status/2136818605090275497)，13 赞）：认为“FS 是 State、无需启 Sandbox 直接读写”本就应是共识，且做起来并不复杂。
- **`@sedibuilds`**（[原评](https://x.com/sedibuilds/status/2137130042614497360)）：指出实测中任务卡住时最痛苦的是文件锁在机器里看不到、插不上手；Workspace 独立出来后用户在等待期能直接改 `plan.md`、看中间产物，价值甚至超过省 idle 成本。
- **`@FeynmanZhou`**（[原评](https://x.com/FeynmanZhou/status/2137169152825848134)）、**`@zhngnng311623`**（[原评](https://x.com/zhngnng311623/status/2136869614806282583)）、**`@sll6lu`**（[原评](https://x.com/sll6lu/status/2136850239546146858)）、**`@joexxx81`**（[原评](https://x.com/joexxx81/status/2137078787426963925)）：一致认可解耦显著降低多模态/Always-On Agent 的空转成本与审计回滚门槛。
- **`@lambdua`**（[原评](https://x.com/lambdua/status/2136987884385423363)）与 **`@sai_krishpoluri`**（[原评](https://x.com/sai_krishpoluri/status/2136924277383250287)）：前者称团队已落地且发现多数业务只要 FS 不要 OS，后者将该文译成了英文分享。

#### 4.2 反对与理性降温：粒度太细与“过度设计”质疑
- **`@baiiisme`**（[原评](https://x.com/baiiisme/status/2137042647047180323)）：在生产落地大规模存算分离后的反馈——将沙盒恢复放到 **tool call 粒度太细**，每次恢复都有开销和失败风险、冲击系统稳定性，工程上粒度粗一些更稳。
- **`@xfgong`**（[原评](https://x.com/xfgong/status/2136987634887229798)，5 赞）：直言把 FS 当 Agent State 细管及 tool call 级计算分配在多数真实 Agent 场景属于**过度设计**，可能更适合 RL 场景。
- **`@Jameslinoi`**（[原评](https://x.com/Jameslinoi/status/2136816597402779797)）：认为常驻 FS 只是把成本转移到了冷启动、环境中断、并发一致性与编排复杂度，更适合混合方案。
- **`@konghayao`**（[原评](https://x.com/konghayao/status/2136840854451126274)）：认为大厂靠 Serverless 虚拟化沙箱 + 远程连接即可，存算分离与“有状态”仍是资源负担。
- **`@uucl0ud`**（[原评](https://x.com/uucl0ud/status/2136847166706790546)）质疑：如果能明确写入结束周期，为何不直接显式 delete 沙箱而存在 idle timeout？

#### 4.3 真实轨迹数据、Shell 连续性与模型习惯
- **`@hello2179346420`**（[原评](https://x.com/hello2179346420/status/2137214208291082565)）：分享对 `deepswe` 数百条轨迹的实测——按每轮调用统计仅约 **29%** 可靠文件读写检索完成，算上本地 Git 也只有 **37%** 左右；并提出除了占比，“连续多少轮无需唤醒沙箱”同样关键。
- **`@ThanksuTrump`**（[原评](https://x.com/ThanksuTrump/status/2137118282469826851)）：指出每次 bash 新起内核会丢失 `cd`、`export`、后台进程等 shell 状态，工具层必须改为显式传递 `cwd`/`env`。
- **`@gaocegege`**（[原评](https://x.com/gaocegege/status/2136826801506972014)、[原评](https://x.com/gaocegege/status/2136819792871068103)）：认为 Bash 只是早年 PTC（Programmatic Tool Calling）的特化实现；随着模型向 PTC 演进，Mirage 类“万物皆文件”会受冲击，未来是否必须 all-in FS 仍存疑问。
- **`@GuangweiW`**（[原评](https://x.com/GuangweiW/status/2137075047840043240)）：认同 `just-bash` 造成语义模糊，并追问简洁又够用的 FS API 最小原语集该如何划定。

#### 4.4 存储底座交锋：块设备 vs 分层包格式（EROFS）vs JuiceFS / 对象存储
- **`@hsiangkao`**（[原评](https://x.com/hsiangkao/status/2136906147080917502)、[原评](https://x.com/hsiangkao/status/2136919124437528941)，4 赞）：指出取决于沙箱抽象层次——VM 沙箱中块设备只是与内存、CPU 并列的状态之一，进程沙箱只需 `process + FS ENV`，“把所有状态归结为块设备毫无意义”；建议采用“模板 + dirty（磁盘/内存）”的可分层包格式来打包一致性快照，并分享了 ongoing 演讲材料。
- **`@Ceciliab0xo`**（[原评](https://x.com/Ceciliab0xo/status/2137149989776441650)）与 **`@csh01014`**（[原评](https://x.com/csh01014/status/2137116277672129005)）：联想到 **JuiceFS + Git** 组合，提醒 Agent 大量小文件随机读写 IO 挑战。
- **`@soulhacker_cn`**（[原评](https://x.com/soulhacker_cn/status/2137007656430961056)）：建议关注与 OS 沙箱整合、支持原生 POSIX 读写的高速对象存储。
- **`@xxxxxyy313`**（[原评](https://x.com/xxxxxyy313/status/2137013869298250206)）：提醒高频挂卸时必须把**依赖缓存单独分盘**，否则一次 `npm install` 就能拖垮 CoW 快照。
- **`@KevinKingKh`**（[原评](https://x.com/KevinKingKh/status/2136858141086417121)）：担心“移动数据”带来 IO 瓶颈，提出是否可以像 Spark 一样“存储池化、移动计算”。

#### 4.5 事务边界、并发写安全与相关开源实践
- **`@sunsky1125`**（[原评](https://x.com/sunsky1125/status/2136842542536950229)）：直击事务边界——若文件已切到 `W@v2` 而 `tool_result` 还没提交就超时重试，是否需先写临时分支再在 Harness 事务里原子翻指针？
- **`@Ledevlab`**（[原评](https://x.com/Ledevlab/status/2137011185329578305)）、**`@ResetTor`**（[原评](https://x.com/ResetTor/status/2136828953398813162)）、**`@XuYiwei1205`**（[原评](https://x.com/XuYiwei1205/status/2137204503736959365)）：追问多 Agent 并发写防覆盖锁、沙盒不存密钥时的鉴权层，以及读写延迟与分支一致性的权衡。
- **`@qiffang33`**（[原评](https://x.com/qiffang33/status/2136840549760110897)，PingCAP，4 赞）：介绍了正在做的 **Drive9**，同样走“FS 归常驻 State、Sandbox 归按需无状态”，并内置 `drive9/unkernel` 与 `drive9/just-bash` 适配。
- **`@joehuangsweden`**（[原评](https://x.com/joehuangsweden/status/2137128389773529533)、[原评](https://x.com/joehuangsweden/status/2137131789739327861)）：**Sandswap** 作者现身，表示思路与本文高度一致且已有公司在商用准备，同时分享了相关博客与 arXiv 报告。
- **`@thomasjiangcy`**（[原评](https://x.com/thomasjiangcy/status/2136852784653930712)，6 赞）：提及 `@archildata`；**`@Ronny_MiniMax`**（[原评](https://x.com/Ronny_MiniMax/status/2137207814544298056)）提及 `@henry19840301` 的相似理念文章。
- **`@mutou_leo_wood`**（[原评](https://x.com/mutou_leo_wood/status/2137097432672752101)）：抽象出“越贴近裸金属隔离越贵、越虚拟化隔离越便宜”的经典权衡；**`@winnerineast`**（[原评](https://x.com/winnerineast/status/2137025298894037300)）与 **`@yumizup`**（[原评](https://x.com/yumizup/status/2136850629050183793)）则调侃这本质上是“重新发明 Unix 文件系统 / 经典 OS 研究课题”。

### 5. 实操建议 / 共识提炼

1. **先做轨迹分布测量再定附着粒度**：在将 Sandbox 改造成按 tool call 挂卸前，先统计自身业务中“纯文件读写占比”和“连续免唤醒轮次”（参考 Coding Agent 实测仅 29%–37%），工程上适度放粗附着粒度以换取稳定性。
2. **依赖缓存独立分盘，默认保持单写者**：高频启停/CoW 快照架构中，把 `node_modules` 等大依赖缓存与工作区状态盘隔离，并发写优先采用单写者或分支后指针原子切换（写临时分支 + Harness 事务翻指针）。
3. **补齐无状态 Shell 的上下文显式传递**：如果每次 `exec` 都可能切换计算实例，需在工具契约中显式管理 `cwd`、`env` 与常驻后台服务（类似 trigger/lightweight service）。
4. **关注新兴存储路线并按抽象层次选型**：除块设备（`virtio-blk` / `vhost-user-blk`）外，值得同步跟踪 **EROFS multi-blob 分层增量格式**、**JuiceFS**、**Drive9**、**Sandswap** 与 **Bowl**；大写入负载（如视频剪辑）需单独评估脏块回传 IO 瓶颈。
5. **同时提升人机交互可见性**：把 FS 独立出 VM 的收益不止于节省 idle 算力，还让用户和独立 verifier 能在任务等待期直接查看/修改计划与中间产物。
