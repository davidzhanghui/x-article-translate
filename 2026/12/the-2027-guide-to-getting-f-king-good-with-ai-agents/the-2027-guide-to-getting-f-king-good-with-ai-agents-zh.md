# 2027 年精通 AI Agents 终极实战指南（概要总结 · 全文翻译 · 评论洞察）

> **英文原标题**：The 2027 Guide to Getting F**king Good with AI Agents
> **作者**：Avid (`@Av1dlive`)
> **发布时间**：2026-12-21T16:32:45.000Z
> **原文链接**：https://x.com/Av1dlive/status/2135050853451178475
> **配套本地文件**：[英文原稿](./the-2027-guide-to-getting-f-king-good-with-ai-agents.md) ｜ [独立评论区报告](./comments-summary.md)

![Cover](./images/cover.jpg)

---

## 第一部分：整篇文章概要总结

### 1.1 一句话定位

本文是面向 2027 年构建者的完整 7 层 AI Agent 工程栈实战手册：从“妄想式高目标 + 确定性验证门禁 + 领域词表”的输入升级，到基于 Paradigm 实证规律的“无闲聊干净工件蜂群”，再到离机 VPS / 多系统云 VM / 分层推理与开源权重备份 / 实时语音交互与优先级决策收件箱，附带全套可运行命令、YAML 配置与 15 分钟一键引导提示词。

### 1.2 核心观点

- **高野心输入 + 冷酷验证输出**：用 `delusional prompting`（100x 加速 / 删半代码库 / 形式化验证）和并行 `worktree` 竞速替代胆怯的逐行微调；用可执行测试、类型检查与属性测试替代臃肿的散文 `AGENTS.md`（工具链为 `backnotprop/pstack`）。
- **领域术语就是 Agent 的压缩算法**：在每个仓库提交一份不超过 120 行的 40 词 `docs/VOCAB.md`（架构原语 / 反模式 / 验证指标 / 顶层工艺各 10 词），用精确行话消除模型均值化废话。
- **会闭嘴的蜂群远胜超长单会话**：引用 Paradigm《Swarm Scaling Laws》（$75K+ 受控实验、1,700+ 会话）：单会话存在 **$20 塑性悬崖**；跨轮传递散文摘要/笔记/`.git` 历史会让结构性突破率从 **27.8% 暴跌至 0.0%**；仅传验证通过的代码工件 + 无提示数值目标的“干净工件接力”在 14 场配对实验全胜（14/14，p = 0.00012），速度提升 **8x–10x**。
- **离机运行 + 专栈专用**：推荐四套 Harness——① `Tern + OMP`（纯 Rust 重启不丢会话 + QUIC + YAML 路由）；② `Orca + Bots`（Slack/Linear/GitHub 派单）；③ `Serein`（macOS 全域助理 + 每轮私有 git ref 撤销）；④ `T3 Code` + 加固 `$15/月` VPS + Tailscale + 受限 1Password 保险库。搭配 Grok Build 多系统云 VM（Ubuntu/Windows/macOS）与 Omarchy 4.6 / Mac mini 24/7 常驻机。
- **掌控推理供应链与开源权重**：三层路由（10% 顶配规划 / 50% 廉价云端 Worker 如 DeepSeek V4.1 Flash / 40% 本地免审查权重），配合稳定系统前缀提高 KV-cache 命中，可将周度蜂群账单压降 **75%–90%**；用 `llmfit`、`OpenFace`、`Pirate Face`、`drforbin.ai` 与 `heretic` 实现权重永久备份与手术式去拒答。
- **交互层与决策层彻底解耦**：`<300ms` 的全双工语音/实时视频屏幕层（`GPT-Live-1.2` / `Skydive` 及其开源平替 `Freefall` / `OpenSky`）只负责澄清与生成结构化 JSON 工单，深推理与验证门禁全部丢给后台异步蜂群。
- **三层记忆 + 排序式决策收件箱（Decision Inbox）**：仅保留 `Tier 0`（自动执行）、`Tier 1`（可逆通知）与 `Tier 2`（硬停等审批）；人类按 `受阻 Worker 数 × 紧迫权重 × 爆炸半径` 排序，每天早晚各用 15 分钟集中批处理 `Tier 2` 决策卡。

### 1.3 方法论

```mermaid
flowchart LR
  P1["Act I · 提示与蜂群\n(1. 妄想提示+验证门禁\n2. VOCAB.md\n3. 干净工件接力)"] --> P2["Act II · 底座与推理\n(4. 离机 VPS/Harness/多OS VM\n5. 三层推理路由+永久权重)"]
  P2 --> P3["Act III · 指挥与自治\n(6. 语音/屏幕交互层解耦\n7. 三层权限+决策收件箱)"]
```

| 层级 | 核心工件 / 工具 | 关键指标 / 阈值 |
| --- | --- | --- |
| **Part 1 验证闭环** | `p-stack` + 4 道确定性门禁 | 静态/行为/对抗/差值四门全过 |
| **Part 2 领域词表** | `docs/VOCAB.md`（40 词） | 严格 `< 120` 行，禁用空洞热词 |
| **Part 3 蜂群接力** | `paradigmxyz/nanoclimb` 契约 | 单腿上限 `$15`；零 Agent 间闲聊 |
| **Part 4 离机基建** | Tern+OMP / Orca / Serein / T3 Code / Grok Build | 独立 worktree + Tailscale + 受限保险库 |
| **Part 5 推理权重** | `models.yml` / `llmfit` / `OpenFace` / `heretic` | 成本降 `75%–90%`；KV-cache `>80%` |
| **Part 6 交互解耦** | `GPT-Live-1.2` / `Skydive` / `Freefall` | 交互延迟 `<300ms`；VAD 阈值 `0.65` |
| **Part 7 自治风控** | `permissions.yaml` + Decision Card | 早晚各 15 分钟批处理 Tier 2 |

### 1.4 关键启示与实操避坑

1. **先立门禁，再谈野心**：没有新鲜运行通过的测试/基准/属性检查，任何高目标提示词都只会制造审查负债。
2. **切忌“仿组织架构聊天蜂群”与“留散文笔记交接”**：多个 Agent 互相聊 Slack、或在共享文件夹写长总结接力，都会引发群体趋同与思路污染。
3. **分步落地而非一夜全上**：如评论区调侃“早饭前 7 层？”，建议先用文末的 15 分钟引导提示词搭起第 1–3 层骨架，再逐步迁移 VPS、语音与权重备份。
4. **阅读核实提醒**：文中涉及大量 2026 年末前沿产品与数据（如 `Tern 1.0`、`Skydive`、`Grok Build macOS/Windows VM`、`pirateface.co` 等及各类 GitHub star 数），具体版本与参数应以官方最新文档与仓库为准。

---

## 第二部分：文章中文全文翻译

# 2027 年精通 AI Agents 终极实战指南

如果你想在 2027 年从零开始把 AI Agents 用到出神入化，就从这篇文章开始吧。

这就是我正在运行的 **7 层完整技术栈**，里面包含了每一条命令、每一份配置和每一段可以直接运行的提示词：

1. 验证门禁提示词、并行 worktree 竞速与 `p-stack`
2. 干掉平庸 AI 废话的 40 词 `docs/VOCAB.md`
3. Paradigm 的干净工件蜂群接力（快 8x 到 10x，零上下文污染）
4. 离机基础设施：Tern + OMP、Orca Bots、Serein、跑在 $15/月 VPS + Tailscale 上的 T3 Code、Omarchy 与 Grok Build 多系统云 VM
5. 三层推理路由（省钱 75% 到 90%）与真正属于你的永久本地权重
6. 接入异步蜂群的亚 300ms 语音与实时屏幕控制（GPT-Live-1.2 与 Skydive）
7. 三层记忆、`permissions.yaml`、排序式决策收件箱与 15 分钟总引导提示词

只要把这套东西正确搭起来，你就拥有了超能力。

在拆解整套栈之前，先拿你眼前正打开的任意仓库跑一个 60 秒测试。

2026 年那种做软件的方式已经死了。

在笔记本上开一个编程 Agent，靠发提示词一点点推着它写完功能，手动修它的 bug，然后关掉标签页……那只是热身。

2027 年真正能高频交付的构建者，拼的不是在单个窗口里打字更快。

他们是在搭建 Harness、本地与云端 VM、实时桌面控制以及验证闭环——哪怕人不在桌前，机器也在持续构建。

绝大多数构建者正带着和一年前一模一样的聊天窗口走进 2027 年……然后疑惑为什么自己的产出毫无变化。

这篇指南将为你交付：

- 完整的 2027 构建者技术栈：从 Harness 和多系统云 VM 到 Mac mini、Omarchy 与 Skydive
- 如何搭建真正的记忆、技能与领域词表层，让你的 Agent 不再每次从零开始
- 在你亲眼看代码之前就能抓出烂活的精确验证门禁与评测闭环
- 合上笔记本后，如何通过手机、Slack 或语音派单并审查真实构建
- 加固的 $15/月 VPS + Tailscale 方案、KV-cache 成本账本，以及一套今天就帮你把所有组件接好的 15 分钟引导提示词

在拆解技术栈前，先拿你当前打开的任意仓库或项目做个 60 秒测试。

### 先试试这个

打开你最强的编程 Agent，把下面这段话直接贴给你代码库或工作流里一个真实的性能/复杂度瓶颈。

不要降低目标，也不要问它要什么建议清单。

```text
不要提出稳妥的渐进式重构方案。
把当前实现当成一个朴素基线（naive baseline）。
1. 设计 3 种截然不同的架构，让该目标提速 10 倍，或将其复杂度砍半。
2. 在 3 个隔离的临时分支或 worktree 中把 3 种方案全部实现出来。
3. 编写确定性基准测试与属性测试（property test）套件，证明正确性并测量延迟、内存与边界失败率。
4. 全新运行该测试套件，删掉失败的那 2 个实现，只给我展示胜出方案的 diff 以及证明它击败基线的精确命令输出。
```

如果发这段提示词让你心里有点发怵，那就对了。这种不适感，正是本文要帮你撞碎的天花板。

### 每一部分分别交付什么

整体路线图如下：

