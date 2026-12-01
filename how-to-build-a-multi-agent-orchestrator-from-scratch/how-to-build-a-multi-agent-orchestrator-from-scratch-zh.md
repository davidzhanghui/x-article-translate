# 从零构建多 Agent 编排器：第一性原理架构与工程权衡（概要总结 · 全文翻译 · 评论洞察）

> **英文原标题**：How to Build a Multi-Agent Orchestrator from Scratch
> **作者**：Erwin（[@ErwinWu000](https://x.com/ErwinWu000)）
> **发布时间**：2026-11-30 15:04:06 UTC
> **原文链接**：https://x.com/ErwinWu000/status/2127418399672463751
> **配套本地文件**：[英文原稿](./how-to-build-a-multi-agent-orchestrator-from-scratch.md) ｜ [独立评论区报告](./comments-summary.md)

![Cover](./images/cover.jpg)

---

## 第一部分：整篇文章概要总结

### 1.1 一句话定位

本文以 T3 Code 和 Orca 两款代表性多 Agent 编排工具为解剖样本，从第一性原理出发拆解了**跨 Agent Harness（如把 Claude Code 与 Codex 放在同一张桌上协作）的四大系统工程难题**——能力注入、Agent 间通信、状态持久化与容错、以及切换模型时的上下文无损交接，并逐层给出了清晰的工程取舍框架。

### 1.2 核心观点

1. **先分清两层概念——Agent Harness ≠ 编排工具（Orchestration Tool）**：
   - Claude Code、Codex 属于**原生 Agent Harness**（围绕特定模型做过专门后训练的工具链与循环）；OpenCode、DeepSeek Harness 虽可接多模型，仍是在「单一 Harness 内共享同一套工具」。
   - T3 Code、Orca 位于更上一层，是**编排工具**：它们不替代底层原生 Harness，而是把彼此隔离、互不知晓的异构 Harness 包装成一个协作团队。
2. **第一层·能力注入（让模型知道自己在编排器里）**：核心路线是 **MCP** vs. **CLI + Skill**。MCP 胜在受约束解码带来的高调用合规性，但上下文 Token 开销大、无法做 Unix 管道组合；CLI + Skill 接入零摩擦、按需加载省上下文、能在单次 Bash 里用 `git diff | jq | for` 扇出多任务，缺点是手拼命令字符串容易写错参数。
3. **第二层·Agent 间通信（解决消息如何送达）**：核心路线是 **RPC 执行树（T3 Code 风格）** vs. **持久化邮箱队列（Orca / Actor Model 风格）**。RPC 简单但协调者容易沦为消息中继并导致主上下文膨胀；Mailbox 让每个 Agent 拥有独立邮箱地址与挂起/唤醒生命周期，支持 Worker 之间点对点异步通信，目前连 Claude Code Agent Teams（本地 JSON 文件）与 Codex Multi-Agent V2（进程内存队列）也在向 Mailbox 范式收敛。
4. **第三层·状态持久化与容错（防崩溃与防陈旧覆盖）**：底层都是外部数据库或带锁 JSON 文件，但防护阶段不同——T3 Code 用 **Transactional Outbox（事务发件箱）** 保证「派发前不丢单、不产生僵尸任务」，Orca 将逻辑 **Task** 与具体 **Dispatch Attempt（派发尝试）** 拆分并颁发唯一 Dispatch ID，保证「派发后超时复活的陈旧 Worker 无法覆写新结果」。生产级系统往往两者都要。
5. **第四层·跨模型切换的上下文交接（保住 Prompt Cache 与工具记忆）**：T3 Code 把会话拆成面向用户的总账 **AppThread** 与引擎映射表 **ProviderThread**（记录各 Harness 原生 session ID 与已同步游标）。当你从 Codex → Claude Code → 切回 Codex 时，只增量追加缺失的那几轮对话（Delta Sync），避免重开会话导致 Prompt Cache 失效和重复读代码库。

### 1.3 方法论：四层架构全景与核心路线对照

```mermaid
flowchart TB
    L4["第四层：上下文交接（Context Handoff）<br/>AppThread 用户总账 + ProviderThread 引擎映射游标 → Delta Sync 保缓存"]
    L3["第三层：状态持久化与容错（State & Fault Tolerance）<br/>派发前 Transactional Outbox 防僵尸任务 + 派发后 Task/Dispatch ID 防陈旧写覆盖"]
    L2["第二层：Agent 间通信（Inter-Agent Communication）<br/>RPC 执行树（简单但协调者成瓶颈） vs. 持久化 Mailbox 队列（Actor 模型支持 P2P）"]
    L1["第一层：能力注入（Capability Injection）<br/>MCP（高合规、高上下文成本） vs. CLI + Skill（零摩擦、可管道编排、按需加载）"]
    L0["底层原生 Agent Harnesses（彼此隔离）<br/>Claude Code ｜ Codex ｜ 其他终端 Coding Agent"]

    L4 --> L3 --> L2 --> L1 --> L0
```

| 架构层次 | 核心要解决的工程问题 | T3 Code 典型路线 | Orca 典型路线 | 生产级演进趋势 / 最佳实践 |
| --- | --- | --- | --- | --- |
| **1. 能力注入** | 如何让底层模型知道自己能召唤队友 | **MCP Server**（强类型 JSON Schema） | **CLI + Skill 手册**（终端按需调用） | 强约束工具选 MCP；复杂流水线与低上下文成本选 CLI + Skill |
| **2. 通信模型** | 隔离的 Agent 之间如何收发消息 | **RPC 执行树**（异步函数调用式） | **持久化 Mailbox 队列**（Actor 模型 + SQLite） | 行业正向 **Mailbox 范式收敛**（JSON / 内存 / SQLite） |
| **3. 状态与容错** | 进程崩溃或超时重试时如何保证一致 | **Transactional Outbox**（派发前可靠投递） | **Task / Dispatch ID 隔离**（派发后防旧写覆盖） | 并非二选一，**生产环境需两者结合**（Outbox 重试 + Dispatch 围栏） |
| **4. 上下文交接** | 跨模型来回切换如何不丢缓存和文件记忆 | **AppThread + ProviderThread** 增量同步 | 多终端 Worktree 并行调度 | 保留各 Harness 原生会话 + 游标增量补齐（注意 Prompt Cache TTL） |

### 1.4 关键启示与实操避坑

- **启示一：多 Agent 的难点不在 Prompt，而在经典分布式系统工程**：事务发件箱（Outbox）、Fencing Token（Dispatch ID）、Actor Mailbox、增量状态同步（Delta Sync）全都是历经几十年检验的后端系统模式，在 AI 编排器里原样重演。
- **启示二：善用原生 Harness，不要轻易重复造执行循环**：每个旗舰模型都在自家原生 Harness（如 Claude Code、Codex）的工具格式和循环上做过重度后训练，编排器应该「包在外面调度」，而不是强行把它们塞进一套统一简陋的代理壳里。
- **实操避坑（结合原作者评论区忠告）**：
  1. **非必要，不用重型多 Agent 编排器**：原作者明确提醒，日常偶发协作直接让当前主力 Agent 通过本地 CLI（如 `codex` / `agy`）去问另一个模型就够了；
  2. **警惕「人脑并发上限」**：评论区一线玩家指出，一旦同时开超过 3 个并发 Agent，最先崩的是人脑上下文切换——重度并行时必须配**统一状态看板**（作者推荐 T3/Paseo + 看板插件）；
  3. **留意 Prompt Cache TTL**：Delta Sync 虽能复用原生会话，但各厂商缓存有效期通常只有几分钟到一小时，跨模型切换间隔过长仍会触发缓存重建。

---

## 第二部分：文章中文全文翻译

# 从零构建多 Agent 编排器

最近，我一直在拆解 T3 Code 和 Orca 这类多 Agent 编排工具的底层架构。

作为用户，同时并排使用来自不同厂商的模型体验非常棒。但一旦你把 Claude Code 和 Codex 请到同一张桌子上协作，真正棘手的问题就几乎和提示词（prompting）无关了——它们全都是实打实的系统工程问题。

于是我从一个简单的问题倒推了回去：

**如果让我从零开始构建一个多 Agent 编排工具，从底层到顶层分别需要哪些模块，每一层真正的工程权衡（trade-offs）又是什么？**

跳过样板代码。下面是从第一性原理出发、围绕核心目标与工程权衡构建的完整架构拆解。

## 编排工具 vs. Agent Harness

在讨论架构之前，我们必须先厘清两个经常被混为一谈的概念：**Agent Harness（Agent 运行框架/套壳执行环境）与编排工具（Orchestration Tools）。**

像 Claude Code 和 Codex 这样的官方工具，属于**原生 Agent Harness**。它们围绕模型提供完整的执行环境（包括工具链、提示词格式化以及 Agentic 循环）。

要想把某个模型的能力压榨到极致，它的原生 Harness 通常是最好的选择，因为模型本身就是针对那套确切的循环逻辑与工具格式进行专门后训练（post-trained）的。

不过等等，像 OpenCode 和 DeepSeek Harness 这类框架同样可以接入多家模型提供商，让不同模型共享同一个工作区。但那依然发生在**单一 Harness 内部，所有模型共享同一套工具**。

而像 T3 Code 和 Orca 这样的工具，则位于更上一层。它们是**编排工具**。它们并不试图取代底层的 Claude Code 或 Codex，而是把这些彼此隔离、互不知晓的原生 Harness 包装起来，组合成一支协作团队。在单个 Harness 里跑多个模型相对直接；**编排工具存在的真正意义，是解决跨 Harness 的协作问题。**

![Figure 1](./images/figure-01.jpg)

一旦你把来自不同厂商的 Harness 放到同一张桌子上，四个环环相扣的工程问题就会按顺序浮现出来：

1. **能力注入（Capability injection）**：底层模型如何知道自己正运行在一个编排器内部，并且能够召唤其他 Agent？
2. **Agent 间通信（Inter-agent communication）**：两个 Agent 之间没有直连管道，消息和任务究竟如何流转？
3. **状态与容错（State & fault tolerance）**：当不可预测的崩溃发生时，如何保证全局状态完整不乱？
4. **上下文交接（Context handoff）**：每个 Harness 都拥有各自隔离的会话（session），如何在切换模型时不丢失对话历史与 Prompt Cache？

## 第一步：让模型知道自己正身处编排器之中

编排器的首要工作并不是调度，而是教会底层模型两件事：

- **你正运行在我的宿主环境里**；
- **你具备召唤其他 Agent 的能力**。

目前，业界主要有两种实现方式：**MCP** 和 **CLI + Skill**。

- **MCP（例如 T3 Code）**：编排器启动一个 MCP Server，将诸如 *delegate_task* 之类的操作注册为标准工具，并把它们的 JSON Schema 直接注入模型 API 的原生 `tools` 参数中。
- **CLI + Skill（例如 Orca）**：通过系统提示词引导模型阅读一份 Skill 手册；当需要协作时，模型查阅手册，并在终端里直接执行编排器的 CLI 命令。

![Figure 2](./images/figure-02.jpg)

这两种方案各自带有非常清晰的权衡：

- **可靠性与合规性：MCP 胜出。** 参数类型与必填字段依托模型原生的工具调用协议，并有受约束解码（constrained decoding）兜底，很少出错。而采用 CLI 时，模型需要手工拼接 shell 字符串——记错参数 flag、引号转义出错，或者干脆跳过 Skill 手册凭记忆乱猜命令，这些情况时有发生。
- **复杂工作流组合能力：CLI 胜出。** 在单次 Bash 调用中，模型就能把编排命令直接串进 Unix 管道里：它可以先跑 `git diff`，用 `jq` 解析输出，再用 `for` 循环一口气扇出（fan out）三个子任务。MCP 做不到这一点，它的每一次工具调用都是一次孤立的往返（round-trip）。
- **接入成本：CLI 零摩擦。** 只要一个 Agent 能执行终端命令（而这对 Coding Agent 来说是必备能力），它就能立刻接入编排器。相比之下，某些 Agent 对 MCP 的支持仍需要额外插件或手工接线。
- **上下文开销：CLI + Skill 精简得多。** MCP 会在一开始就把所有已注册工具的完整 JSON Schema 全量塞进上下文，哪怕当前轮次根本用不到编排功能，也得持续支付这笔 Token 税。而 CLI + Skill 则是按需加载。

| 维度 | MCP（例如 T3 Code） | CLI + Skill（例如 Orca） |
| --- | --- | --- |
| 调用可靠性 | 高 | 中 |
| 工作流组合能力 | 弱 | 强 |
| 接入成本 | 中 | 极低 |
| 上下文开销 | 较高 | 低 |

## 核心难题：Agent 之间如何互相通信？

一旦模型学会了如何调用编排器，真正棘手的架构问题才刚刚开始：

**当 Agent A 想让 Agent B 执行一项任务或回答一个问题时，这条消息究竟是怎么送达的？**

Agent 之间从不直接对话，编排器永远扮演中间人的角色。你如何设计这个中间层，会分化出两种截然不同的通信模型：**RPC 执行树（RPC Execution Trees**，绑定于协调者的请求/响应委派模式**）**与**持久化邮箱队列（Persistent Mailbox Queues**，具备长生命周期、可寻址 Agent 的 Actor 模型设计**）**。

**1. T3 Code 风格：RPC 执行树**

RPC 模型用起来非常像异步函数调用。

协调者（coordinator）Agent 调用一个委派工具，拉起一个子 Worker，拿到一个线程句柄（thread handle），然后继续干别的事，同时异步等待该 Worker 完成并返回最终输出。

它的优点是简单：编排器几乎不需要管理任何复杂的中间运行态。

但只要协作稍微超出最简单的场景，裂缝就会立刻暴露。假设一个后端 Worker 写代码写到一半，不确定接口规范里的某个 API 字段。由于纯 RPC 模型是围绕「请求/响应返回值」构建的，这个子 Agent 不得不停下来，把问题当作一个阶段性结果抛回给协调者。即便编排器支持事后恢复同一个线程句柄，每一次来回沟通仍然必须经过协调者中转，变成一轮全新的往返调用。

![Figure 3](./images/figure-03.jpg)

这会立刻引发两大瓶颈：

- 协调者沦为了「消息中继器」，疲于应付碎片化的恢复周期或重新委派，把主线程的上下文撑得越来越臃肿。
- Worker Agent 之间无法互相通信。如果 Worker A 需要向 Worker B 确认一个字段名，这个问题必须绕道协调者转交。整个团队的能力上限，被这单一瓶颈死死锁住。

**2. Orca 风格：持久化邮箱队列**

Mailbox 模型借鉴了 Actor 模型：每一个活跃的 Agent 都是一个真实、持久存在的实体，拥有属于自己的收件箱地址。

还拿刚才卡住的后端 Worker 举例。它不必拆掉重来，只需给对应的队友地址发一条消息，然后原地挂起（suspend）。编排工具会拦截这条消息并检查接收者的当前状态：如果接收者正在忙着跑工具，消息就会先在队列里排队，等对方当前轮次执行完毕再投递；一旦回复抵达，编排工具就在原地唤醒挂起的 Worker，从刚才中断的地方无缝继续。

这彻底摆脱了「用完即焚（ephemeral, call-and-dispose）」的短命执行模式。你获得了真正的双向异步通信能力，以及 Worker 之间无需打扰协调者的点对点直接协作。代价则是更高的工程复杂度：编排工具现在必须亲自扛起路由、排队、挂起与唤醒的完整生命周期管理。

![Figure 4](./images/figure-04.jpg)

有趣的是，即便抛开第三方编排器不谈，前沿的原生 Harness 在多轮协作上也正在向 Mailbox 模式收敛。它们之间主要的区别，在于「邮箱」究竟存放在哪里：

- **本地 JSON 文件**：Claude Code 的 Agent Teams 为每位队友分配一个本地 JSON 收件箱文件。
- **内存队列**：Codex Multi-Agent V2 在进程内存中维护消息队列。
- **外部数据库**：Orca 将邮箱持久化在 SQLite 中，以支持持久性与依赖触发器。

## 状态持久化与容错

在接口层和通信层之下，是状态管理与崩溃恢复。

剥去各种花哨的术语，它们的底线其实很朴素：所有这些工具，本质上都是把运行时状态**持久化在外部数据库，或是配合文件锁的 JSON 文件里**。真正的差异在于，每种设计模式保护的是故障生命周期里的哪一个阶段——也就是「执行前的可靠派发」与「执行后的陈旧写入隔离」。

在**派发之前**，T3 Code 聚焦于可靠投递。它是按「多客户端同步控制平面」的思路构建的，因此跨客户端的状态一致性排在第一位。编排器必须同时完成两件事：更新数据库状态，以及拉起本地或远程的 Agent 进程。如果应用刚好在数据库里把任务标为 `running`、但进程还没真正启动的那一刻崩溃了，重启后你就会收获一个永远卡死的「僵尸任务（zombie task）」。

T3 Code 用**事务发件箱模式（Transactional Outbox pattern）**解决了这个问题：状态更新与待执行的派发指令被放进同一个数据库事务里一并提交，再由后台循环持续扫描并执行这些指令。这样一来，哪怕发生断连或崩溃，所有已连接的客户端依然能保持严格同步。

![Figure 5](./images/figure-05.jpg)

在**派发之后**，Orca 聚焦于多终端并行 Worktree 调度中的「隔离陈旧 Worker（stale workers）」。设想这样一个场景：一个任务派给了 Worker A，Worker A 卡死了，协调者判定超时并将该任务重新派发给了 Worker B。几分钟后，Worker A 突然「诈尸」醒来，一把覆盖掉了 Worker B 刚写好的最新产出。

为了堵住这个漏洞，Orca 把**逻辑任务（logical Task）**与每一次具体的**派发尝试（Dispatch attempt）**拆分开来。每一次重新派发都会铸造一个新的 `Dispatch ID`。当陈旧的 Worker 拿着过期 ID 回报结果时，编排器直接把它的写入扔进垃圾桶。

这两种模式并不是非此即彼的替代品，生产级编排器往往两者都需要。因为 Outbox 的重试机制本身就可能引发重复派发，所以用 `Dispatch ID` 做围栏隔离（fencing），天然就是第二道防线。

## 切换模型时的上下文交接

最后一个值得细究的设计，是 T3 Code 的**上下文交接（Context Handoff）**。

如果你每天都在用编排工具，对下面这个工作流一定无比熟悉：

在同一个会话线程里，第 1～3 轮你用 Codex 写出功能实现 👉 第 4～5 轮切到 Claude Code 设计重构方案 👉 第 6 轮再切回 Codex 应用改动。

第 6 轮最朴素的做法，是新开一个干净的 Codex 会话，把第 1～5 轮从头回放一遍。但这种做法会带来双重打击：

1. Codex 在第 1～3 轮攒下的 Prompt Cache 会彻底失效，你得重新全额支付一遍 Token 费用。
2. 更糟糕的是，Codex 在第 1～3 轮通过工具调用读取过的所有文件内容全都没了，它不得不把整个代码库从头再读一遍。

![Figure 6](./images/figure-06.jpg)

T3 Code 通过把一段对话拆分为两层来破解这个难题：

- **AppThread（面向用户的总账）**：完整记录从第 1 轮到第 6 轮的全部对话。
- **ProviderThread（引擎映射表）**：记录每一个底层 Harness 的原生会话 ID（Codex、Claude Code 等），同时维护一个游标（cursor），标记该会话最后一次同步到了哪一轮。

当你在第 6 轮切回 Codex 时，编排工具先查映射表，发现 Codex 的原生会话已经同步到第 3 轮了，只缺第 4 和第 5 轮。于是它直接复用原本的 Codex 原生会话，**只**把缺失的那两轮作为增量（delta）追加进去。等你第 7 轮再切回 Claude Code 时，完全相同的机制再次生效。

> 注意：请留意 Prompt Cache 的过期时间（TTL，视不同模型提供商而定，通常从几分钟到一小时不等）。

## 拼合全貌

把这四层自下而上堆叠起来，你就得到了一个多 Agent 编排工具的完整骨架：

- **能力注入**：用 MCP 换取严格的工具调用合规性，或用 CLI + Skill 换取管道组合灵活性与更低的上下文开销。
- **通信机制**：用 RPC 执行树换取实现简单，或用持久化 Mailbox 队列换取真正的异步点对点协作。
- **状态与容错**：用 Transactional Outbox 扛住进程崩溃，再用 Task/Dispatch 分离把陈旧 Worker 挡在门外。
- **上下文交接**：用双层线程追踪配合增量同步（Delta Sync），保住每个 Harness 的缓存与工具记忆。

在下一篇文章里，我们会继续深挖编排工具的其他关键侧面：

- 如何在更底层真正驱动一个 Harness？
- 当多个 Agent 同时干活时，如何避免彼此冲突？
- 如何管理不同 Agent 的工作权限？

读完下一篇之后，你就将掌握从零亲手造出一个简易编排器的全部拼图。如果你不想错过 Part 2，欢迎持续关注。

---

## 第三部分：评论区总结内容

### 3.1 采样概况与总体判断

本次合并抓取了原帖下「最近（Recency，46 条）」与「相关（Relevance，41 条）」双视图去重后的**全部 46 条**有效公开评论（时间跨度 `2026-11-30 18:09 UTC` ～ `2026-12-01 15:09 UTC`，未触达 100 条上限，无无关引流广告）。

- **构成分布**：原作者官方回复 **13 条（28.3%）**、AI Bot 召唤指令 **12 条（26.1%）**、简短共鸣与催更 **11 条（23.9%）**、实质性技术讨论与选型追问 **10 条（21.7%）**。
- **核心判断**：这是一场高含金量的工程向互动。读者对文章把「Agent Harness vs. 编排工具」清晰分层高度买账，并迅速把讨论推向了**选型克制、多并发看板、Mailbox 顺序语义、子 Agent 崩溃恢复与权限委派**等更深一层的实战命题；原作者 `@ErwinWu000` 全程高频答疑，补齐了大量极具参考价值的落地建议。

```mermaid
flowchart LR
    Total["46 条全部有效评论"] --> Author["原作者回复 13 条 (28.3%)"]
    Total --> Bot["AI Bot 召唤 12 条 (26.1%)"]
    Total --> Brief["共鸣与催更 11 条 (23.9%)"]
    Total --> Tech["实质技术讨论 10 条 (21.7%)"]
```

### 3.2 原作者官方高价值补充

1. **「非必要，不用多 Agent」**：回应 [@7f738e8c06464f2](https://x.com/7f738e8c06464f2/status/2127595708845031461) 的选型提问时，原作者 [@ErwinWu000](https://x.com/ErwinWu000/status/2127596417904685292) 直言虽然 T3/Orca 等工具都不错，但**更建议非必要不用重型多 Agent，直接让当前 AI 通过本地 `codex`/`agy` 去找另一个模型聊聊即可**。
2. **多项目重度并行的推荐配置**：针对同时跑大量开发与研究任务、缺少统一进度管理的痛点，[@ErwinWu000](https://x.com/ErwinWu000/status/2127604023826280866) 明确推荐 **T3 / Paseo + 看板插件**，方便随时查阅每个 Agent 状态。
3. **对 Orca 的上手评价**：[@ErwinWu000](https://x.com/ErwinWu000/status/2127596797111800089) 坦言不少人觉得 Orca 界面偏复杂，但一旦用顺手就会爱上它。
4. **Mailbox 顺序保证说明**：回应 [@spar_raj](https://x.com/spar_raj/status/2127656773494669324) 关于是否需要 per-agent 顺序保证的追问，[@ErwinWu000](https://x.com/ErwinWu000/status/2127682325848953181) 明确表示「每个 Agent 都有自己独立的邮箱地址，消息队列就位于该 Agent 的邮箱管道内部」。
5. **续篇预告**：[@ErwinWu000](https://x.com/ErwinWu000/status/2127681654726721752) 确认将于次日发布 Part 2，深入底层驱动 Harness、防并发冲突与权限管理。

### 3.3 评论区核心技术议题与实战反馈

- **人脑并发上限 > 协议选型**：[@Tx0Zero](https://x.com/Tx0Zero/status/2127760611102839106) 分享了一线血泪经验——CLI + Skill 纯文本返回确实比套重型协议稳得多，但真正跑起来**最难扛的是人脑切换成本，同时开超过 3 个并发自己就先乱了**。
- **区分「任务委派」与「权限委派」**：[@MOI_Tech](https://x.com/MOI_Tech/status/2127738843399094534) 指出 Task delegation 和 Authority delegation 是两个完全不同的系统问题，把权限治理推为 Part 2 最受期待的焦点。
- **子 Agent 中途宕机的恢复语义**：[@shuizhuyu](https://x.com/shuizhuyu/status/2127738755352232037) 追问当子 Agent 执行中途死亡时，编排器应如何权衡断点重试与彻底重启。
- **可视化看板生态崛起**：[@supezen](https://x.com/supezen/status/2127642335727198613)（8 赞、近 5,000 浏览，全场互动最高）自荐极简多 Agent 看板工作台 `todos.dev`，精准切中并发监控痛点并获原作者点名关注（[原评](https://x.com/ErwinWu000/status/2127648829549977866)）；[@trend033](https://x.com/trend033/status/2127759716185145568) 则证实 Orca 已在真实工作流中解决了其痛点。

### 3.4 综合行动共识

- **从轻量起步**：普通单任务或偶发代码评审，优先用「主力 Agent + 本地 CLI 召唤另一模型」解决，避免过早引入重型编排复杂度。
- **并发 > 3 时立刻上看板**：多 Agent 实战的核心瓶颈很快会从模型能力转移到人类的状态追踪能力，引入带看板视图的编排工作台（如 T3 / Paseo + 看板插件）能显著降低认知负荷。
- **若自研编排器，提前锁定两大硬骨头**：在设计初期就将 **Per-Agent 持久化邮箱 + Dispatch ID 围栏** 纳入底座，并把「任务委派」与「文件/终端权限委派」解耦处理。
