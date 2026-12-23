# 从零学习 Agent 上下文工程：DeepSeek Harness 源码解析（概要总结 · 原文归档 · 评论洞察）

> **原稿语言**：中文（跳过翻译，完整收录原文）
> **作者**：纳米AI (@antiAIvo)
> **发布时间**：2026-12-21T10:47:30.000Z
> **原文链接**：https://x.com/antiAIvo/status/2135293674443645133
> **配套本地文件**：[原始抓稿](./agent-context-engineering-deepseek-harness.md) ｜ [独立评论区报告](./comments-summary.md)

---

## 第一部分：整篇文章概要总结

### 1.1 一句话定位

本文是「从零学习 Agent 上下文工程」系列的收官实战篇，作者逐模块对照 Anthropic 官方《Effective context engineering for AI agents》理论框架与开源项目 **DeepSeek Harness（DSH）** 的真实源码，揭示生产级 Agent 如何在控制上下文的同时死守 **KV Cache 命中率**与**日志可回放性**。

### 1.2 核心观点

- **理论皆可落地为朴素机制**：规则去重、头尾切片、比例水位、固定模板摘要、全量替换式清单与子代理隔离，没有任何玄学。
- **KV Cache 复用是隐形主线**：DSH 的指令追加、压力触发式裁剪、原样重放前缀做压缩，全都在围绕“不打碎前缀缓存”做权衡。
- **模型视图与原始日志彻底解耦**：裁剪工具结果绝不删除历史原文，而是通过追加 `surfaceOp` 替换标记修改发送给模型的表面视图，保障审计与回放。
- **真实框架必做产品取舍**：如 `tool-result-pruner` 只做语法级切片、`tool-todo` 定位为当轮清单而非跨会话自由长期笔记。

### 1.3 方法论

```mermaid
flowchart LR
  A["agent-instructions\n层级加载 + SHA-1 去重\nappend-only 追加"] --> B["tool-result-pruner\n仅压力时触发\n8192→4096+1024 切片"]
  B --> C{"Token 压力解除?"}
  C -->|是| D["跳过 LLM 摘要"]
  C -->|否| E["compaction-basic\n80% 触发 / 保留 16%\n8 段模板 + 前缀重放"]
  E --> F["tool-todo & subagent\n全量替换清单\nspawn / fork 隔离"]
```

| Anthropic 理论原则 | DSH 对应包 | 核心工程实现 |
| --- | --- | --- |
| 规则预加载与渐进式披露 | `packages/context/agent-instructions` | 启动加载根级 `AGENTS.md`/`CLAUDE.md`，监听 `read/write/edit` 按目录追加；SHA-1 去重；超 `maxBytes` 丢外层保近端 |
| 工具结果清理 | `packages/compaction/compaction-tool-result-pruner` | 无 LLM 开销，超 8192 字符保留头 4096 + 尾 1024；写 `surfaceOp: replace` 保留全量日志 |
| 上下文压缩 | `packages/compaction/compaction-basic` | 80% 水位触发，保留 16% 近期原文（不断开工具调用对）；8 段固定 `<compacted-summary>`；重放前缀白嫖 KV Cache |
| 外部结构化笔记 | `packages/todo/tool-todo` | 仅暴露 `todo_write`，全量替换，写入事件日志，通过必填项 `allowParallelInProgress` 控制并发 |
| 子代理隔离 | `packages/subagent/*` | `spawn` 全新窗口防污染，`fork` 继承父历史；统一封装跨进程适配器 |

### 1.4 关键启示与实操避坑

1. **勿在正常低水位轮次随手修改旧工具结果**：哪怕删掉一小段历史输出，也会击穿其后全部 KV Cache。
2. **勿试图解析 bash `cd` 发现子目录规则**：每次 shell 调用独立且语法不可靠，应基于 `read/write/edit` 结构化文件工具触发。
3. **摘要必须有硬结构与收缩校验**：使用固定多段模板并强制填写 `(none)`，若生成摘要未变小则拒绝重试。
4. **跨会话记忆与当轮清单分开设计**：`todo_write` 适合本轮执行进度追踪，长期沉淀仍需独立文件或记忆层。

---

## 第二部分：文章完整原文

# 从零学习 Agent 上下文工程：DeepSeek Harness 源码解析

前三篇我把 Anthropic 工程团队发布的 [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) 完整学完了：第一篇从 Transformer 底层解释为什么不能无脑塞满窗口，第二篇拆解了有效上下文的四大核心设计，第三篇讲了长程任务防上下文失控的四个方法。

纳米AI
@antiAIvo
·
12月21日
 文章
