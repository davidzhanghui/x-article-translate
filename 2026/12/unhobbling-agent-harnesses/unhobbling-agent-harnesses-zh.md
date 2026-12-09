# 为 Agent Harness 松绑：避免束缚前沿模型的常见反模式（概要总结 · 全文翻译 · 评论洞察）

> **英文原标题**：Unhobbling agent harnesses
> **作者**：ClaudeDevs（`@ClaudeDevs`）
> **发布时间**：2026-12-08T19:04:11Z
> **原文链接**：https://x.com/claudedevs/status/2130377920824877172
> **官方博客**：https://claude.dev/blog/unhobbling-agent-harnesses/
> **配套本地文件**：[英文原稿](./unhobbling-agent-harnesses.md) ｜ [独立评论区报告](./comments-summary.md)

![Cover](./images/cover.png)

---

## 第一部分：整篇文章概要总结

### 1.1 一句话定位

这篇 Anthropic 官方工程博客系统梳理了随着 Claude 演进至 5 代（Opus 5 / 5.5、Fable 5.2）后，那些曾经用于修补早期模型短板的 **Agent Harness（智能体运行框架）设计如何演变为拖累性能、推高成本的“反模式”**，并正式开源了内置于 `claude-api` skill 的自动化审计命令（`prompt-audit` 与 `harness-audit`），帮助开发者为前沿模型“松绑”。

### 1.2 核心观点

1. **Harness 存在随模型演进左移的“金发姑娘区间（Goldilocks Zone）”**：Harness 工程必须在“增加结构化约束”与“别挡 Claude 的路（getting out of Claude's way）”之间动态平衡。模型越强，最优性能对应的结构约束越少——昨天恰到好处的护栏，今天可能正是束缚手脚的枷锁。
2. **三大类、九种典型 Harness 反模式**：
   - **修补已不存在的模型短板**：重复校验仪式（Verification rituals，+23% 成本）、冗余的中间评审步骤（Redundant review steps，+89% 成本）、显式推理脚手架（Reasoning scaffolds，如 `<brainstorm>` 或 `think` 工具，在 Opus 5.5 上甚至可能触发拒答）。
   - **越俎代庖替模型规定解法**：僵化的固定流程指令（Fixed process guidance）、能力受限的窄工具（Narrow tools）、配置失当的强制子智能体委派（Mis-calibrated sub-agents，+55% 成本）。
   - **隐藏或扭曲资源信号**：过小的 Token 预算（导致 6k 预算下后半程工单解决率从 100% 暴跌至 41%）、缺失时间感知（No sense of time）、滥用情绪化强化词（Boosters 如 `IMPORTANT`/`MUST`/`CRITICAL`，+11% 成本）。
3. **从“教怎么做”转向“给目标、给通用工具、给真实信号”**：Claude Code 针对 5 代模型砍掉了超 80% 的系统提示词且评测无损；在费马大定理（FLT）形式化证明中，用通用的 Git + SQL 数据库取代专用编排平台后，1,000 个智能体自主建表协作，完成更快且输出 Token 降至原来的三分之一。
4. **用自动化审计 + 基准对比持续校准**：通过 `/doctor prompt-audit`、`/claude-api prompt-audit` 与 `/claude-api harness-audit` 可一键扫描反模式；在官方客服工单测试集上，审计重构平均降低约 **23%** 单票成本，同时准确率微升 **0.8 个百分点**（99.1% → 99.9%）。

### 1.3 方法论：反模式诊断与松绑对照

```mermaid
flowchart TD
    A["现有 Agent Harness / CLAUDE.md"] --> B{"识别三类常见反模式"}
    B --> C["一、修补已消失的短板<br/>复查仪式 / 中间评审 / 推理脚手架"]
    B --> D["二、替模型规定解法<br/>僵化步骤 / 窄工具 / 强制子智能体"]
    B --> E["三、隐藏或扭曲资源信号<br/>过小 Token 预算 / 无时钟 / 强化词"]
    C --> F["松绑重构策略<br/>终态验收 + 原生思考 + effort 参数"]
    D --> G["松绑重构策略<br/>声明目标 + Shell/SQL 通用工具 + 按需委派"]
    E --> H["松绑重构策略<br/>暴露真实时钟与合理预算 + 兜底硬限制"]
    F & G & H --> I["运行 /doctor prompt-audit<br/>或 /claude-api harness-audit"]
    I --> J["在自有 Evals 上对比<br/>改动前后的得分与成本"]
```

| 反模式类型 | 典型做法 | 客服基准实测影响 | 推荐替代方案 |
| :--- | :--- | :--- | :--- |
| **校验仪式** | 提示词要求“退款/升级后必须再查一次订单” | 成本 **+23%**（1.59¢ → 1.95¢），准确率无提升 | 依赖模型原生自检，仅做终态验收 |
| **冗余中间评审** | 用评审模型检查每一次工具调用 | 成本 **+89%**（1.81¢ → 3.42¢），准确率无提升 | 移至任务完成后的单次验收（如 `/goal`） |
| **推理脚手架** | `<brainstorm>` 标签或专用 `think` 工具 | 冗余开销；Opus 5.5 下甚至可能**触发拒答** | 使用原生交错思考（Interleaved thinking） |
| **强制子智能体** | 强制把查资料委派给固定专家子智能体 | 成本 **+55%**（1.63¢ → 2.52¢），主从重复查询 | 改为“可选提供”，优先单 Agent + Skills |
| **过小 Token 预算** | 12 张工单仅给 6k Token 倒计时 | 后半程工单解决率 **-59%p**（100% → 41%） | 匹配任务与思考开销的合理预算（如 40k） |
| **情绪强化词** | 提示词加 `IMPORTANT`/`MUST` 或“格外小心” | 成本 **+11%**（1.59¢ → 1.77¢），触发多余查账 | 改用官方 `effort` 参数精准控力 |