- **第 1 部分：别像实习生一样发提示词**（工件：即拷即用的“验证门禁妄想式提示词”模板 + `p-stack` 安装命令）
- **第 2 部分：升级你的语言**（工件：40 词 `docs/VOCAB.md` 领域词表提取提示词）
- **第 3 部分：蜂群胜过单兵**（工件：`paradigmxyz/nanoclimb` 快速上手 + 4 条零闲聊接力契约）
- **第 4 部分：搬离你的笔记本**（工件：Tern + OMP、Orca + Bots、Serein 以及跑在 [@EXM7777](https://x.com/EXM7777) VPS 栈上的 T3 Code 实测配置）
- **第 5 部分：掌控你的推理与权重**（工件：三层模型成本路由矩阵 + Pirate Face / OpenFace / llmfit / heretic 永不丢权重工作流）
- **第 6 部分：把大脑与双手拆分**（工件：GPT-Live-1.2 前后端分离 YAML + 语音转蜂群工单提示词）
- **第 7 部分：全天候常驻而不失控**（工件：三层 `permissions.yaml` + Coinbase 风格决策收件箱卡片模板）
- **尾声：2027 独立操盘手节奏 + 15 分钟捷径**（工件：一份把第 1～7 部分一次性接入你工作区的总引导提示词）

![Figure 1](./images/figure-01.jpg)
*完整的 2027 技术栈：拉高提示词上限、按层路由推理、把 Harness 搬离笔记本、运行只传工件的蜂群、用语音发号施令，并把不可逆动作统一收口进决策收件箱。*

---

### 第一幕：提示词与蜂群引擎

#### 为什么胆怯的提示词会锁死你的 Agent

绝大多数人和前沿模型说话，就像在小心翼翼地管一个入职第一周的脆弱实习生。

他们只敢提小而客气的改动，手把手盯着每一步，再逐行人工审查。

这制造了一个双面陷阱：

- **胆怯的输入**：对前沿模型客客气气地提小问题，白白浪费了它 90% 的能力上限。
- **未验证的输出**：让它干大活却不挂确定性验证，只会堆出一座审查负债山。
- **真正的解法**：在输入端拉出荒谬的高野心，在输出端套上冷酷的自动化验证。

**铁律 1：妄想式提示（Delusional Prompting）**

我自己工作流的第一条铁律叫妄想式提示（由 SpaceXAI 的 [@poteto](https://x.com/poteto) Lauren Tan 提出）：你的提示词应该让人觉得“有点不太讲理”。

把目标一路推高，直到逼出结构级重想：

- **速度**：让 Agent 把一条热点路径提速 100 倍。
- **简洁**：让它在不破坏任何一条不变量（invariant）的前提下删掉一半代码。
- **正确性**：让它把你修过的每一个 bug 都转成属性测试，抽取出系统里全部隐式不变量，然后要么形式化证明每一条，要么给出具体反例。

**铁律 2：并行狂烧（Parallel Megacooking / Rageprompting）**

第二条铁律是并行狂烧（[@poteto](https://x.com/poteto) 称之为 rageprompting）：别再对着一份脆弱草稿耐心哄劝了。

把单线程修改变成一场残酷的锦标赛：

- **候选方案竞速**：在隔离的 worktree 中并行拉起 3～5 个尝试，让它们正面竞技，毫不犹豫删掉输家。
- **规模化“破坏性压测”（grief-test）**：做崩溃测试时，拉起 10,000 个无头机器人去疯狂折磨你自己的应用，把每一次崩溃保存成确定性重放种子（replay seed）。

![Figure 2](./images/figure-02.jpg)
*别再呵护一份脆弱草稿：在 3 个隔离 worktree 中展开竞速，用 10,000 个无头破坏机器人狠狠锤打，让 4 道确定性门禁自动修剪掉输家。*

**铁律 3：用可执行证明取代散文规则**

第三条铁律确保前两条安全落地：别再把大段散文说明塞进臃肿的 `AGENTS.md` 文件里了。

把每一条能转化的规则都替换成可执行代码（类型、严格 lint、编译器检查、属性测试与集成测试）：

- **散文为何失败**：随着上下文不断填满，散文规则会悄无声息地失效衰减。
- **代码为何胜出**：报红的编译错误或失败的属性测试，模型绝对没法靠幻觉糊弄过去。
- **背后的工具栈**：这一原则演变成了由 [@poteto](https://x.com/poteto) 打造的 `p-stack`，独立镜像仓库包括 `backnotprop/pstack`（8,612 GitHub 星标）与 `michael-denyer/pstack-claude`（5,765 星标），并由 [@ziwenxu_](https://x.com/ziwenxu_) 体系化落地。
- **运行定律**：正如 [@ziwenxu_](https://x.com/ziwenxu_) 所说，如果你的 Agent 无法用一条新鲜跑通的命令来证明自己的工作，你就得整天给它当保姆。

#### 经验证的 `p-stack` 精确安装命令

`p-stack` 以标准 Agent Skills（`skills/<name>/SKILL.md`）形式分发，无需绑定特定 IDE。

一条命令即可装入 Claude Code、Codex、Pi、OMP、Cursor、OpenCode、Antigravity 或 Hermes Agent：

```bash
# 跨 claude code, codex, pi, cursor, opencode, antigravity, hermes 通用安装
npx skills add backnotprop/pstack

# antigravity 原生插件安装（暴露 /pstack:<name>）
agy plugin install https://github.com/backnotprop/pstack

# hermes agent 单技能安装
hermes skills install backnotprop/pstack/<name>
```

如果你用 [@ziwenxu_](https://x.com/ziwenxu_) 的 Claude Code 工作流，把下面四个在完成前强制要求证明的核心斜杠命令接进去：

- `/setup-pstack`：扫描仓库并接入确定性测试、类型检查与 lint 钩子，给 Agent 造出真正的评分台。
- `/poteto-mode`：将 Agent 切换为高野心、多尝试执行模式，拒绝一切散文借口，只认新鲜跑通的命令输出。
- `/sharpen`：在改动任何一行代码之前，把含糊的人类需求改写为带明确通过/失败断言的可测规格。
- `/poteto-help`：打印当前仓库激活的验证门禁与技能绑定。

#### “顶到天花板”提示法（把调研当成地板）

就算是很靠谱的操盘手，在叫 Agent “先调研最佳实践”时也会踩第二个坑。

Agent 读了五篇博客，把行业共识当成圣旨，然后照抄了所有人早就交付过的那套平庸方案。

在我自己的工作流（[@Av1dlive](https://x.com/Av1dlive)）里，我用一条“顶到天花板（on the ceiling）”指令来破局：

- **先做提取**：让模型搜索该话题的全部资料，拎出已知最佳做法。
- **翻转框架**：明确告诉它把那整堆调研结果当成**地板**，而不是天花板。
- **允许推翻共识但必须举证**：明确授权它反驳搜到的最权威来源，唯一条件是——必须用基准测试、反例或可运行工件证明自己的方案更优。

#### 确定性验证门禁闭环

绝不允许妄想式提示的产物直接合入 `main`。

每一次高野心运行，在你亲眼看到 diff 之前都必须闯过四道机械检查：

1. **静态门禁**：严格类型、linter 与 schema 检查零压制警告通过。
2. **行为门禁**：单元测试、集成测试与历史 bug 回归种子必须全新运行通过（绝不认两轮前的缓存日志）。
3. **对抗门禁**：至少运行一项属性测试、模糊测试（fuzz）或无头破坏测试，主动试图击穿新的不变量。
4. **差值门禁**：一份具体的改造前后对比测量（延迟、包体积、代码行数、吞吐量或成本），证明胜出候选确实击败了基线。

#### 工件：验证门禁妄想式提示词模板

把它存成快捷片段或 Skill，只要任务重要到值得击败平均答案，就触发它。

```text
角色：Staff 级对抗式工程师。

步骤 1（顶到天花板）：
搜索本仓库与当前针对该问题的最佳实践。把你找到的已知最佳做法当成【地板】，而不是天花板。只要你能用数据证明更优设计，我明确允许你推翻行业共识。

步骤 2（妄想级目标）：
目标：[填入 10 倍级目标，例如：把 p99 延迟从 420ms 压到 <40ms，或在外部行为完全一致的前提下删掉 40% 代码行数]。

步骤 3（并行狂烧）：
创建 3 个隔离的 git worktree，实现 3 种结构上截然不同的方案（不是同一思路的参数微调）。

步骤 4（确定性验证门禁）：
汇报前必须全新运行命令（禁止使用过期日志），证明：
- typecheck + lint 退出码 0
- 全量测试套件 + 至少 1 个新增属性/模糊测试 退出码 0
- 改造前后基准对比表（基线 vs 全部 3 个候选）

步骤 5（修剪）：
干净地删掉失败的那 2 个 worktree。只返回：
1. 胜出架构摘要（最多 5 行）
2. 实际运行的精确命令及原始通过/失败与基准数据
3. 你仍未能证伪的剩余边界情况
```

![Figure 3](./images/figure-03.jpg)
*没有证明的野心只会制造审查负债：让三个并行候选穿过四道确定性门禁，在人类读第一行代码之前先删光所有输家。*

---

#### 第 2 部分：升级你的语言（领域词表清单）

每一条顶级提示词背后都有一条几乎没人提过的铁律：**你只能提示你脑子里知道的概念。**

看看同一个模型、同样的 token 预算下，一句话造成的云泥之别：

- **含糊提示词**：“让界面看起来更干净、更现代一点”——模型会把一千万套平庸 SaaS 模板求平均，递给你一坨紫渐变废话。
- **从业者提示词**：“采用严格的 8px 基线网格、瑞士编辑排版层级、等宽数字（tabular numerals）、1px 细分割线，并把唯一一种朱红色强调严格保留给状态切换”——模型瞬间切进权重空间里截然不同的另一块区域。

同一个模型。同样的 token 预算。完全不同的产出。

##### 词表就是压缩算法

领域词表才是 AI Agent 真正意义上的压缩算法（[@poteto](https://x.com/poteto) 和 [@ziwenxu_](https://x.com/ziwenxu_) 都极度依赖这一点）。

一个精确的从业者术语，承载的信息密度抵得上三段笨拙的解释。多智能体研究（arXiv 2607.22682）也解释了原因：共享且无歧义的领域原语能大幅削减协作漂移与脑补假设。

看看把外行描述换成真实行话时，三个领域的差别有多大：

- **系统工程**：别说“让数据库在高流量下快点”，改为“消除 N+1 查询，补齐覆盖复合索引，强制 keyset 游标分页，并用带 stale-while-revalidate 的 singleflight 缓存包裹热点读”。
- **界面设计**：别说“让仪表盘别那么乱”，改为“剥离装饰性卡片边框，指标统一用 `tabular-nums` 对齐，次级筛选收入渐进披露气泡框，高对比度填充色严格留给主行动按钮”。
- **推理工程**：别说“降低我的 API 账单”，改为“固化静态系统前缀提升 KV-cache 命中率，非交互式分类走 FP8 量化权重批处理，并用结构化文法解码锁死输出 token 漂移”。

##### 搭建你的 `docs/VOCAB.md`

你不需要为涉足的每个领域背下 400 个术语。

只要在每个仓库里维护一份轻量级词典，让你和所有 Agent 共享同一套原语：

- **按项目提交 `docs/VOCAB.md`**：让每个 Worker 从第一轮起就使用高精度术语。
- **严格控制在 120 行以内**：保持上下文窗口精干，绝不导致提示词膨胀。
- **冷酷修剪**：只有当某个新词能可衡量地提升产出质量时，才加进去。

![Figure 4](./images/figure-04.jpg)
*领域词表才是真正的压缩算法：把调研当成地板、禁用空洞热词，把 40 个从业者原语锁进 `docs/VOCAB.md`。*

##### 工件：40 词 `docs/VOCAB.md` 领域词表提取提示词

每次切入新领域（编译器、交易微结构、编辑级设计、增长文案、音频管线）时跑一遍，把结果提交到 `docs/VOCAB.md`。

```text
你正在为一支负责以下领域的 AI Agent 团队编写高信噪比领域词表参考：[填入领域，例如：高吞吐 Rust Web 服务 / 编辑级数据可视化 / 直接响应型 X 文案]。

请生成一份适用于 docs/VOCAB.md 的 Markdown 文件，严格包含 40 个从业者级术语，分为 4 类，每类 10 个：
1. 架构与结构原语（10 词）
2. 需要禁止的失败模式与反模式（10 词）
3. 质量指标与验证原语（10 词）
4. 拉开 Top 1% 与平庸产出差距的工艺与打磨技法（10 词）

每条词条规则：
- 格式：- **精确术语**：一句话操作级定义。（替代模糊说法："..."）
- 零空洞热词（禁用 "seamless"、"robust"、"modern"、"optimize"、"clean" 等词）。
- 每个术语在被调用时，必须真实改变编程或写作 Agent 的输出内容。
- 全文严格控制在 120 行以内，便于干净加载进上下文。
```

---

#### 第 3 部分：蜂群胜过单兵（Paradigm 缩放定律与蜂群工程）

如果你还相信“开一个带 100 万 token 上下文的超长单 Agent 会话就能解决最难工程问题”，2026 年 12 月的数据刚刚处决了这个假设。

Paradigm 的《Swarm Scaling Laws》（[paradigm.xyz/writing/swarm-scaling-laws](https://paradigm.xyz/writing/swarm-scaling-laws)，[@danrobinson](https://x.com/danrobinson)）用硬核数字验证了我在自己项目里的长期体感：

- **研究规模**：超过 $75,000 受控实验算力，最多 128 个 Agent。
- **配套 Harness（`paradigmxyz/nanoclimb`）**：记录了超过 1,700 次自治编程 Agent 会话、1000 亿+ 上下文 token 以及 $46.5K+ API 算力的精确实验数据。
- **评测基准**：Anthropic 的 VLIW SIMD 调度挑战与 Paradigm 的 Rust Prop-AMM 做市基准。

##### Paradigm 蜂群数据的四大发现

以下四项结论应该永久改变你构建 Agent 工作流的方式：

1. **$20 单会话塑性悬崖（plasticity cliff）**：连续运行的单兵会话，几乎所有宏观架构突破都发生在前 $15 到 $20 的算力内；此后大约 90% 的剩余轮次，都耗费在围绕初始设计的胆怯局部调参和随机种子扫描上。
2. **非代码交接污染（non-code handoff poisoning）**：2026 年最反直觉的实验结果。当 Paradigm 在重置交接时把上一棒的散文总结、`results.tsv` 账本、`.git` 历史、残留扫描脚本或隐藏的 `~/.claude` 记忆笔记传给下一棒时，结构性突破率从 **27.8% 暴跌至 0.0%**。
3. **干净工件失忆（clean-artifact amnesia）14/14 全胜**：当 Paradigm 清空所有散文、**仅把最优且通过验证的代码工件**交给全新 Agent 时，干净代码接力在前瞻性配对试验中拿下 **14 胜 0 负**——跨 Claude Opus 5.5 做 Rust Prop-AMM（6/6）与 Gemini 4 Neon 做 VLIW（8/8），合并显著性 p = 0.00012。
4. **零直接 Agent 间聊天胜出**：爱聊天的多 Agent 团队会陷入自由式群体跟风（swarm herding），把 token 烧在演戏式协作上；而干净代码重置 + 无状态数值拉伸目标（零算法散文暗示）以 **8x 到 10x 更快的速度**抵达前沿，速度和成本双杀单兵。

##### 蜂群思维：一场接力赛，不是公司组织架构图

运行心法（用 Paradigm CTO Georgios Konstantopoulos 的话总结）就三步：提大目标、放到云端跑、然后闪开别挡路。

这正是我在自己蜂群工程构建（[@Av1dlive](https://x.com/Av1dlive)）以及我们的 Fable 5.2 / Opus 5.5 + Gemini 4 Neon `/swarm` 循环里执行的架构：

- **什么会失败**：搭一张山寨公司组织架构图，让“PM Agent”用散文跟“Staff Agent”聊，再跟“QA Agent”聊（那不过是在烧 API 额度模拟一个烂 Slack 频道）。
- **什么能胜出**：把蜂群工程当成一场带冷酷裁判的干净接力赛。

##### 经验证的 `paradigmxyz/nanoclimb` 快速上手

`nanoclimb` 能把任何拥有客观数值评估脚本的仓库，变成驱动 `nanocode` 的自动化干净重置接力与异步并行蜂群运行器。

它强制执行跨棒干净工件失忆、宿主隔离的真值评测（防止 Worker 刷分作弊）、分级数值拉伸目标，以及一套定性的双门禁平台期裁判（Two-Gate plateau referee）：

```bash
# 1. 克隆 Paradigm 官方蜂群运行器
git clone https://github.com/paradigmxyz/nanoclimb.git
cd nanoclimb

# 2. 初始化带确定性数值评估脚本的目标仓库
nanoclimb init

# 3. 启动干净重置接力 / 并行 Worker 优化循环
nanoclimb run
```

就算你不直接跑 `nanoclimb`，也请把它的这套架构偷过去，用在你 Claude Code、Codex、OMP 或 Orca 里的每一个多智能体构建中。

##### 工件：4 条零闲聊接力契约

每当你要在硬核问题上拉起并行 Worker 时，把这份契约直接丢进你的蜂群编排器提示词或 CI 运行器。

```yaml
swarm_contract:
  topology: parallel_clean_reset_relay
  direct_worker_chat: forbidden # 严禁 Agent 之间互发散文消息

  rule_1_isolated_workers:
    sandbox: one_git_worktree_per_worker
    max_budget_per_leg_usd: 15 # 在 $20 塑性悬崖前重置
    shared_memory_mounts: disabled # 严禁跨棒泄露 ~/.claude 或散文笔记

  rule_2_host_isolated_evaluator:
    runs_on: orchestrator_host_only # Worker 无权修改测试或评分脚本
    required_output: single_numeric_score_plus_pass_fail
    reject_if: [tests_modified, lint_failed, non_deterministic_variance_gt_2pct]

  rule_3_clean_artifact_handoff:
    pass_to_next_generation:
      - winning_source_files_only
      - stateless_numeric_stretch_target # 例如："突破 840 cycles"，零散文暗示
    strip_before_handoff:
      - outgoing_agent_summaries
      - git_commit_history
      - results_tsv_ledgers
      - scratch_sweep_scripts

  rule_4_plateau_referee:
    trigger: two_consecutive_legs_without_structural_improvement
    action: fork_fresh_seed_from_best_artifact_with_new_stretch_target
```

![Figure 5](./images/figure-05.png)
*爱聊天的蜂群会抱团跌入局部最优并污染交接；干净工件接力会抹掉散文、在隔离宿主上评分，并以 8x 到 10x 更快的速度打穿前沿目标。*

---

### 第二幕：基础设施、Harness 与主权推理

只在你的 MacBook 上跑编程 Agent 是新手瓶颈：

- **休眠杀死蜂群**：盖上电脑盖子那一刻，所有 Agent 当场死亡。
- **共享目录撞车**：两个 Agent 待在同一仓库里会互相覆盖文件、抢 `localhost:3000` 端口、搞烂 git 状态。
- **爆炸半径是个人资产**：笔记本上一条失控的 Shell 命令就能摸到你的浏览器 Cookie、SSH 密钥和私人文件。

到了 2026 年 12 月，对严肃操盘手而言有两件事成了不可妥协的底线：把全天候常驻 Agent 搬上隔离云算力（或隔离 git worktree/VM），以及选对多智能体 Harness。

#### 锁定式 VPS 范式

最干净的生产级范式（归功于 [@EXM7777](https://x.com/EXM7777) 的 VPS 架构）是把整张 Agent 办公桌放进一台加固的 Linux VPS：

- **控制平面**：T3 Code 与 Claude Code、Antigravity、Codex 并排运行。
- **私有网络**：严格锁在 Tailscale 内网后面，并通过 T3 MCP 接入 Grok Bot。
- **密钥隔离**：凭据隔离在专属且最小权限的 1Password 保险库中，任何 Agent 都碰不到 root 密钥。

![Figure 6](./images/figure-06.jpg)
*把你全天候常驻的 Agent 办公桌锁在 Tailscale 后面的加固 $15/月 VPS 上，在 1Password 中隔离可撤销令牌，并在赋予 Shell 权限前审计每一个技能。*

#### 每个 Harness 都必守的两条护栏

在拆解当下最值得关注的四款 Harness 之前，先锁死适用于全部四款的两条硬护栏：

- **沙盒与爆炸半径卫生**：给每个并发 Worker 配独立的 git worktree（或专属云 VM），生产凭据放在无通配符令牌的最小权限保险库中，在赋予任何 Harness Shell 权限前用 `cloudflare/security-audit-skill`（89,000 星标）扫一遍你的 Agent 仓库与技能。
- **上下文卫生**：长寿 Harness 线程会静默腐烂（直接记录于 `pingdotgg/t3code#54569`，鸣谢 [@fushi50](https://x.com/fushi50)），因此要冷酷修剪 `AGENTS.md`，用可执行测试替换散文规则，任务一旦切换阶段就立刻开新线程，仅传入代码工件与规格说明。

下面是 2027 年值得运行的四款多智能体 Harness（按排名顺序），每款附精确安装命令与可运行工件。

#### #1 最佳组合：Tern + OMP（`stencil-hq/tern` + `can1357/oh-my-pi`）

这是目前地球上最锋利的操盘手搭档，由同一支团队 **Stencil Labs**（[@stencil_labs](https://x.com/stencil_labs)，[stencil.so](https://stencil.so/)）打造：

- **纯 Rust 原生终端（Tern 1.0，MIT，2026 年 12 月 20 日发布）**：从零构建，零 Electron、零内置 Chromium（保留式 DOM、CSS 引擎、文本塑形以及跨 5 个 GPU 后端的 GPU 渲染器，约 150ms 即可交互）。
- **重启不丢会话的守护进程**：关窗口、退 Tern 甚至重启机器，每个窗格都会精确回到原工作目录与已存回滚日志上，`omp` 对话丝毫不断。
- **通过 QUIC 从任何设备附着**：桌面端（macOS、Linux、Windows）、iPhone/iPad/Android App 以及 WebAssembly/WebGPU 浏览器标签页（`tern web serve`）都能连上同一条实时会话，并带后量子主机验证。

##### 为什么 OMP 与 Tern 是绝配

把 Tern 和 **OMP**（`oh-my-pi`，`can1357/oh-my-pi`，[omp.sh](https://omp.sh/)）配对，你将得到 Pi 家族中速度最快、开销最低的编程 Agent Harness：

- **Tern 内置 73 种命令透镜（command lenses）**：把原始 `git`、`cargo`、`docker`、`kubectl` 和 `terraform` 输出变成结构化表格与 diff，同时在 Shell 旁边原生渲染 Mermaid 图表、TeX 数学公式和实时网页。
- **OMP 原生 YAML 路由**：`~/.omp/agent/models.yml` 负责供应商路由、通配符模型覆盖（`"gpt-6*"`）、Ollama 自动发现、超低 token 开销，以及在 Tern 中的一等原生渲染。

**精确安装步骤：**

```bash
# 1. 在 macOS 或 Linux 安装 Tern 1.0（验证已签名发布清单）
curl -fsSL https://stencil.so/tern.sh | sh

# 2. 安装 OMP（预编译二进制，或通过 brew / bun >= 1.4.4）
curl -fsSL https://omp.sh/install | sh
# 备选：
# brew install can1357/tap/omp
# bun install -g @oh-my-pi/pi-coding-agent

# 3. 通过 ssh 将 Tern 推至云 VPS（绝不使用 sudo）并经 QUIC 提供服务
tern remote setup user@your-vps-ip
# 在 VPS 上运行：
tern remote serve

# 4. 可选：将同一条实时会话暴露给任意支持 WebGPU 的浏览器标签页
tern web serve
```

##### 工件：生产级 `~/.omp/agent/models.yml` 路由配置 + Tern 引导

OMP 会加载 `~/.omp/agent/models.yml`（命名配置档路径为 `~/.omp/profiles/<name>/agent/models.yml`）。保存这套精确结构，即可清爽路由前沿规划模型、高速 OpenRouter 云端 Worker 与本地 Ollama 回退：

```yaml
# ~/.omp/agent/models.yml
providers:
  openrouter:
    baseUrl: https://openrouter.ai/api/v1
    apiKey: OPENROUTER_API_KEY
    api: openai-completions
    models:
      - id: anthropic/claude-opus-5.5
        name: Opus 5.5 Planner
        api: openai-completions
        reasoning: true
        input: [text, image]
        contextWindow: 200000
        maxTokens: 32000
        compat:
          supportsReasoningEffort: true
          openRouterRouting:
            only: [anthropic]
      - id: deepseek/deepseek-v4.1-flash
        name: DeepSeek V4.1 Flash Worker
        api: openai-completions
        reasoning: true
        input: [text]
        contextWindow: 256000
        maxTokens: 16384

  local-ollama:
    baseUrl: http://127.0.0.1:11434/v1
    apiKey: ollama
    api: openai-completions
    discovery:
      type: ollama
      timeoutMs: 10000
    models:
      - id: qwen4-35b-a3b-uncensored
        name: Local Qwen4 35B Uncensored
        api: openai-completions
        reasoning: false
        input: [text]
        cost:
          input: 0
          output: 0
          cacheRead: 0
          cacheWrite: 0
        contextWindow: 128000
        maxTokens: 16384
```

在 Tern 工作区窗格里启动 `omp`，合上笔记本，然后随时从手机或浏览器标签页无缝接回同一条实时追踪流，不掉任何一个进程。

#### #2 Orca 及其机器人（`stablyai/orca`，200,801 星标）

如果说 Tern + OMP 是终极终端原生武器，**Orca**（[github.com/stablyai/orca](https://github.com/stablyai/orca)，MIT）就是完整的可视化多智能体 IDE：

- **自带一切订阅**：在本地机器、SSH 主机、远程 Orca 服务器或按 git worktree 分配的专属云 VM 上驱动你自己的 Claude Code、Codex、OpenCode 或 OMP 订阅。
- **UI 与 CLI 无缝切换**：任何一条实时对话都能在聊天界面和原生终端 CLI 之间自由切换而不丢上下文，在内嵌浏览器里直接审查 UI 变更，并让协调器 Agent 把大任务拆给并行 Worker 工作区。

##### Orca Bots：从 Slack、Linear 与 GitHub 派单

让 Orca 在 2027 年真正致命的是 **Orca Bots**（[orca.dev/bots](https://orca.dev/bots)）：原生打通 **Slack、Linear 与 GitHub 机器人**（外加 Orca 手机 App），直连你的 Agent IDE。

你在 Slack 丢个 bug 或需求、在 Linear 给工单打标，或在 GitHub Issue 下评论。Orca 会拉起一个隔离的 worktree，跑起你的 Claude Code 或 Codex Worker，提一个测好的 PR，只在确实需要人类决策时才在 **Needs you** 下叫你。

**精确安装步骤：**

1. **安装 Orca**：从 [https://orca.dev/download](https://orca.dev/download) 下载 macOS/Windows/Linux 版本（或查看 [https://github.com/stablyai/orca](https://github.com/stablyai/orca)）。
2. **连接仓库与 CLI**：接入本地 git 仓库并登录你现有的 CLI Agent（Claude Code、Codex 或 OMP）。
3. **隔离每个任务**：开启“每任务一个隔离 git worktree”（或为每个 worktree 绑定远程 Orca 服务器 / SSH 主机 / 云 VM，防止笔记本休眠杀进程）。
4. **接入 Bots**：打开 **Settings -> Bots**（文档见 [https://orca.dev/docs/bots](https://orca.dev/docs/bots)，安全指南见 [https://orca.dev/docs/bots/security](https://orca.dev/docs/bots/security)），连接你的 Slack 工作区、Linear 团队与 GitHub 仓库 webhook。
5. **加上手机审批**：安装 Orca 移动 App，任何 `Needs you` 升级项都能在手机上审查并放行。

##### 工件：Orca Bot 派单剧本

把下面三条触发规则钉在团队或个人的 Slack/Linear 工作区里，让每一次 Bot 派单都保持确定且有边界：

```text
ORCA BOT 派单规则（SLACK / LINEAR / GITHUB）

1. 修 BUG 派单（Slack 或 GitHub Issue 评论）：
   "@orca-bot 在隔离 worktree 中复现该问题，先写一条失败的回归测试，修复根因，在本地跑通完整 CI，然后提 Draft PR。仅当涉及数据库迁移或计费逻辑时才升级到 'Needs you'。"

2. LINEAR 工单自动驾驶（标签：orca-ready）：
   触发条件：Issue 移入 Ready 且带有明确验收标准 + 测试命令。
   行为：协调器拆分为 <=3 个并行 Worker worktree -> 合并胜出 diff -> 将 PR 关联回 Linear 工单 -> 等待人工合并。

3. 硬停护栏：
   - 严禁自动合并至 main。
   - 未经 'Needs you' 明确批准，严禁推送密钥或修改 .env* / 认证配置。
   - 任何运行超过 20 分钟且无新增通过测试的 Worker 直接击杀。
```

#### #3 Serein（`serein.pro` / `github.com/codejunkie99/Serein-Bot`）

绝大多数编程 Harness 只活在代码仓库里，而独立创始人真正的工作横跨邮件、Safari 标签页、备忘录、调研、差旅、项目与整台 Mac。

**Serein**（MIT、免费、开源、无需 Serein 账号、零遥测）是一款面向 macOS 14+（Apple Silicon 与 Intel）的个人助理，把你已付费的所有 AI 套餐统一收进一个极快的 Mac 原生控制面。

按下 `⌘E`，用自然语言输入，选定模型与思考深度，Serein 就会把请求路由至 Claude Code、Codex、Cursor Agent、Gemini CLI、OpenCode、Grok、Pi、**Oh My Pi**、Ollama 或 LM Studio。

##### 为什么把活委托给 Serein 很安全

三个工程细节让 Serein 在真实世界委派中格外安全：

- **最多 3 个并发任务**：每个任务都在独立进程与独立权限范围内隔离运行。
- **一键撤销任意一轮**：Serein 会把项目的每一轮状态快照进一个私有 Git ref，点一下就能干净回滚掉某个写坏的 Agent 轮次。
- **明确权限分级**：可选 `Every step`（每步确认）、`Only risky steps`（仅高风险确认）或 `Allow all`（全部允许；即便选全部允许，除非另加规则，Serein 也只会向你明确列出的网站付款），且所有历史、项目与对话严格存放在你 Mac 的 `Library` 目录内。

**精确安装步骤：**

1. **下载 Serein**：从 [https://serein.pro/#download](https://serein.pro/#download) 获取已签名公证的 macOS 14+ 版本（或从 [https://github.com/codejunkie99/Serein-Bot](https://github.com/codejunkie99/Serein-Bot) 源码构建）。
2. **连接 Agent**：启动 Serein，接入你本机已登录的 CLI Agent 或本地运行时（Claude Code、Codex、Cursor、Oh My Pi、Ollama 或 LM Studio）。
3. **设置默认权限**：打开 **Settings -> Permissions**，将默认策略设为 **Only risky steps**（发消息、删文件、花钱或改外部状态前均需询问）。
4. **随时随地派单**：在 Mac 上任意位置按 `⌘E`，最多并发派发 3 个任务，看着每一轮都被干净快照。
5. **通过插件扩展**：需要可重复工作流时，按仓库内的 `docs/PLUGINS-GUIDE.md` 添加自定义技能或工具。

##### 工件：Serein 人机交接检查清单

```yaml
serein_permission_policy:
  default_mode: "Only risky steps"
  max_concurrent_tasks: 3
  rollback_safety: "private_git_ref_snapshot_every_turn"

  run_autonomously:
    - research_across_open_tabs_and_notes
    - draft_email_replies_without_sending
    - local_repo_refactors_with_git_turn_undo
    - local_ollama_or_lm_studio_summarization

  always_require_human_approval:
    - sending_email_slack_or_external_messages
    - any_payment_checkout_or_billing_action
    - deleting_files_or_mutating_production_state
    - password_entry_2fa_and_oauth_consent
```

#### #4 T3 Code（`pingdotgg/t3code`，107,079 星标）+ [@EXM7777](https://x.com/EXM7777) 的锁定式 VPS 栈

**T3 Code**（[github.com/pingdotgg/t3code](https://github.com/pingdotgg/t3code)，MIT，[t3.codes](https://t3.codes/)）是在远程服务器上并排运行多个编程 Agent 最清爽的轻量控制平面：

- **多 Agent 接力**：驱动你自己的 Claude Code、Codex、OpenCode、Grok Build、Antigravity、Kiro、Pi、Muse Code 及任意 ACP Agent 订阅，支持线程中途切换模型，或直接把任务从 Claude 交给 Codex。
- **处处隔离 worktree**：每条线程自带独立 git worktree，单台服务器通过 Tailscale 或 T3 Connect 无缝同步至桌面端、网页端（[app.t3.codes](https://app.t3.codes/)）、iOS 与 Android。

##### 跑在锁定式 VPS 上的 T3 Code

这正是 [@EXM7777](https://x.com/EXM7777) 在 2026 年 12 月 11 日的 VPS 架构中所用的控制平面：一台加固 Linux VPS，T3 Code 驱动 Claude Code + Antigravity + Codex，经 Tailscale 私有远程访问，密钥隔离在最小权限的 1Password 保险库里。

如果你想搭一套出门散步也能在手机上审批的极简远程指挥舱，跑在 $15/月 VPS 上的 T3 Code 是从零到全天候常驻最快的路。

**精确安装步骤：**

```bash
# 1. 在 macOS 安装 T3 Code 桌面端
brew install --cask t3-code

# 2. 或在 Linux VPS 上安装 T3 CLI（同时提供服务端与网页端）
curl -fsSL https://t3.codes/install.sh | sh

# 3. 一次性免安装试用
npx t3@latest
```

将这条 CLI 安装命令与 [@EXM7777](https://x.com/EXM7777) 的 5 步锁定式 VPS 上线清单配对使用：

```text
@EXM7777 的 5 步锁定式 VPS + T3 CODE 清单

[ ] 1. 加固 VPS：
       开通专用 Ubuntu/Debian VPS（如 Hetzner / DigitalOcean）。
       禁用 SSH 密码登录，仅允许 ed25519 密钥，启用 ufw（拒绝 Tailscale 以外全部入站）。

[ ] 2. 私有组网（TAILSCALE / T3 CONNECT）：
       在 VPS、笔记本和手机上安装 Tailscale。
       严格将 t3 绑定到 Tailscale 网卡（严禁把端口暴露在 0.0.0.0）。

[ ] 3. 安装 AGENTS + T3 CODE：
       安装 Claude Code、Codex 以及 curl -fsSL https://t3.codes/install.sh | sh。
       在 T3 Code 内开启“每条线程独立 git worktree”。

[ ] 4. 最小权限 1PASSWORD 保险库（锁定爆炸半径）：
       创建专属 "Agent-VPS" 1Password 保险库，仅放入可撤销的项目令牌。
       绝不在 VPS 上存放个人银行、root AWS 或主 GitHub 管理员密钥。

[ ] 5. 每小时备份 + 上下文腐烂重置：
       设置每小时自动向机外 git push / 加密快照备份。
       每个里程碑开一条新线程，避免长线程上下文腐烂（pingdotgg/t3code#54569）。
```

![Figure 7](./images/figure-07.jpg)
*按工种挑选 Harness：Tern + OMP 追求极致速度与重启不丢的远程会话，Orca 负责 Slack/Linear/GitHub 机器人派单，Serein 管 Mac 全域个人事务，T3 Code 当轻量 VPS 控制平面。*

#### Grok Build：横跨 macOS、Ubuntu 与 Windows 的云 Agent 舰队

2026 年大半时间里，云端编程 Agent 只活在 Linux 上，把 iOS 构建、Windows 桌面应用和遗留 .NET 项目挡在了门外。

2026 年 12 月，**Grok Build** 补上了这道缺口。它的 Cloud Agents 现在跑在覆盖三大操作系统的隔离 VM 上：

- **Ubuntu（默认）**：通用构建、测试与 Linux 服务，并支持嵌套虚拟化，可跑 Android 模拟器、QEMU、Firecracker 与 Kata Containers（[嵌套虚拟化文档](https://docs.grok.com/build/agents-window/cloud-agent/nested-virtualization)）。
- **Windows（12 月 16 日起 Beta）**：每个 Agent 分配一台独立 **Windows Server 2022** VM，用来编译应用、跑测试并用 computer use 操控 Windows 桌面软件（[Windows 文档](https://docs.grok.com/build/agents-window/cloud-agent/windows.md)）。
- **macOS（12 月 17 日起 Beta）**：每个 Agent 分配一台运行 **macOS 26 Tahoe** 的 Apple Silicon VM，预装 **Xcode** 与 **iOS Simulator**，运行模拟器无需 Apple 账号或签名（[Grok Build 新闻](https://grok.com/news/grok-build-adds-mac-vms)）。

直接在 Agents 窗口选择操作系统（Cloud 旁的 OS 按钮默认显示 Ubuntu），或者提交至仓库 `.cursor/environment.json` 中，写入 `"platform": "ubuntu"`、`"windows"` 或 `"macos"`。

##### 每台 Grok Build VM 交付什么

每个目标 OS 都会交回经验证的工件，而不是盲猜：

- **macOS VM**：构建你的应用，在 iOS Simulator 中测试改动，并在 Pull Request 里附上截图与录屏。
- **Windows VM**：覆盖过去必须在桌上另摆一台 Windows PC 才能做的桌面软件与遗留 .NET 开发。

##### 为什么多 OS 云 VM 改写了操盘手的职责

真正的解锁在于**跨平台并行**。

从手机、Slack 线程或 Linear Issue 发一条提示词给 Grok Build Project，就能拉起一支跨操作系统舰队并行干活：

- **原生系统验证**：测试跑在真实目标 OS 上，GUI 与桌面工作流由 computer use 驱动。
- **合上笔记本也出独立 PR**：跨平台构建各自以干净的独立 Pull Request 落地。
- **新的硬件账本**：你不再需要为了编个 iOS App 专门买台 Mac，因为 Agent 可以按任务租用一台。

##### 云 VM 的坦诚边界

这些云机器是为“有始有终”的编程任务打造的，不是拿来当你的 24/7 家庭服务器。

当你的 Agent 需要持久状态、本地服务或全天候访问你自己的文件时，你依然需要自己的实体盒子……这就是 Mac mini、开发主机与 Omarchy 的主场。

#### Mac mini 与专用开发主机

全天候常驻的家用盒子从未退场，只是换了份新工作。

今年 12 月 X 上的操盘手们纷纷收敛到了同一套本地拓扑：

- **Mac mini 范式**：一台 24/7 开机的 **Mac mini** 当常驻 Agent 服务器，从笔记本或手机经 **Tailscale** 远程接入。
- **现实瓶颈**：12 月 11 日有位构建者说得很直白——他用一台 Mac mini 24/7 后台跑 Grok Bot，同时挂着 T3 跑 Claude 与 Codex，直到这台 mini 撞上内存和存储上限（[@zilvestro](https://x.com/zilvestro/status/2131433788085305443)）。
- **何时升级**：一旦 Agent 撑爆了 mini，就升级到更大内存的专用 Linux 开发主机，把本地模型直接跑在宿主机上，让云 VM 负责吸收突发负载和特定 OS 构建。

#### Omarchy Linux：面向开发主机的 Agentic 操作系统

这就是 **Omarchy**（DHH 打造的强观点 Arch + Hyprland Linux 发行版）的舞台，我预计 2027 年会有大批 Agent 构建者迁过来：

- **从开机就为 Agent 而生**：Omarchy 官网称其为“DHH 打造的美丽、有趣且 Agentic 的 Linux”以及“智能体时代的可塑操作系统”（[omarchy.org](https://omarchy.org/)），在 GitHub 上拥有 **48,844 星标**（`omacom/omarchy`，MIT）。
- **系统级技能**：首次开机就会邀请你设置默认 Agent，并内置技能让 Agent 理解、修复乃至塑形整个 OS，包括直接从 crash dump 诊断应用崩溃。
- **极速且键盘优先**：默认平铺式窗口，在高速硬件上最快 **2.51 秒**即可完成安装（4.6 纪录）；如果想先试水，也可以在 Mac 或 Windows 的虚拟机里跑。

##### Omarchy 在 2026 年末为 Agent 交付了什么

2026 年末的几个版本彻底明确了 Agent 路线：

- **4.5 "Quattro RS"（11 月 5 日）**：Agents 面板从 6 个扩至 **23 个 Agent 与供应商**，完整集成 Grok，并提供面向 M1、M2、M3 与 Neo MacBook 的原生安装器。
- **4.6（12 月，12 月 10 日发布 4.6.1 补丁）**：为你的 Agent 提供本地模型。Agents 面板（`Super + Ctrl + X`）会列出适配你当前硬件的开源模型，并当场一键安装推荐项。
- **本地模型共享**：一个 Tailscale 按钮即可将某台高配主机的本地模型共享给同一 tailnet 上的所有其他 Omarchy 机器。

2027 年的本地架构非常清爽：用一台 Omarchy 开发主机或 Mac mini 作为全天候底座，经 tailnet 路由本地模型，再用 Grok Build 的多 OS 云 VM 扛住突发任务与原生 Mac/Windows 构建。

![Figure 8](./images/figure-08.jpg)
*按工作拆分算力：全天候 Mac mini 或 Omarchy 4.6 开发主机经 Tailscale 承载本地状态与模型，外加 Grok Build 的 Ubuntu、Windows 与 macOS VM 并发产出跨平台 PR。*

---

#### 第 5 部分：掌控你的推理与权重（推理工程、Pirate Face、本地、免审查与微调模型）

如果蜂群里的每一步都砸向默认下拉菜单里的前沿 API，你一个下午就会烧穿 $200/月的额度上限，还会撞上悄无声息的供应商能力倒退，以及在正当安全/红队任务上触发毫无意义的拒答。

2027 年，严肃的操盘手把推理当成供应链来管理，并把技术栈拆成三条车道：

1. **Tier 1（前沿规划师，占 10% token）**：Claude Opus 5.5、GPT-6.3 Astra 或 Gemini 4 Neon，严格限定用于架构设计、疑难根因排查与最终对抗性审查。
2. **Tier 2（高吞吐廉价云端 Worker，占 50% token）**：DeepSeek V4.1 Flash 或微调专精模型，用于并行实现腿、测试生成与结构化重构。
3. **Tier 3（本地、免审查与永久权重，占 40% token）**：边际成本为 $0 的本地模型，通过 `vllm`（99K 星标）、`sglang`（40K 星标）、`llama.cpp`（140K 星标）或 `ollama`（191K 星标）跑在自有 GPU 或 Apple Silicon 上。

算一笔跑 10 个 Worker、每周迭代 100 轮的真实美元账：

- **全前沿基线**：100% 步骤走前沿模型，每周大约烧掉 **$400 到 $800** 的未缓存 token。
- **三层 + KV-cache 路由**：固化静态系统前缀提升 KV-cache 命中（绝不要把动态时间戳写在系统提示词开头），把 80% 的 Worker 步骤路由到 DeepSeek V4.1 Flash 与本地/微调车道，同样甚至更高通过率下账单直降 **75% 到 90%**。

##### 微调与免审查本地多媒体

微调与本地多媒体的性价比刚刚越过了一条巨大门槛：

- **TinkerBench 蒸馏**：**Thinking Machines（[@thinkymachines](https://x.com/thinkymachines)）** 在 **TinkerBench** 上证明，让 Agent 微调更小的模型可以把任务表现提升 **+28%**，同时运行成本仅为前沿模型的 **~1%**。
- **本地 LoRA/QLoRA 训练**：`unslothai/unsloth`（84,848 星标）支持跨 GGUF、MLX、Qwen4、DeepSeek-V4.1、Gemma 4 与 FLUX 的极速本地微调。
- **免审查本地多媒体**：`Comfy-Org/ComfyUI`（152,273 星标）无头运行本地 FLUX 图像权重与 LTX-2.5 视频权重，零云端安全滤镜封锁，也无按次渲染 API 税。

![Figure 9](./images/figure-09.jpg)
*本地多媒体管线：在 ComfyUI 内以零边际成本运行免审查 FLUX 图像权重与 LTX-2.5 视频生成。*

##### 永久开源权重：Pirate Face、OpenFace 与 drforbin.ai

这是几乎没人会提前搭建、直到某个模型中心删库或设限才追悔莫及的主权备份层：

- **Pirate Face（[https://pirateface.co/](https://pirateface.co/)，[@thepirateface](https://x.com/thepirateface)）**：口号 *"Turn AI into torrents that live forever."*——将开源、免审查/消融（abliterated）、GGUF 与 MLX 模型永久保存为磁力链接，并提供每周可下载的 **Magnet Index**（包含 `deepseek-ai/DeepSeek-V4.1-Flash-1214`、`MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored` 以及 `AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF`），即便中心仓库被下架，你的本地索引也能永远解析到做种节点。
- **OpenFace（[https://openface.co/](https://openface.co/)）**：MIT 协议、零中心存储的永久归档，基于 BitTorrent v2、HTTP WebSeeds 与即插即用的 `HF_ENDPOINT` 镜像，可把经 SHA-256 校验的权重直接拉入 Hugging Face 缓存，或与 Pirate Face、Ollama、LM Studio、ComfyUI 交叉做种（cross-seed）而不占额外磁盘空间。
- **[drforbin.ai](https://drforbin.ai/)**：面向前沿开源权重的公开 BitTorrent 磁力索引，与官方模型卡逐字节校验一致，收录了 DeepSeek-V4.1-Flash FP8/FP4 量化版（510.31 GB）、GLM-5.3、LTX-2.5 以及 Mistral 5 "NemoChonk" 等裸磁力资源。

##### 经验证的本地、永久与免审查一键拉起

三条命令即可串起整套本地权重管线，无需盲猜显存上限：

- **先量体裁衣（`llmfit`）**：用 `AlexsJones/llmfit`（41.8K 星标）检测你的精确 VRAM/RAM，再也不浪费一小时下个一跑就 OOM 的量化模型。
- **拉取并交叉做种**：通过 OpenFace / Pirate Face 获取经 SHA-256 校验的权重，用 `ollama` 或 `vllm` 本地推理。
- **手术式去拒答**：用 `p-e-w/heretic`（49K 星标，在 Gemma 4 和 Qwen 上被评为最精准的手术式消融工具）处理任意稠密或 MoE 模型。

```bash
# 1. 用 llmfit 检查哪些模型适配你当前的精确 GPU/RAM
brew install AlexsJones/llmfit/llmfit
# linux 替代方案: curl -fsSL https://llmfit.axjns.dev/install.sh | sh
llmfit

# 2. 通过 openface 拉取经 sha-256 校验的永久权重（并与 pirateface/ollama 交叉做种）
pip install openface-ai
openface pull --hf-cache Qwen/Qwen3-0.6B-FP8 --seed
openface cross-seed --auto --daemon

# 3. 从 https://pirateface.co/ 或 https://drforbin.ai/ 获取磁力链接做主权 GGUF/MLX 存储

# 4. 用 heretic 对任意本地模型执行手术式去拒答（需 python 3.10+ & pytorch 2.6+）
pip install -U heretic-llm
heretic Qwen/Qwen3-4B-Instruct-2507
```

![Figure 10](./images/figure-10.jpg)
*固化静态系统前缀实现 >80% KV-cache 命中率，并用 TinkerBench LoRA 蒸馏重复 Worker 循环，将周度蜂群账单砍掉 75% 至 90%。*

##### 工件：三层模型路由矩阵 + 前缀缓存检查清单

```yaml
inference_routing_policy:
  tier_1_frontier_planner:
    share_of_tokens: "10%"
    models: [claude-opus-5.5, gpt-6.3-astra, gemini-4-neon]
    jobs: [architecture_design, hard_root_cause_debug, final_pr_audit]

  tier_2_cloud_swarm_workers:
    share_of_tokens: "50%"
    models: [deepseek-v4.1-flash, tinkerbench_distilled_specialists]
    jobs: [parallel_worktree_legs, property_test_generation, bulk_refactors]

  tier_3_local_sovereign_weights:
    share_of_tokens: "40%"
    runtime: [ollama, llama.cpp, vllm, sglang]
    sources: [pirateface.co, openface.co, drforbin.ai]
    models: [qwen4-35b-a3b-uncensored, gemma-4-12b-heretic, deepseek-v4.1-flash-uncensored]
    jobs: [private_repo_indexing, red_team_security_checks, offline_drafting, comfyui_media]

  prefix_cache_checklist:
    - keep_system_prompt_and_tool_schemas_byte_identical_across_turns
    - move_timestamps_and_dynamic_git_status_to_the_user_message_tail
    - cap_output_drift_with_json_schema_or_grammar_decoding
    - log_cache_hit_ratio_every_swarm_run_target_gt_80pct
```

![Figure 11](./images/figure-11.jpg)
*掌控你的利润率与权重：将 90% 的蜂群 token 路由至廉价云与本地车道，稳住 KV-cache 前缀，并通过永久磁力索引备份开源权重。*

---

### 第三幕：指挥、控制与全天候自治

指望一个巨大的推理模型同时搞定实时语音或实时屏幕共享，违背了双方的物理规律：

- **推理模型会停顿**：3 到 15 秒的思考会直接毁掉一场实时通话——超过 300ms 就会让人觉得卡顿。
- **打字锁死了带宽**：键盘把你限制在每分钟 60 词，而散步说话轻松达到每分钟 150+ 词。

#### 双层解耦架构

2027 架构把系统拆成两个专业层（由 **Thinking Machines** 的实时多模态交互模型、**Soniox Omnio** 以及 [@tommaxxing](https://x.com/tommaxxing) 和 [@implabinash](https://x.com/implabinash) 推广的前后端分离范式所倡导）：

1. **交互层（手与声音，延迟 <300ms）**：负责全双工语音、打断插话（barge-in）、实时视频/屏幕解析、澄清追问与即时状态汇报，绝不亲自去写 400 行数据库迁移。
2. **决策层（大脑，后台异步）**：接收交互层发来的干净结构化 JSON 工单，异步执行深度推理、多 worktree 蜂群与验证门禁 PR。

#### 用 GPT-Live-1.2 作为交互层

我当前的交互层是 **OpenAI 的 GPT-Live-1.2**（[openai.com/index/introducing-gpt-live-1-2/](https://openai.com/index/introducing-gpt-live-1-2/)）：

- **多模态覆盖**：原生全双工音频加实时视频与屏幕共享，支持 **41 种音色**与 **11 种语言**。
- **定价**：API 实时音频 **$0.05/分钟（$3/小时）**（比 Gemini Live Duplex 1 的 $0.09/分钟便宜 44%），带实时视频为 **$0.07/分钟（$4.20/小时）**，另有面向轻量场景的 GPT-Live-1.2 Quip。
- **户外调优笔记（鸣谢 [@DatumFoundryAI](https://x.com/DatumFoundryAI)）**：出门部署前务必调高打断检测（VAD）阈值，免得风声或街噪把 Agent 说一半的话截断。
- **开源桥接**：将 GPT-Live-1.2 或 Soniox Omnio 搭配 `pipecat-ai/pipecat`（18,006 星标）、`livekit/agents`（15,933 星标）或 `walidboulanouar/freefall`（37,346 星标），即可用代码搭起自己的语音转蜂群桥梁。

#### Skydive：全新的人机交互层

2026 年 12 月 14 日，OpenAI 发布了 **Skydive**——这是交互界面本身正在跨出聊天框的最明确信号。

OpenAI 称其为“把话语变成行动的电脑新界面”（[openai.com/index/meet-skydive](https://openai.com/index/meet-skydive/)）。真正的范式转移在于它“看”的方式：

- **连续视频取代逐帧截图**：旧式 computer use 遵循“截图—思考—点击—再截图”的循环；Skydive 直接流式接收**整个桌面的实时视频流**，模型在执行动作的同时能持续看见屏幕变化。
- **流式语音控制**：你的口头指令直达模型，你还没把后半句说完，它往往已经开始迈出第一步了。

##### Skydive 会在你的屏幕上“开口回应”

Skydive 不只是在后台闷头乱点：

- **实时视觉叠加**：直接画在你的屏幕上，圈出你该点的那个精确按钮，或在协作时标注应用界面（比如教你用修图软件的图层蒙版）。
- **实测速度**：OpenAI 测得其响应速度在 Default 档位比同模型旧版 computer use **快 17 倍**，在 Fastest 档位**快 26 倍**，在接近准确率下将 OSWorld 2.1 单任务耗时从 **11 分钟砍到了约 2 分钟**。
- **即时人工接管**：你可以看着它干活、中途改向、动一下鼠标直接接管，或连按两次 Esc 停止；敏感操作会自动暂停等待审查。

##### 开源 Skydive 浪潮

开源复刻在 24 小时内就涌现了，部分原因在于首发门槛受限（首发仅限 Mac 上的 ChatGPT Pro 与 Business Premium，每周 5～25 小时额度；Windows 于 12 月 18 日上线，并在 1 月 2 日前向 Plus 用户每周开放 1 小时免费试用）。

两个起飞的开源替代品：

- **`walidboulanouar/freefall`**（MIT，当前 **37,631 星标**）：兼容任意模型的 macOS 语音与屏幕 Agent，默认走后台模式而非抢你的鼠标，并附带 MCP 服务器供 Claude Code、Codex 或 Cursor 直接操控屏幕。
- **`saadkamal/opensky`**（MIT，**6,875 星标**）：覆盖 macOS、Windows 与 Linux 的语音/文本桌面控制，支持 ChatGPT 或 Gemini Live，也可用 Ollama + Whisper 全离线运行（含使用 `grim` 截图的 Omarchy 路线）。
- **坦诚的延迟差距**：独立测时发现 Skydive 对屏幕变化的反应约 **500ms**，而开源路线（本地小模型或视频输入限 1 fps 的 Gemini Live）则超过 **1 秒**。

![Figure 12](./images/figure-12.jpg)
*连续桌面视频控制把交互从“往框里打字”翻转为“直接说出结果”，而 Freefall 与 OpenSky 等开源复刻则把 MCP 屏幕控制带给了任意模型。*

##### Skydive 在你 2027 栈里的位置

把 Skydive 式的语音与屏幕控制严格当成**交互层**：开口说出想要的结果，让它去驱动那些没有 API 的 GUI 应用，同时把重型推理和验证门禁继续留在后台蜂群里。

##### 工件：前后端分离 YAML + 语音转蜂群工单提示词

用这份分离配置接入你的语音 Agent，散步 10 分钟回来，你收到的不是一堆杂乱的语音转写稿，而是已经通过验证的 Draft PR。

```yaml
voice_swarm_architecture:
  interaction_layer:
    model: gpt-live-1.2
    mode: full_duplex_audio_plus_screen
    latency_budget_ms: 300
    vad_barge_in_threshold: 0.65 # 针对户外步行噪音调优
    transport: livekit_agents # 或 pipecat
    allowed_actions:
      - ask_one_clarifying_question_if_ambiguous
      - read_concise_status_from_decision_inbox
      - emit_structured_swarm_ticket_json
    forbidden_actions:
      - direct_shell_execution
      - editing_repo_files_synchronously

  decision_layer:
    dispatcher: tern_plus_omp # 或 orca_bots
    mode: async_background_worktrees
    input_contract: swarm_ticket_json
    verification: proof_gate_required_before_notification
```

把这段精确的系统指令喂给你的交互模型，让每一条语音指令都编译成可运行的后台工单：

```text
你是我的实时语音幕僚长。口头回复控制在 2 句话以内。
绝不要在对话内直接尝试深度编程或长篇调研。
每当我描述一个任务、bug 或点子时，提取如下严格 JSON 工单：
{
  "title": "简短动作标题",
  "repo_or_workspace": "目标仓库",
  "delusional_target": "可衡量的 10x 或具体结果目标",
  "acceptance_tests": ["精确命令或可验证检查项"],
  "risk_tier": "tier_0_auto | tier_1_notify | tier_2_decision_inbox"
}
仅用 1 句话复述标题和风险等级请求确认，随后异步派发给决策层。
```

---

#### 第 7 部分：全天候常驻而不失控（持久模式与决策收件箱）

一旦你的 Agent 在云端 24/7 跑起来，你就会遇上自治运维的终极 Boss：

- **没有持久化**：Agent 每 5 分钟醒来一次就彻底失忆，把昨天的错重犯一遍。
- **没有结构化权限**：常驻 Agent 要么用 100 条毫无意义的“是/否”弹窗炸爆你的手机，要么悄悄干出一件不可逆的蠢事（给客户发错邮件、把损坏的迁移推上生产，或在 API 重试里烧光 $500）。

2026 年 12 月给了我们补齐这两半拼图的两个缺失原语。

##### 1. 持久化执行 + 三层记忆卫生

两款工具开箱即用解决长周期连续性：

- **GPT-6.3 Astra Persistent Mode**（Codex 中的 `/persistent` 或 `∞`，鸣谢 [@ArchiveExplorer](https://x.com/ArchiveExplorer)）：让 Agent 跨越数小时工程周期保持存活。
- **`thedotmack/claude-mem`**（123,662 GitHub 星标）：为 Claude Code 与本地 Harness 提供结构化跨会话持久化。

关键在于**三层记忆卫生**，确保持久化绝不会沦为上下文污染：

- **Layer 1（瞬态草稿纸）**：当前轮推理与原始日志，在每次分腿重置时冷酷清空（Paradigm 的干净工件规则）。
- **Layer 2（经验证项目状态）**：可执行测试、schema 文件、`docs/VOCAB.md` 与 git 提交（唯一允许在蜂群 Worker 之间传递的真相）。
- **Layer 3（耐久操盘手记忆）**：简短且带日期的偏好、硬权限边界与历史复盘（保持精炼并每周审计一次）。

![Figure 13](./images/figure-13.jpg)
*三层记忆卫生：每次阶段重置清空瞬态草稿纸，把项目真相留在 git 与可执行测试里，并每周审计一次耐久操盘手记忆。*

##### 2. 决策收件箱（Brian Armstrong + [@gokulr](https://x.com/gokulr)）

我用过最干净的人机协作模式是**决策收件箱（Decision Inbox）**（仿照 Coinbase CEO **Brian Armstrong** 的操盘手配置）。

你不再同时泡在十个 Slack 线程和一堆 Agent 终端里，而是让每一个常驻主管 Agent 都向**同一条按优先级排序的队列**投递：

- **自包含决策卡**：每一项都附带截图、短视频演示、diff 和推荐决策。
- **几分钟清完**：通过语音指令或键盘快捷键批复、驳回或延后整条队列。

##### 对收件箱排序，绝不要按时间顺序清理

在多智能体系统中，**你的上下文切换成本才是真正的瓶颈**（[@gokulr](https://x.com/gokulr) 把这一点点得很透）。

绝不要按先后顺序审审批：

- **按杠杆率排序**：每张决策卡按 `priority_score = blocked_agents_count * urgency_weight * blast_radius_weight` 排序。
- **批处理人类决策**：每天固定两个 15 分钟窗口集中清掉排最前的卡片，其余低于 Tier 2 的全部带回滚保障自动放行。

![Figure 14](./images/figure-14.jpg)
*按“受阻 Worker 数 × 紧迫权重 × 爆炸半径”排列审批，每天只花 30 分钟拍板 Tier-2 决策，零时间浪费在给 Tier-0/Tier-1 当保姆上。*

##### 工件：三层 `permissions.yaml` + Coinbase 风格决策卡模板

把 `permissions.yaml` 放在你操盘手工作区根目录，让每一套 Harness（Tern + OMP、Orca Bots、Serein、T3 Code）都执行完全相同的爆炸半径法则：

```yaml
permissions:
  tier_0_auto_run:
    description: "只读或严格隔离的 worktree 操作；零打扰。"
    actions:
      - read_files_and_search_code
      - run_unit_integration_and_property_tests
      - create_and_delete_local_git_worktrees
      - run_local_ollama_or_vllm_inference
      - run_cloudflare_security_audit_skill

  tier_1_reversible_notify:
    description: "可逆变更；执行并记入每日摘要。"
    actions:
      - open_draft_pull_request_with_passing_ci
      - create_gmail_or_slack_draft_without_sending
      - update_linear_issue_status_and_attach_benchmark_proof
      - snapshot_and_backup_vps_state

  tier_2_decision_inbox_hard_stop:
    description: "不可逆或对外可见动作；暂停并生成决策卡。"
    actions:
      - merge_to_main_or_deploy_to_production
      - send_any_email_tweet_slack_or_customer_message
      - spend_money_buy_domain_or_start_paid_gpu_instance
      - rotate_secrets_modify_auth_or_delete_persistent_data
```

要求每一次 Tier 2 暂停都按如下精确格式生成决策卡，让你在 15 秒内就能拍板批准或驳回：

```markdown
## DECISION CARD [PRIORITY: SCORE 92 | BLOCKS: 4 WORKERS]
- **Action requested:** 合并 PR #418（用零拷贝环形缓冲区替换 webhook 队列）
- **Risk tier:** Tier 2（生产部署）
- **Reversibility:** 通过上一版容器 digest 一键回滚
- **Proof attached:**
  - Tests: `cargo test --all`（148 通过，0 失败，新鲜运行 11:42 IST）
  - Benchmark: p99 延迟 310ms -> 24ms（-92.2%）
  - Security: `security-audit-skill` 0 严重 / 0 高危发现
  - Visual/demo: `artifacts/pr-418-demo.mp4`
- **Recommended call:** APPROVE
- **One-key response:** `[A] 批准` | `[R] 驳回并说明原因` | `[D] 延后至 18:00`
```

![Figure 15](./images/figure-15.jpg)
*以每分钟 150 词的速度对亚 300ms 语音层说话，让持久化云蜂群在后台异步奔跑，每天只在两个时段处理排序后的 Tier-2 决策卡。*

---

### 2027 独立操盘手的日常节奏

当全部七部分接通后，你的一天不再像“和 AI 聊天”，而更像是在操盘一张交易台：

1. **早上（15 分钟）**：打开决策收件箱，清掉排最前的 Tier 2 卡片（批准已测 PR、发出草拟好的外联消息、砍掉停滞实验），每张卡都已自带新鲜证明。
2. **午间散步（10 分钟）**：对着 GPT-Live-1.2 语音层说话，用 `docs/VOCAB.md` 里的精确术语说出三个野心勃勃的目标，让交互模型编译出结构化 JSON 工单，并派发到 VPS 上隔离的 Tern + OMP 或 Orca worktree 中。
3. **下午（人类深度工作）**：零时间耗在盯终端上；蜂群在 $20 塑性悬崖以下跑着干净工件接力，在宿主隔离的评估器上计分，80%+ 的 token 走 DeepSeek V4.1 Flash 和从 Pirate Face / OpenFace 备份的本地权重。
4. **晚上（10 分钟）**：清掉第二个决策收件箱窗口，合并胜出 diff，让持久模式通宵跑完回归扫描与安全审计。

一个人。零聊天框陪护。每一次合并都有铁证。

### 15 分钟捷径

别花一个月从零搭全部七部分。

把下面这段总引导提示词直接贴进你主工作区仓库里的编程 Agent，让它审计你的环境并在一次运行中生成第 1～7 部分的起步文件：

```text
请担任我的 2027 AI Agent 系统架构师。审计当前仓库与我的本地环境，然后一次性引导生成完整的 7 层操盘手技术栈起步文件（暂不修改生产代码）：

1. 验证门禁（Part 1）：检查我的测试、类型检查与 lint 命令。创建一个单一确定性的 ./scripts/proof-gate.sh 脚本（任一静态、单元或属性检查失败即返回非零退出码），并打印精确的 npx skills add backnotprop/pstack 安装命令。
2. 领域词表（Part 2）：严格贴合本仓库领域生成一份 40 词起步版 docs/VOCAB.md（<120 行），禁用空洞热词。
3. 蜂群契约（Part 3）：编写 .agents/swarm-contract.yaml，强制隔离 git worktree、单腿 $15 重置上限、零 Worker 间聊天以及仅限干净工件交接。
4. Harness 配置（Part 4）：生成一份清爽的 ~/.omp/agent/models.yml 模板（如已存在勿覆盖，改存为 .agents/models.example.yml），包含 Tier 1 规划师、Tier 2 DeepSeek V4.1 Flash Worker 与 Tier 3 本地 Ollama 自动发现。
5. 推理与权重（Part 5）：检查我的硬件规格，输出针对本项目的精确 llmfit、openface 与前缀缓存审计建议。
6. 语音工单 Schema（Part 6）：创建 .agents/voice-ticket.schema.json，供亚 300ms 交互模型干净派发异步后台任务。
7. 决策收件箱（Part 7）：创建 .agents/permissions.yaml，包含 Tier 0 自动执行、Tier 1 可逆通知与 Tier 2 决策收件箱硬停规则，以及决策卡 Markdown 模板。

最后，全新运行 ./scripts/proof-gate.sh，向我展示精确的通过/失败输出，以及我当前配置中剩下的 3 个最高杠杆缺口。
```

![Figure 16](./images/figure-16.jpg)
*一次引导运行，15 分钟内自动生成验证门禁、`docs/VOCAB.md`、蜂群契约、OMP 模型配置、语音工单 schema 与 `permissions.yaml`。*

### 太长不看（TL;DR）

- **拉高上限，强制举证**：妄想式提示 + 并行狂烧 + 可执行测试（[@poteto](https://x.com/poteto)、[@ziwenxu_](https://x.com/ziwenxu_)、`backnotprop/pstack`）每一次都能碾压胆怯式提问。
- **升级你的词表**：`docs/VOCAB.md` 里的一个精确行话胜过三段含糊废话。
- **会闭嘴的蜂群才胜过单兵**：Paradigm 2026 年 12 月数据证明单会话存在 $20 塑性悬崖、散文交接会把突破率从 27.8% 毒死到 0.0%；零直接聊天的干净工件接力 14/14 全胜，提速 8x 到 10x。
- **搬离笔记本**：运行 **Tern + OMP**（#1，纯 Rust 极速、重启不丢 QUIC 守护进程与 `~/.omp/agent/models.yml` 路由）、**Orca + Bots**（#2，Slack/Linear/GitHub PR 派单）、**Serein**（#3，带 git-ref 单轮撤销的 Mac 全域个人事务助理）或跑在 [@EXM7777](https://x.com/EXM7777) 锁定式 VPS + Tailscale + 受限 1Password 栈上的 **T3 Code**（#4），配以 Omarchy 4.6 开发主机与 Grok Build 多系统云 VM。
- **掌控推理与权重**：把 90% 蜂群 token 路由至廉价云与本地/微调车道（TinkerBench +28%，成本约前沿的 1%），稳住 KV-cache 前缀，并用 **Pirate Face**（[pirateface.co](https://pirateface.co/)）、**OpenFace**（[openface.co](https://openface.co/)）与 **[drforbin.ai](https://drforbin.ai/)** 永久备份开源权重。
- **语音与推理解耦，门控不可逆风险**：用 GPT-Live-1.2（<300ms 的手与声）和 Skydive 式桌面控制接入异步持久蜂群，每天两次集中清理排序后的 Tier 2 **决策收件箱**卡片。

![Figure 17](./images/figure-17.jpg)
*2027 年 Top 1% AI Agent 技术栈速查表：一页浓缩全部 10 层结构、精确配置、基准数据与第一步行动。*

现在就从文首那个 60 秒提示词开始，今天先接好一道验证门禁……整套技术栈的其他部分，只有在 Agent 没法对你撒谎的那一刻才真正开始运转。

---

## 第三部分：评论区总结内容

> **原帖链接**：https://x.com/Av1dlive/status/2135050853451178475
> **作者**：Avid（`@Av1dlive`）
> **采样说明**：采集「相关（Relevance）」视图 17 条（因评论数 < 20 跳过「最近」视图），去重后共 **17 条**（未触达 100 条上限）。
> **时间跨度（UTC）**：`2026-12-21T16:36:18Z` → `2026-12-22T04:58:07Z`

### 总体概览与情绪分布

精确分类统计（总计 17 条，未发现明显垃圾引流）：

- **原作者回复**：3 条（17.6%）
- **实质人类讨论**：12 条（70.6%）
- **简短互动 / 惊叹**：1 条（5.9%）
- **AI Bot / 工具召唤指令**：1 条（5.9%，`@bot`: 1）
- **疑似垃圾引流 / 广告（已剔除）**：0 条

```mermaid
flowchart LR
  Total["总计去重评论 (17条)"] --> Human["实质人类讨论 (12条 · 70.6%)"]
  Total --> Author["原作者回复 (3条 · 17.6%)"]
  Total --> Short["简短互动 (1条 · 5.9%)"]
  Total --> Bot["AI Bot 召唤 (1条 · 5.9%)"]
```

**一句话核心结论**：评论区呈现极高热度与一致好评，作者 `@Av1dlive` 亲自下场点题“2027 是 Swarm（蜂群）之年”；读者则对“7 层全栈配置”的复杂度发出调侃，并有实战派分享了“通过共享文件夹交接工件”的土法实践。

### 原作者官方补充

- `@Av1dlive`（[原评](https://x.com/Av1dlive/status/2135053437427654807)，♥1）：明确点出全篇核心判断——`2027 is the year of swarms`（2027 年是智能体蜂群之年）。
- `@Av1dlive`（[原评 1](https://x.com/Av1dlive/status/2135052493700915256) · [原评 2](https://x.com/Av1dlive/status/2135052361718706527)）：感谢读者反馈，期待看到构建者们用这套栈做出的成果。

### 核心讨论主题归类

#### 1. 对“7 层全栈”信息密度的调侃与赞叹
- `@haonguyen6868`（[原评](https://x.com/haonguyen6868/status/2135238430334308489)，配图）与 `@JMkernt`（[原评](https://x.com/JMkernt/status/2135196159354503577)）先后打趣“早饭前就要搭好 7 层架构？（7 layers before breakfast?）”，侧面反映文章工程密度极高、落地门槛不低。

#### 2. 多 Agent 工件交接的真实实践
- `@tovakabuilds`（[原评](https://x.com/tovakabuilds/status/2135080604677115985)，♥1）分享自己的土办法：“我的 Agent 们现在就是把活儿彼此交接，顺便在同一个共享文件夹里留笔记。”（*呼应文中第 3 部分：注意警惕非代码散文笔记造成的上下文污染！*）

#### 3. 对 “2027 蜂群范式” 的一致看好与致谢
- `@rohit4verse`（[原评](https://x.com/rohit4verse/status/2135052570779590847)，♥2）、`@RuuOnChain`（[原评](https://x.com/RuuOnChain/status/2135051999473443216)）、`@nglprz`、`@neil_xbt`、`@starmexxx`、`@leopardracer`、`@beamnxw`、`@undefinedKi` 等多位构建者均给予高度评价，认为内容极具参考价值。
- `@TanayVasishtha`（[原评](https://x.com/TanayVasishtha/status/2135051956108644647)，♥1）笑称“这个账号就是我的量化研究员（quant）”。

#### 4. 工具召唤与行动提取
- `@ymalek` 调用 `@bot` 要求整理文章并提炼自己具体需要执行的行动步骤，说明读者迫切需要把长文压缩成可执行清单。

### 实操建议 / 共识提炼

1. **不必“早饭前强上 7 层”**：先落地成本最低、ROI 最高的第 1–3 层（确定性验证门禁 + `docs/VOCAB.md` + 干净工件接力），再按需迁往 VPS、分层推理与语音控制。
2. **警惕“共享文件夹留笔记”的隐蔽陷阱**：对应文中引用的 Paradigm 实证数据，跨轮次传递散文总结/笔记会严重污染新会话的探索方向，应尽量只传**验证通过的代码工件 + 数值目标**。