从零学习 Agent 上下文工程：多轮任务的上下文治理方案
前两篇我把 Anthropic 工程团队发布的 Effective context engineering for AI agents 前大半部分理清楚了：第一篇从 Transformer...
2
8
63

光看理论总归有点虚。这一篇不拆零散推文了，我直接对照 Anthropic 的方法清单，翻了一遍 DeepSeek Harness（DSH）的真实源码，看看一个开源的插件化 Agent Harness，到底是怎么把这些原则一行行落到代码里的。

Anthropic 上下文工程理论与 DeepSeek Harness 源码对照

看完最大的感触有两个：第一，Anthropic 说的核心思路在 DSH 里几乎都能找到一一对应的包；第二，**真实生产代码比文章多考虑了一件极关键的事：KV Cache 复用与日志可回放性**。

**一、总览：理论清单与 DSH 包结构一一对照**

先把整体映射关系摆出来，后面每一节都对着真实的包和设计细节展开：

Anthropic 上下文工程原则
	
DSH 对应包
	
落地核心思路


规则预加载与渐进式披露
	
packages/context/agent-instructions
	
首轮加载 AGENTS.md，后续随 read/write/edit 按目录动态发现


工具结果清理
	
packages/compaction/compaction-tool-result-pruner
	
无模型开销，保留头尾、截断中间，原日志全量留存


上下文压缩
	
packages/compaction/compaction-basic
	
80% 水位触发，保留 16% 近期原文，8 段固定结构摘要，复用前缀缓存


外部结构化笔记
	
packages/todo/tool-todo
	
全量替换式 todo_write，写入会话事件日志


子代理隔离
	