### 1.4 关键启示与实操避坑

- **每次升级前沿模型，都应做一次“提示词大扫除”**：不要只往 `CLAUDE.md` 和系统提示词里做加法。为旧模型写的防御性补丁，往往会成为新模型的性能瓶颈与 Token 黑洞。
- **保留“为什么”而非“必须怎么做”**：如果某条规则仍然必要，写清它的适用前提与背后原因（例如匹配代码库注释风格），而不是一刀切硬规则（例如禁止写注释）。
- **无人值守任务必须内置“环境问题上报工具”**：让模型能在遇到缺文件、凭证失效或静默工具报错时主动记录故障，这些日志往往能暴露出你意想不到的 Harness 盲区。
- **一切以自身 Evals 为准**：官方明确提醒文中的 23% 降本数据来自人工植入反模式的“玩具基准”，仅作示意；在安全合规、特定领域验收等强约束场景，务必前后跑分验证，切忌一刀切删光必要护栏。

---

## 第二部分：文章中文全文翻译

# 为 Agent Harness 松绑

> **X 原帖导语**：我们的新博客文章探讨了可能限制 Claude 性能的常见 Agent Harness 反模式。我们还分享了一个 Skill，帮助你定位并修复这些问题。

需要避免的常见反模式。

Agent Harness（智能体运行框架）需要在**增加结构化约束（adding structure）**与**别挡 Claude 的路（getting out of Claude’s way）**之间取得平衡。

Harness 工程通常涉及*增加结构化约束*——例如编写指令性规范（prescriptive instructions），用以修补模型局限或修复已观测到的智能体故障。然而，随着 Claude 能力不断增强，同样重要的是通过移除不再有帮助的结构，来*给 Claude 让路*（图 1）。