packages/subagent/*
	
支持全新隔离窗口 spawn 与继承历史 fork 两种模式

**二、指令预加载与渐进式披露：dsh-agent-instructions**

Anthropic 在文章里建议用混合策略：项目根目录的 AGENTS.md 或 CLAUDE.md 体量小、高频必看，开局预加载；深层子模块的规则和代码则按需拉取。

翻开 packages/context/agent-instructions，能看到这套逻辑被做得很细：

## 1. 按层级加载与内容去重

会话进入第一步（agent/pre-step）时，插件会按“从宽到窄”的顺序读取：

1. 用户全局的 [$DSH_HOME](https://x.com/search?q=%24DSH_HOME&src=cashtag_click)/AGENTS.md；
2. 从项目根目录（默认以 .git 标记）一路走到当前工作目录 cwd；
3. 每个目录默认检查 ['AGENTS.md', 'CLAUDE.md'] 和本地覆盖文件 ['AGENTS.local.md', 'CLAUDE.local.md']。

很有意思的一个工程细节是**基于内容的去重**：它会算每个文件去掉首尾空白后的 SHA-1 摘要（trimmedDigest）。如果一个仓库为了兼容不同工具，同时放了内容一模一样的 AGENTS.md 和 CLAUDE.md，DSH 只会注入一次，不会白白吃掉双倍上下文预算。

## 2. 按需发现子目录规则：靠文件系统工具触发

深层子目录的 AGENTS.md 不会在开局全部扫一遍，而是监听 read、write、edit 这些结构化文件工具的成功返回结果：

- 发现新进入的子目录里有规则文件，就追加一条 <system-reminder> 消息；
- 文件被改了，按 SHA-1 对比后追加更新通知；
- 文件被删了，追加移除通知。

而且它刻意**不去解析 bash 里的 cd 命令**，因为每次 shell 调用都是独立环境，解析任意 shell 语法并不可靠。

## 3. 预算裁剪与 KV Cache 保护

配置里强制要求显式设置 maxBytes。超预算时，DSH **优先丢弃最外层的宽泛文件，保住离当前任务最近的具体文件**，并且绝不额外调模型去压缩规则文本。

同时，每次新增或更新指令都采用**追加式（append-only）**写入 user/message，不改写历史前缀，尽可能保住服务端的 KV Cache。

**三、工具结果清理：dsh-compaction-tool-result-pruner**

前一篇我们聊到 Tool Result Clearing 本质上像窗口里的 LRU 缓存淘汰，优先清掉久远臃肿的原始工具返回值。

看 packages/compaction/compaction-tool-result-pruner，DSH 做了一个非常干净、且**完全不调模型**的伴生插件：

## 1. 保留头尾、截断中间

默认配置非常直观：

- thresholdChars：8192（工具返回的文本超过 8192 个 Unicode 码点就触发裁剪）；
- headChars：4096（保留开头 4096）；
- tailChars：1024（保留结尾 1024）；
- 中间直接替换成固定占位标记：\n\n[... tool result middle pruned ...]\n\n。

它特意不走大模型去做语义摘要，纯靠确定性的头尾切片：因为大多数日志和报错里，关键信息要么在开头（标题、表头、参数），要么在结尾（最终报错堆栈、退出状态）。

## 2. 全量日志永不丢失，只改模型视图

这是 DSH 架构里最值得学习的一点。裁剪并不是把数据库里的原始记录删掉，而是在追加式会话日志里**新写一条带替换标记的 tool/result 事件**：

```
surfaceOp: { op: 'replace', start: originalSeq, end: originalSeq }
sourceEventSeqs: [originalSeq]
```

原始那份完整的工具返回依然安安静静留在会话日志里，供审计、回放和排障使用；只有接下来发给模型的**表面视图（surface）**看到的才是裁剪后的短版本。

## 3. 不是每轮都剪，只在有压力时才动

DSH 并没有在正常低水位轮次里随手剪工具结果，因为**改写历史里某一条旧消息，会让它后面的 KV Cache 全部失效**。所以它只在 compaction-basic 检测到 token 压力超标、或者服务端明确报超窗时才跑一遍裁剪；如果裁剪完重新算一遍 token 压力已经降到安全线以下，就直接跳过后面的大模型摘要步骤，省掉一次压缩调用。

**四、上下文压缩：dsh-compaction-basic**

再看 packages/compaction/compaction-basic，它实现了完整的上下文压缩引擎，把上一篇聊的“先保召回，再抠精简”落成了非常明确的工程规则。

## 1. 触发水位与近期热数据保留

默认策略用比例配置，自动跟着不同模型的窗口大小缩放：

- thresholdRatio: 0.8：当上下文达到模型窗口上限的 80% 时触发压缩；
- retainRatio: 0.16：保留最近 16% 的对话原文不动（而且绝不从工具调用和工具返回中间硬切断，避免产生孤立的 tool call）。

它还支持通过 modelPolicies 给特定模型单独覆盖策略。

## 2. 固定的 8 段 Markdown 摘要模板

为了保住关键信息的召回率，DSH 没有泛泛地让模型“把上面对话总结一下”，而是给了非常严格的 8 段固定结构（包裹在 <compacted-summary> 标签里），要求**一段都不能删，没有内容就写 (none)**：

1. Primary Request and Intent（用户原始和演进后的目标）
2. Key Technical Concepts（涉及的技术、框架与约定）
3. Files and Code（准确的文件路径、为什么重要、核心改动）
4. Errors and Fixes（报错与修复过程，以及用户反馈）
5. Pending Jobs（明确要求但还没完成的事）
6. Current Work（压缩这一刻正在进行的具体工作）
7. Next Step（紧接上一步的单一动作）
8. Critical Context（关键决策及理由、约束、偏好、未决问题）

而且明确规定：如果历史里已经有旧的 <compacted-summary>，不要原样照搬，而是把仍然有效的事实和新进展合并成一份新摘要。摘要产出后还会做收缩校验，如果新摘要反而没变小，直接拒绝并重试（最多 compactionRetries 次）。

## 3. 一个极聪明的细节：复播前缀白嫖 KV Cache

在发起那次单独的摘要请求时，DSH 并不是把旧对话塞进一个全新的普通 Prompt 里重新算一遍，而是**原封不动地把原来的 system prompt、tool schema 和待压缩区域的历史消息按字节重放**，只在末尾追加一句压缩指令。

这样一来，服务端之前已经算好的前缀 KV Cache 几乎能全部命中复用，真正需要新算的只有末尾那段压缩指令和生成的摘要本身。

**五、外部结构化笔记：dsh-tool-todo**

对应 Anthropic 说的外部结构化笔记，DSH 里最直接的组件是 packages/todo/tool-todo。

它的设计非常克制：

- 只暴露一个 todo_write 工具，每个条目只有 content 和 status（pending、in_progress、completed）两个字段，没有复杂 ID 和嵌套结构；
- 每次调用必须**全量替换整个列表**，不做局部增删改，也没有专门的读取工具；
- 每次写入都会往当前会话日志追加一条 todo/write 事件，回放时按最后一次写入生效。

配置上还特意把 allowParallelInProgress 做成了必填项，让部署方明确选择：到底允许多个任务同时处于进行中（适合并发子代理），还是强制一次只能盯住一件事。

不过对照 Anthropic 原文也能看出一个**很真实的差异**：Anthropic 举的 NOTES.md 更偏向跨多轮甚至跨会话重置的自由笔记；而 DSH 的 tool-todo 在 UI 投影层是**当轮计划**（下一轮 turn/start 会清空状态展示），更偏轻量执行清单，而不是长期记忆文件。这也是不同产品按自己定位做出的工程取舍。

**六、子代理隔离：packages/subagent/***

最后看 packages/subagent/，这里把 Anthropic 讲的子代理隔离做成了完整的插件家族：

- **subagent-spawn-in-process**：开一个**全新的独立上下文窗口**跑子代理。这正是 Anthropic 推荐的探索隔离模式：子代理随便去搜、去读十几个文件、在自己窗口里烧掉几万 token，主窗口完全不受污染；
- **subagent-fork-in-process**：从父代理已完成的历史分叉出一个子代理。适合确实需要继承主线背景知识的拆分任务；
- **tool-subagent-report**：专门的子代理向父代理汇报的通道，负责把精炼结论传回主线；
- 除此之外，还统一封装了跨进程的 subagent-acp、subagent-codex、subagent-claude-code 和 subagent-dsh-sdk。

也就是说，DSH 把“要不要隔离上下文、要隔得多彻底”做成了可插拔的能力，需要彻底干净就用 spawn，需要共享背景就用 fork。

**七、小结**

这一圈对照下来，把 Anthropic 的理论和 DSH 真实源码放在一起看，收获非常具体：

1. **理论原则都能落到极其朴素的工程机制**：内容 SHA-1 去重、头尾字符切片、80%/16% 水位比例、8 段固定摘要模板、全量替换式 todo_write、spawn 与 fork 分离，没有一项是玄学；
2. **真实生产系统绕不开 KV Cache 和日志可回放**：DSH 在 agent-instructions、compaction-tool-result-pruner 和 compaction-basic 里反复权衡的，都是同一个问题：怎么在省上下文的同时，尽量不打碎前缀缓存，而且永远不丢失原始会话日志；
3. **理论是通用地图，真实框架一定会做取舍**：比如 tool-result-pruner 只是语法级头尾截断，不保证语义识别中间哪一行最关键；tool-todo 是轻量当轮清单，不是自由长期笔记。

到这里，从“为什么要做上下文工程”（Transformer 底层约束），到“静态与动态四大组件”，到“长程任务四大方法”，再到“对照真实 DSH 源码逐条验证”，整个上下文工程专题就彻底闭环了。

**八、参考资料**

## 1. 工程文章与研究报告

[1] Anthropic Engineering. [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents).（本系列四篇文章的核心理论主线）

[2] Chroma Research. [Context Rot: How Increasing Input Tokens Impacts LLM Performance](https://research.trychroma.com/context-rot).（对应 EP.01 提到的长上下文性能退化与“上下文腐烂”现象）

## 2. 基础论文（底层机制）

[3] Ashish Vaswani et al. [Attention Is All You Need](https://arxiv.org/abs/1706.03762), NeurIPS 2017.（对应 EP.01 的 Transformer 自注意力 n² 计算与 Softmax 归一化）

[4] Jianlin Su et al. [RoFormer: Enhanced Transformer with Rotary Position Embedding](https://arxiv.org/abs/2104.09864), 2021.（对应 EP.01 的 RoPE 旋转位置编码）

[5] Shouyuan Chen et al. [Extending Context Window of Large Language Models via Positional Interpolation](https://arxiv.org/abs/2306.15595), 2023.（对应 EP.01 的位置编码插值与长窗口分辨率下降）

## 3. DeepSeek Harness 源码对照

[6] DeepSeek AI. [deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) 开源仓库，本文核心对照的模块路径如下：

- 规则预加载与渐进式披露：packages/context/agent-instructions
- 工具结果清理：packages/compaction/compaction-tool-result-pruner
- 上下文压缩：packages/compaction/compaction-basic
- 外部结构化笔记：packages/todo/tool-todo
- 子代理隔离：packages/subagent/（含 subagent-spawn-in-process、subagent-fork-in-process、tool-subagent-report）

---

## 第三部分：评论区总结内容

> 原帖链接：https://x.com/antiAIvo/status/2135293674443645133
> 作者：纳米AI（`@antiAIvo`）
> 采样说明：本次经 Browse MCP 抓取「相关（Relevance）」与「最近（Recency）」视图，去重后共采集到 **0 条** 公开评论（该页面评论区在本次采样中未返回推文节点）。

### 总体概览

```mermaid
flowchart LR
  A["采样评论 0 条"] --> B["实质讨论 0"]
  A --> C["简短互动 0"]
  A --> D["原作者补充 0"]
  A --> E["Bot / 广告 0"]
```

- **一句话结论**：本次采样未获取到公开回复数据，暂无法提炼评论区讨论观点。

### 原作者官方补充

无采集到的评论区补充内容。

### 核心讨论主题归类

本次采样未采集到公开回复。

### 实操建议

建议结合正文引用的 DeepSeek Harness 源码路径（`packages/context/agent-instructions`、`packages/compaction/*`、`packages/todo/tool-todo`、`packages/subagent/*`）直接对照阅读。