本文梳理了多种会束缚前沿模型的 Harness 反模式。同时，我们还在 [claude-api skill](https://github.com/anthropics/skills/tree/main/skills/claude-api) 中分享了两个命令——[`harness-audit` 与 `prompt-audit`](https://claude.dev/blog/unhobbling-agent-harnesses/#applying-this-guidance)——帮助你发现并修复这些问题。

![A conceptual plot of performance against harness structure. A newer model’s curve peaks higher and at less structure than an earlier model’s, so the harness that was just right for the earlier model now over-constrains the newer one.](./images/figure-01.png)
*图 1（FIG 1）——Harness 结构约束的“金发姑娘（恰到好处）”区间会随模型迭代而变化。概念曲线显示：与早期模型相比，新一代模型的性能峰值更高，且达到峰值所需的结构约束更少；因此，对早期模型而言恰到好处的 Harness，如今反而会过度束缚新模型。*

## 一、修补 Claude 已不再存在的短板

Claude 在自查工作质量与处理长程任务（longer-horizon tasks）方面已大幅进步，这使得昔日的最佳实践变成了如今的反模式。以下这些“补丁”如今往往只会推高成本，却带不来任何性能提升。

### 校验仪式（Verification rituals）

早期的 Claude 模型[常常在未做检查的情况下就宣称任务已完成](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)。为了解决这个问题，各种 Harness 纷纷加入了指令性结构，例如反复叮嘱模型“再检查一遍你的工作（double-check your work）”。

从 Opus 5 发布开始，更先进的模型已经会在无人要求的情况下自主核查工作结果。如今，我们在官方文档中明确建议[移除这类校验仪式指令](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5#task-scope-and-over-verification)。

为了演示其负面影响，我们在一个轻量级客服工单基准测试（toy support-desk benchmark）中引入了校验仪式。当我们向提示词中注入一条要求 Claude Opus 5.5 在每次退款或工单升级后再次查询订单的仪式性规则时，由于触发了不必要的重复查询，平均成本上升了约 **23%**，而任务表现没有任何提升（图 2）。

![An agent loop in which a double-check line in the prompt adds a repeat order lookup. A bar chart shows cost per ticket rising 23%, from 1.59¢ without the ritual to 1.95¢ with it.](./images/figure-02.png)
*图 2（FIG 2）——在客服工单基准测试中，一条要求智能体在退款或升级后重新查询订单的校验仪式，使全部 44 张工单的平均单票成本上升了约 23%（从无仪式时的 1.59 美分升至 1.95 美分）。*

### 冗余的评审步骤（Redundant review steps）

早期的 Claude 模型在长程任务上可靠性较低。过去可通过 Harness 增加结构来缓解这一问题，例如要求 Claude 对*中间*动作或阶段性产出进行评审，以引导下一步决策。例如，在基于 Claude Opus 4.5 构建游戏制作器时，[我们曾引入一个评估智能体（evaluator agent）](https://www.anthropic.com/engineering/harness-design-long-running-apps)，在每一个构建阶段结束后测试应用。

到了 Claude Opus 4.6，我们将该评估器从各个中间构建阶段撤出，改为仅在最终应用完成时执行一次完工验收。如今，你可以直接使用 Harness 内置能力——例如 Claude Code 中的 [`/goal`](https://code.claude.com/docs/en/goal) 以及 Claude Managed Agents（beta）中的[动态工作流（dynamic workflows）](https://platform.claude.com/docs/en/managed-agents/workflow-runs)——来执行这类最终完工检查。

在我们的客服工单基准测试中，引入一个对每次工具调用都进行核查的评审模型（reviewer），导致单票成本飙升约 **89%**，但准确率毫无改善（图 3）。

![An agent loop in which a reviewer model checks every tool call before it reaches the tools. A bar chart shows cost per ticket rising 89%, from 1.81¢ without the reviewer to 3.42¢ with it.](./images/figure-03.png)
*图 3（FIG 3）——在我们的客服工单基准测试中，让评审模型在工具执行前核查每一次工具调用，使平均单票成本较基线 Harness 上升了约 89%（从 1.81 美分升至 3.42 美分）。*

### 推理脚手架（Reasoning scaffolds）

在内置思考能力（built-in thinking）出现之前，Claude 只能在可见输出中进行推理。因此，Harness 会添加结构要求 Claude “边想边说”，或在特定的 `<brainstorm>` 标签内进行头脑风暴。后来，Harness 还会借助专门的[“think” 工具](https://www.anthropic.com/engineering/claude-think-tool)，以便在工具调用之间展开思考。

从 Claude 4 系列模型起，[交错思考（interleaved thinking）](https://platform.claude.com/docs/en/build-with-claude/extended-thinking)让 Claude 能够原生在工具调用之间进行推理，专用的 think 工具在绝大多数场景下已不再必要。而在 [Opus 5.5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5) 中，要求 Claude 显式写出其推理过程的指令，甚至可能导致请求被拒绝。

## 二、替 Claude 规定解决问题的方式

结构化约束可以规定 Claude 如何解决某个问题，但如今 Claude 往往能够自己找到更优的解法（图 4）。

![An agent loop with a “Fixed steps” box on the tool call. Beside it, a long five-step route and Claude’s shorter two-step path both lead from Start to Done.](./images/figure-04.png)
*图 4（FIG 4）——Harness 通过指定特定解题路径反而可能束缚 Claude（相比框架强制的五步长路径，Claude 自己往往能走更短的两步路径直达完成）。*

### 僵化的流程指导（Fixed process guidance）

早期的 Claude 模型通常需要明确指导才知道该如何推进任务。Harness 会将这种结构固化在代码里——例如按固定顺序执行步骤的[工作流（workflow）](https://www.anthropic.com/research/building-effective-agents)——或写死为硬性规则。在我们的游戏制作器项目中，Claude Opus 4.5 需要[将长程构建拆分为多个冲刺（sprints）](https://www.anthropic.com/engineering/harness-design-long-running-apps)才能保持连贯；而早期的 Claude Code 也依赖大量规则来防止误删文件等错误。

针对 Claude Opus 5 和 Claude Fable 5 等新一代模型，Claude Code 移除了[超过 80% 的系统提示词](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/)（包括大量固定规则），在编程评测上却未出现任何可测量的性能损失。这一改动把判断权从提示词交还给了 Claude。

举个例子：旧版 Claude Code 的系统提示词曾指示 Claude 默认不要写注释。这种预先定死的规则在面对本身带有详尽文档字符串（docstring）的代码库时反而会出错。取而代之的新提示词告诉 Claude 去匹配周边代码的“注释密度、命名方式与惯用写法”，由 Claude 根据当前代码库的上下文自主判断。

我们在[费马大定理（Fermat’s Last Theorem，FLT）形式化证明](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/)中的实践也体现了类似的演进。在[第一次形式化尝试](https://www.anthropic.com/research/formalizing-fermats-last-theorem)中，智能体在早期多次尝试里迷失了项目脉络。为此我们增加了结构约束，切换至 Prove2Me——一个专门规定智能体如何拆解与追踪任务的编排平台。随后，一个大致相当于 Claude Fable 5.1 水平的内部研究模型完成了证明。而在[后续的一次运行](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/)中，我们用通用工具（如 Git 和 SQL 数据库）取代了 Prove2Me。早期版本的 Fable 5.2 自主决定了如何协调团队协作（图 5）。在复用部分前期证明的基础上，该团队不仅完成得更快，而且只消耗了原先三分之一的输出 Token。

![Animation of a 30-hour run. A database starts empty. The lead agent sets up tables called announce, assign, notes, subtasks and landed, and other tables follow. A team of 1,000 agents writes to the tables, shown as red lines running down from the team to each table, and reads from them, shown as green lines running down from each table to the same team. By hour 30 the count is 36,612 writes and 311,734 reads. Notes is the busiest table, with 20,625 writes and 177,177 reads.](./images/figure-05.png)
*图 5（FIG 5）——在费马大定理（FLT）形式化项目中，我们只给了 Claude 一个空数据库，并没有规定它该如何使用。主智能体自行创建了 `announce`、`assign`、`notes`、`subtasks`、`landed` 等数据表，供 1,000 个智能体组成的团队进行写入（红线）与读取（绿线）。截至第 30 小时，累计发生 36,612 次写入与 311,734 次读取，其中 `notes` 表最为繁忙（20,625 次写入、177,177 次读取）。*

### 狭隘的专用工具（Narrow tools）

工具通过决定 Claude 能执行哪些动作，来塑造它解决问题的方式。对于能力较弱的模型，专用窄工具可以让特定动作更容易被发现和调用——例如，一个专门的消息发送工具为智能体提供了清晰的通信手段。

但随着 Claude 能力提升，窄工具反而可能成为天花板，因为工具作者已经预先限定了它能做什么。更强的模型能更好地驾驭通用工具——这类工具通常兼具 Claude 极易理解的简洁接口与极其广泛的用途。

在我们的 [FLT 形式化](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/)工作中，我们给智能体提供了一个共享的 SQL 数据库，而不是专用的消息工具。结果 Claude 自主设计出了用于公告、任务分配、笔记、子任务和已合并成果的数据表（图 5）。

### 配置失当的子智能体（Mis-calibrated sub-agents）

Harness 还常通过拆分任务来影响 Claude 的解题方式。针对早期模型，Harness 有时会人为增加结构：按预定义的子智能体角色切分上下文，并强制执行子智能体委派决策。

如今，Claude 在上下文管理上已大幅进步，并且[无需叮嘱就会自主委派给子智能体](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#subagent-orchestration)。在多个企业级部署案例中，我们[发现](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop)，单个善用 Skills 管理上下文的智能体，表现往往优于一支由预定义专家子智能体组成的团队。

在我们的客服工单基准测试中，强制要求 Claude 将事实核查（fact-finding）委派给专家子智能体（而不是仅提供该选项），使单票成本增加了约 **55%**。原因在于专家子智能体自己跑了一遍查询，而 Claude 主体往往还是会再查一次同一个订单（图 6）。

![An agent loop in which a must-delegate line in the prompt sends work to a specialist agent that runs its own lookups, while Claude’s own lookups continue. A bar chart shows cost per ticket rising 55%, from 1.63¢ without the mandate to 2.52¢ with it.](./images/figure-06.png)
*图 6（FIG 6）——在我们的客服工单基准测试中，相比“仅提供专家子智能体但不强制使用”的同款 Harness，强制将事实核查委派给专家使平均单票成本上升了约 55%（从 1.63 美分升至 2.52 美分）。*

## 三、隐藏或扭曲资源信号

为了决定如何妥善解决问题，Claude 通常需要清楚自己有多少时间、能花多少预算，以及应当投入多大力度。而 Harness 常常会隐藏或扭曲这些关键信号（图 7）。

![Three paths from Claude to Done. A hidden limit cuts the work off, a visible limit that is too small makes Claude wrap up early, and a visible limit sized to the work lets it finish.](./images/figure-07.png)
*图 7（FIG 7）——Claude 无法围绕自己看不见的上限做规划，而过小的上限又会迫使它提前收工（隐藏限制导致任务半途被切断；可见但过小的限制让模型过早草草收尾；与任务规模匹配的可见限制才能让它顺利完工）。*

### 过小的 Token 预算（Undersized token budgets）

Harness 常通过设定固定 Token 预算来限制 Claude 的输出规模。然而不同模型的 Token 消耗特性差异很大，为上一代模型量身定做的预算，放到新模型上可能捉襟见肘。

举例来说，深度思考（thinking）会显著增加[单次请求的输出 Token 量](https://platform.claude.com/docs/en/models/opus-5-5/migration-guide)：在 Claude Opus 4.8 及更早的 Opus 模型中，thinking 默认是关闭的；而在 Opus 5.5 中，它默认始终开启。

当预算相对于任务规模过小时，Claude 可能会在活没干完之前就提前停手。在我们的客服工单基准测试中，我们为包含 12 张工单的一个班次设定了 6,000 Token 的预算，并向模型展示倒计时。

实际上并没有任何硬性机制强制截断运行，但随着倒计时见底，Claude 主动停了下来，写下了一份根本没人会接手的交接笔记（hand-off notes）。结果在每个班次的最后 5 张工单中，它仅解决了 **41%**；而在采用相同倒计时机制、但预算设为 40,000 Token 的对照组中，解决率高达 **100%**（图 8）。

![An agent loop in which a 6,000-token countdown arrives with tool results and Claude writes a hand-off note that nothing picks up. A bar chart shows late-shift tickets resolved falling 59 points, from 100% with a 40,000-token budget to 41% with a 6,000-token budget.](./images/figure-08.png)
*图 8（FIG 8）——在我们的轻量级客服工单基准测试中，为 12 张工单的班次设置 6,000 Token 预算时，后半程 90 张工单中仅有 37 张得到解决（41%）；而预算设为 40,000 Token 的同款倒计时下，90 张工单全部解决（100%）。注：“后半程（late shift）”指 18 个班次中每班最后的 5 张工单。*

### 缺乏时间感知（No sense of time）

Harness 往往通过超时机制（timeout）限制 Claude 的最长运行时间。但如果没有一个对照上限显示“已耗时”的时钟，Claude 就会误判自己已经工作了多久——要么启动一项超时前根本做不完的大工程，要么在明明还有充裕时间复核结果时就草草收手。

当 Harness 向模型展示已消耗时间时，Opus 5.5 会[对时间信号表现出极高的响应度](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5#time-signals-for-multi-agent-harnesses)。这在管理子智能体时尤为有用，因为 Claude 需要决策如何分配既有时间。有了时间预算，Claude 就能自主把控节奏，并让更多子智能体并行工作以更快完成任务。

### 语气强化词（Boosters）

早期模型对指令的服从度较低，因此 Harness 习惯塞入诸如 `IMPORTANT`（重要）、`MUST`（必须）或 `CRITICAL`（极其关键）等语气强化词（boosters），以催促 Claude 更加卖力。

如今，Claude 对系统提示词已经[高度敏感](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#tool-usage)，而且你完全可以通过 [`effort` 参数](https://platform.claude.com/docs/en/build-with-claude/effort)直接控制它的投入程度。语气强化词现在沦为了第二套未经校准的“努力度信号”。在我们的客服工单基准测试中，仅仅加上一句“处理每张工单都要格外小心（be extra careful on every ticket）”，就会诱使模型在每笔退款工单中额外多查一次客户的历史退款记录，导致平均成本上升约 **11%**（图 9）。

![An agent loop in which a be-extra-careful line in the prompt adds a refund-history check. A bar chart shows cost per ticket rising 11%, from 1.59¢ without the booster to 1.77¢ with it.](./images/figure-09.png)
*图 9（FIG 9）——在我们的客服工单基准测试中，一句要求智能体对每张工单“格外小心”的强化词，使平均单票成本上升了 11%（从 1.59 美分升至 1.77 美分）。*

## 四、如何恰当地增减结构

### 总体指导原则

以下是我们当前针对解决与规避上述反模式的实践指南：

**验证（Verification）**

- 针对**已完成的工作**，对照清晰的完工标准[运行验收检查](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)。
- 将具体的验收失败信息反馈给 Claude，并限制重试次数。
- 避免冗余的校验指令或中间阶段的质量评审步骤。

**投入度控制（Effort）**

- 使用 [`effort` 参数](https://platform.claude.com/docs/en/build-with-claude/effort)控制 Claude 的投入程度。
- 避免使用语气强化词（`IMPORTANT`、`MUST`、`CRITICAL`）和脚本化的显式推理指令。
- 如果模型输出显得敷衍或肤浅，先尝试调高 `effort`，再考虑是否追加指令。

**流程指导（Process guidance）**

- 给 Claude 提供清晰的目标、[目标背后的原因](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#add-context-to-improve-performance)以及完工标准。
- 除非步骤的先后顺序或完备性本身至关重要，否则不要预先写死执行步骤。
- 删除过时的旧规则。
- 对于保留下来的规则，说明它们在何时适用以及为何存在。

**工具设计（Tool design）**

- 为 Claude 提供接口简洁的通用工具（如 Shell 或 SQL）。
- 避免提供功能重叠、用途单一的工具。
- 仅保留用于强制划定安全边界、或经测试证明确实有效的专用窄工具。

**多智能体协作（Multi-agent）**

- 告诉 Claude [在什么情况下委派子智能体是值得的](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5#controlling-subagent-spawning)。
- 避免强制委派（mandatory delegation）。
- 让 Claude [根据各部分任务所需的上下文来拆分工作](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop)。
- 避免预设固定的子智能体角色（例如机械照搬公司组织架构划分角色）。

**资源信号与持续执行（Resource signals and persistence）**

- 向 Claude 展示它需要围绕其做规划的真实时间与 Token 上限。
- 明确告知是希望它尽快收工，还是充分利用现有资源精耕细作。
- 如果 Claude 出现[过早停工](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2)，明确点出需要避免哪类过早中断，同时保留必要的审批节点。
- 避免设置相对于任务规模过小的资源上限，但仍应保留硬性上限作为兜底防线。

### 将本指南付诸实践

我们还将上述全部指导原则封装成了一个可在 Claude Code 中运行的 [skill](https://github.com/anthropics/skills/tree/main/skills/claude-api)。如果你想审计你的 Claude Code 指令配置（如 `CLAUDE.md` 与各类 skills），请在终端更新并在会话中运行以下命令：

```
$ claude update
$ claude
> /doctor prompt-audit
```

对于基于 [Claude Platform](https://platform.claude.com/) 构建的自定义 Harness，可以在智能体的工作目录中运行以下命令，检查提示词、工具描述或 skills：

```
$ claude update
$ claude
> /claude-api prompt-audit
```

你还可以直接对 Harness 代码本身进行反模式审计：

```
> /claude-api harness-audit
```

我们在客服工单基准测试中逐一植入了 8 种反模式，并分别运行对应的审计命令。平均而言，这些审计命令将单票成本降低了约 **23%**（图 10）。由于这些反模式是由我们人为植入的，请将该结果视为示意性参考。

![Two bar charts. Cost per ticket is 2.23 cents with the anti-patterns and 1.72 cents after the audits, down 23%. Accuracy is 99.1% with the anti-patterns and 99.9% after the audits, up 0.8 points.](./images/figure-10.png)
*图 10（FIG 10）——在我们的客服工单基准测试中，审计优化使单票成本下降约 23%（2.23 美分 → 1.72 美分），准确率提升约 0.8 个百分点（99.1% → 99.9%）。柱状图为 5 种提示词反模式与 3 种 Harness 反模式各自单独注入并测试后的平均值。*

我们发现这套指南具有普遍参考价值，但未必适用于每一个 Harness。为了评估在你自己的 Harness 上的真实效果，请在应用审计建议前后分别运行评测（evals），对比得分与成本变化。若想发现本文指南覆盖范围之外的 Harness 隐疾，最好的办法是**让 Claude 自己告诉你**。

在无人值守运行（unattended runs）中，为 Claude 提供一个专门的工具，允许它上报任务或环境中的异常问题——例如缺失文件、失效凭证，或者未抛出错误却静默失败的工具。这些上报记录能揭示你平时极易忽略的 Harness 缺陷。`/claude-api harness-audit` 会建议为尚未配备该能力的无人值守 Harness 补上此类上报工具；如果你的项目留存了这些故障报告，审计命令还会直接将其作为诊断证据加以利用。

随着时间推移与 Claude 能力持续跃升，这套指南以及 Harness 结构约束的“金发姑娘区间”也会随之演进。上述审计命令将持续更新，以沉淀我们当下最新的最佳实践，帮助你不断将提示词与 Harness 校准至与 Claude 能力相匹配的最佳状态。

---

## 第三部分：评论区总结内容

### 1. 元信息与采样说明

- **原帖链接**：https://x.com/claudedevs/status/2130377920824877172
- **配套官方博客**：https://claude.dev/blog/unhobbling-agent-harnesses/
- **作者**：ClaudeDevs（`@ClaudeDevs`）
- **采样来源**：`相关（Relevance）` 视图 130 条 + `最近（Recency）` 视图 39 条
- **去重与窗口**：合并去重共 **141 条**，按发布时间降序截取最近 **100 条**（已触达 100 条窗口上限）
- **采样时间跨度（UTC）**：`2026-12-08T20:15:06Z` → `2026-12-09T15:54:11Z`

---

### 2. 总体概览与情绪分布

在截取的 100 条有效公开评论中，预分类与人工复核统计如下：

- **原作者回复（`@ClaudeDevs`）**：0 条
- **实质人类讨论**：82 条（含约 4 条纯致谢/无正文配图互动及 2 条高度相关的同行博客延伸分享）
- **简短赞叹 / 打卡**：1 条（`@RobertSchimanek`）
- **AI Bot / 工具召唤指令**：17 条（`@bot` 14 条、`@grok` 3 条，主要用于一键总结与提炼提示词）
- **已剔除的伪装引流广告 / 垃圾回复**：0 条（无卖号、币圈推广等无关垃圾广告）

```mermaid
flowchart LR
    Total["采样评论窗口<br/>100 条（去重总数 141）"] --> Human["实质人类讨论<br/>82 条 (82%)"]
    Total --> Bot["AI Bot 召唤指令<br/>17 条 (17%)"]
    Total --> Short["简短赞叹互动<br/>1 条 (1%)"]
    Total --> Author["原作者回复<br/>0 条 (0%)"]
    Human --> Neg["质疑模型退化/官方双标<br/>高赞情绪主导"]
    Human --> Pos["认同精简 Harness 理念<br/>工程实践共鸣"]
    Human --> Ask["工具适用范围与基准追问<br/>理性技术探讨"]
```

> **一句话核心结论**：评论区呈现出剧烈的**“理念认同与信任危机并存”**的撕裂格局——资深 Agent 工程师高度认可“随模型变强持续做减法、从命令式微操转向声明式目标”的工程方法论，但大批付费用户借题猛烈抨击近期 Opus 5.5 疑似暗中降智与额度消耗飙升，并反讽 Claude Code 自身的系统提示词与工具开销就严重违背了这篇官方指南。

---

### 3. 原作者官方补充

截至本次采样时间，`@ClaudeDevs` 在该帖评论区 **暂无任何官方回复或补充**（0 条）。关于社区集中追问的“审计技能是否覆盖 `CLAUDE.md`”等问题，其实官方已在原博客正文给出答案（`/doctor prompt-audit` 审计 Claude Code 的 `CLAUDE.md` 与 skills，`/claude-api prompt-audit` 与 `/claude-api harness-audit` 审计自定义 harness）。

---

### 4. 核心讨论主题归类

#### 4.1 强烈反弹：将问题归咎于“Opus 5.5 疑似暗改降智（Nerf）”而非用户 Harness

这是全帖互动量最高、情绪最集中的主线，大量重度付费用户认为官方是在用“用户 harness 写得不好”转移模型退化与配额消耗过快的矛盾：

- **最高赞吐槽**：`@SpaceCoinMonkey`（♥338，6.2 万浏览，[原评](https://x.com/SpaceCoinMonkey/status/2130443944441819406)）痛批 Opus 5.5 发布初期宛如天才、如今却退化严重，讽刺官方是在为即将发布的 Opus 5.6 铺垫对比；`@nuruk_log`（[原评](https://x.com/nuruk_log/status/2130661773254832366)）与 `@coilceo`（[原评](https://x.com/coilceo/status/2130399570345783310)）也调侃“听起来新模型快发了”。
- **对“甩锅用户”的抗议**：`@SudoQuee`（♥26，7,091 浏览，[原评](https://x.com/SudoQuee/status/2130452731873693977)）怒斥多数人在家庭实验室里已做了充分配置，Claude 依然频频出错，要求官方停止削减 token、先修模型；`@TheTurnProject`（♥10，3,371 浏览，[原评](https://x.com/TheTurnProject/status/2130405275257475463)）直言文章具有侮辱性，自己有 3,000 小时 AI 开发经验并非“拿姿势不对（holding it wrong）”，并称已转用 Gemini。
- **性能退化与额度翻倍体感**：`@K7335807334520K`（[原评](https://x.com/K7335807334520K/status/2130690591596110028)）称即使关掉全部全局/项目指令、skills 和 MCP 也救不回当前 Opus 5.5 的表现；`@AnshulS06`（[原评](https://x.com/AnshulS06/status/2130652193883935201)）反馈此前一半 token 就能完成的任务如今耗费双倍 token 且质量下滑；`@FahkinPissaKid`（[原评](https://x.com/FahkinPissaKid/status/2130692491980734739)）抱怨仅开工 2 小时跑简单网页任务就消耗了 10% 周额度；`@mlcarldev`（♥8，[原评](https://x.com/mlcarldev/status/2130451878580199687)）讽刺官方把“模型不听指令”包装成了特性而非 Bug；`@delek101`（♥9，[原评](https://x.com/delek101/status/2130566809028112686)）、`@timschuster`（[原评](https://x.com/timschuster/status/2130557326172328292)）与 `@ossianravn`（[原评](https://x.com/ossianravn/status/2130440965907267982)）则呼吁退款及停止对付费用户做无告知的后台实验。

#### 4.2 “回旋镖”批评：反讽 Claude Code 自身就违背了官方指南

不少开发者把矛头指向 Anthropic 自家产品的上下文膨胀与生态封闭：

- **官方产品自相矛盾**：`@MatthewParrott`（♥28，1.4 万浏览，[原评](https://x.com/MatthewParrott/status/2130438667105669256)）直言“Claude Code 违背这些指南的程度简直令人发指”。
- **具体膨胀数据质问**：`@YuriyMykhasyak`（♥3，[原评](https://x.com/YuriyMykhasyak/status/2130405685959815213)）连发三问：为何在空目录新建 Claude Code 会话的基础 harness 从 40k 膨胀到近 80k？为何编码会话会加载聊天端的法律连接器？为何不需要浏览器工具时还要白白占用 20k token？
- **系统提示词与订阅限制**：`@chaddoebelin`（♥16，8,423 浏览，[原评](https://x.com/chaddoebelin/status/2130408121130533088)）认为真正束缚模型的是官方内置的 system prompt；`@RandomPerson242`（♥5，[原评](https://x.com/RandomPerson242/status/2130546908737208607)）质问护栏和追踪浪费了多少用户的 token；`@redabylka_`（♥4，4,730 浏览，[原评](https://x.com/redabylka_/status/2130400990734254425)）趁机吐槽“如果允许把 Claude 订阅用到第三方 harness 上，这篇博客才真能派上用场”；`@xddot_rad`（[原评](https://x.com/xddot_rad/status/2130652692636938250)）质疑为何需要靠额外装一个 skill 来解除软件自身的束缚。

#### 4.3 工程方法论高度共鸣：声明式目标与持续“做减法”

在一线 Agent 构建者群体中，这篇文章的核心洞见引发了强烈的实操共鸣：

- **金句总结本质**：`@aviralgarg05`（[原评](https://x.com/aviralgarg05/status/2130691899275301293)）精辟指出：“一半的提示词工程，都是在清理上一代提示词工程留下的犯罪现场。”`@jorgealvarez`（[原评](https://x.com/jorgealvarez/status/2130606897459826932)）概括为“要以声明式（declarative）而非命令式（imperative）与 Agent 对话——告诉它目标是什么，而不是每步该怎么走”。`@HaecceitasElf`（[原评](https://x.com/HaecceitasElf/status/2130649611371196475)）与 `@emptyeyesooo`（[原评](https://x.com/emptyeyesooo/status/2130514598222831882)，“微操越多，Agent 越放不开手脚”）持相同看法。
- **中文与跨语种实战印证**：`@AAS79`（♥7，5,027 浏览，[原评](https://x.com/AAS79/status/2130660466292580755)）提炼出去掉“再检查一遍”（+23% 成本）与逐步评审（+89% 成本）的关键警示；`@yihangguqin`（[原评](https://x.com/yihangguqin/status/2130537846238744864)）分享自己在多 Agent 内容生产中已砍掉多余的中间复查，仅保留最后人工把关；`@Ytsfred_Builds`（[原评](https://x.com/Ytsfred_Builds/status/2130489840928203106)）强调无论 harness、skill 还是 prompt 都必须随模型演进不断精简甚至删除；`@pingfengjj`（[原评](https://x.com/pingfengjj/status/2130586308246704224)）感叹“自己一半的 Agent bug 来自膨胀的上下文而非模型”；`@bigil7733`（♥3，[原评](https://x.com/bigil7733/status/2130575104602181838)）与 `@Sujay__Raj`（[原评](https://x.com/Sujay__Raj/status/2130407748068352168)）同样认为糟糕的旧验证脚本正在白烧 token。
- **松绑子智能体与“苦涩的教训”**：`@ozanh_dev`（[原评](https://x.com/ozanh_dev/status/2130398214750683471)）决定立即取消工作流中的强制子智能体委派，交由主编排器自行决定；`@_littleplato`（[原评](https://x.com/_littleplato/status/2130395769530097689)）反思盲目照搬“主 Agent 强制派发给实现 Agent”的架构正印证了 Bitter Lesson；`@meowsbyamit`（[原评](https://x.com/meowsbyamit/status/2130568452855521326)）从成本机理补充解释：每多一个额外模型节点，就意味着以未命中缓存的方式重新读取历史上下文。
- **时间信号获赞**：`@juanstoppa`（[原评](https://x.com/juanstoppa/status/2130417785205653613)）特别指出“时间信号（time signal）”很可能是自建 Agent 时最重要的一条建议。

#### 4.4 基准严谨性与反方实操质疑

多位理性工程师对文章中的实验设计与部分结论提出了有价值的反驳：

- **玩具基准的可外推性**：`@TrdeGodForexman`（[原评](https://x.com/TrdeGodForexman/status/2130403532092199162)）与 `@Ethan_zhh`（[原评](https://x.com/Ethan_zhh/status/2130655703052538282)）指出，23% 的降本幅度是在官方自行埋入反模式的“玩具基准（toy benchmark）”上测得的，真实业务工单是否能复现同等收益仍需打问号；`@clay_phi`（[原评](https://x.com/clay_phi/status/2130623345141948418)）追问官方为何未公开“逐条移除规则”的消融评测数据。
- **特定场景下仍需明确规范与复查**：`@PoSH_Father`（[原评](https://x.com/PoSH_Father/status/2130675736046669975)）指出在 CI/CD 与安全合规场景中，不提供上下文的“裸奔 Claude”依然会漏掉基础安全最佳实践，自定义 harness/skill 仍是唯一有效方案；`@whyKusanagi`（♥2，[原评](https://x.com/whyKusanagi/status/2130430965449425404)）反驳“删掉 double-check”的说法，称在游戏开发中 Opus 仍频繁漏检素材摆放位置；`@constantwaffle`（[原评](https://x.com/constantwaffle/status/2130462905070182514)）则对“Claude 能自己找到更好解法”表示不以为然。
- **推理脚手架被拒的真实动因**：`@LiangSong850509`（[原评](https://x.com/LiangSong850509/status/2130508436001722818)）敏锐指出，文中提到“Opus 5.5 下要求写出推理过程可能导致请求被拒绝”，其真实原因恐怕是模型专门做了**反蒸馏（anti-distillation）**安全限制，而不仅是技术能力演进。

#### 4.5 审计 Skill 实测反馈与生态延伸追问

- **实测正面反馈**：`@ez4yzs`（[原评](https://x.com/ez4yzs/status/2130562948091531464)）表示“使用了这两个命令检测我的项目，真的有用”；`@initcore`（[原评](https://x.com/initcore/status/2130416041415369069)）称已靠指南查出了自己配置里的缺口；`@nabendu82`（[原评](https://x.com/nabendu82/status/2130549912014356755)）与 `@sametgur`（[原评](https://x.com/sametgur/status/2130399107034611937)）计划直接让 Claude 读完博客自我优化。
- **适用边界与多模型兼容性**：`@alx_build`（♥6，4,285 浏览，[原评](https://x.com/alx_build/status/2130400622675464348)）、`@amansharma8000`（[原评](https://x.com/amansharma8000/status/2130653795411697841)）与 `@johnaspinallai`（[原评](https://x.com/johnaspinallai/status/2130428914564542955)）追问该 skill 是否覆盖项目里的 `CLAUDE.md`；`@0x41_0x4C`（[原评](https://x.com/0x41_0x4C/status/2130423782955426234)）担忧按此优化是否会**过拟合 Claude 专属特性**，导致使用多模型/多 harness 的团队在其他模型上效果下降；`@jack_19_sparrow`（[原评](https://x.com/jack_19_sparrow/status/2130657008336637976)）建议统一整合 `doctor`、`prompt-audit`、`harness-audit` 三个分散命令。
- **“元 harness”悖论**：`@ligayabeebe`（[原评](https://x.com/ligayabeebe/status/2130691840206590207)）、`@Saadjawed09`（[原评](https://x.com/Saadjawed09/status/2130683537431085321)）与 `@powns_ai`（[原评](https://x.com/powns_ai/status/2130478962107388166)）点出一个颇具讽刺意味的现实——如今大量 harness、skill 和 brief 本身就是让 Agent 自己写的，模型本身是否已内化这些最新最佳实践，而不是继续生成老一代“冗长拐杖”？

---

### 5. 实操建议与共识提炼

结合文章本身与评论区高价值实战反馈，落地时可遵循以下 5 条实操原则：

1. **先跑基线评测（Eval），再按需做减法**：切勿盲目照单全收“全删规则”。先在自己的真实任务集上记录当前得分与 token 成本，再用 `/doctor prompt-audit` 或 `/claude-api harness-audit` 逐项清理，保留经数据证实确实防出错的领域规则（尤其是安全、CI/CD、视觉/游戏资产验收等强约束场景）。
2. **优先砍掉高成本低收益的“三大历史拐杖”**：重复自查指令（“再检查一遍”）、每步工具调用都过一遍评审模型、以及按组织架构硬拆的强制子智能体委派——这些机制在新一代模型上往往只抬高未命中缓存的 token 消耗。
3. **跨模型团队需警惕“单模型过拟合”**：若团队同时混用 Claude、Codex、Gemini 等多个模型，不能直接按单一前沿模型的极简规范删光全部结构化引导，建议区分“模型无关的业务事实/验收标准”与“特定模型的行为微操”。
4. **把隐形限制变成显式资源信号**：在长程或多 Agent 编排中，向模型明确暴露真实的已耗时、剩余时间与合理的 token 预算，避免预算过小触发模型提前“写交接笔记躺平”，也避免黑盒超时导致中途截断。
5. **警惕“Agent 写给 Agent 的提示词膨胀”**：当你让模型帮你生成 `CLAUDE.md`、Skill 或子任务 brief 时，务必事后用声明式标准（只留目标、原因、验收条件）做一次人工或 `prompt-audit` 瘦身，防止旧范式自我繁殖。
