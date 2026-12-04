# Gemini 4 Neon 实战全课程：8 步用 Google 最强模型组建 AI Agent 团队（概要总结 · 全文翻译 · 评论洞察）

> **英文原标题**：Gemini 4 Neon: Build an AI Agent team with the best Google model in 8 Steps ( Full-course )  
> **作者**：Movez (`@0xMovez`)  
> **发布时间**：2026-11-25（*注：原文中嵌有 11-18 至 11-25 多条参考推文*）  
> **原文链接**：https://x.com/0xMovez/status/2125577359269019791  
> **配套本地文件**：[英文原稿](./gemini-4-neon-build-an-ai-agent-team-in-8-steps.md) ｜ [独立评论区报告](./comments-summary.md)

![Cover](./images/cover.jpg)

---

## 第一部分：整篇文章概要总结

### 1.1 一句话定位

这篇信息密度极高的实战全课程直指一个被 99% 用户忽略的真相：**Gemini 4 Neon 并不是设计来单打独斗的聊天机器人，而是专为“团队总指挥（Orchestrator）”打造的模型**——同一套权重，单跑在 SWE-sweep 上仅拿 **12.8%**，放进多 Agent 团队 Harness 里直接飙升至 **39.0%**（整整 3 倍）。文章用 **8 个可一晚上配完的实操步骤 + 9 套即拷即用 Prompt + 真实成本账单**，手把手教你把 Neon 组装成完整的 AI 研发与动效制作团队。

---

### 1.2 核心观点

1. **提示词工程已经演进为“团队排兵布阵（Staffing）”**：用好 Neon 不再是抠一句绝妙的 prompt，而是写好一份组织架构图——**让 Neon 做决策、让 Hydrogen 敲代码、让“陌生模型”做验收**（*Let Neon decide. Let Hydrogen type. Let a stranger check.*）。
2. **最关键的开关不是 Prompt，而是选中 `Orchestrator` 模式**：在一个会话里同时驱动两个模型——**Neon (High)** 负责读仓库、拆计划、卡壳纠偏与最终签收；价格仅一半的 **Hydrogen** 负责批量执行和敲代码，空闲待命零 Token 消耗。
3. **Thinking Level 按任务选档，警惕 `xhigh` 成本陡增与反噬**：Neon 取消了旧版 `thinking_budget` 和 `MINIMAL`（传了直接报 HTTP 400），改用 `low / medium / high / xhigh` 四档；相对 `low` 的单任务成本曲线为 **1x / 2.5x / 5x / 8.6x**。从 `high` 升到 `xhigh` 贵约 72%，但提升有限甚至在部分基准上倒退，因此日常一律以 **High** 起步，仅在架构、深挖 Bug 和评测时启用 `xhigh`。
4. **“只读 + 异构模型 + 必须贴命令输出”的 Verifier 是整个团队的灵魂**：单聊模型经常自信地胡说八道，而独立的只读 Verifier 强制校验每个文件路径、1-based 行号并亲手重跑测试（贴最后 20 行输出），换用不同模型还能避免共享同源盲区。
5. **跨厂商混搭 + 原生多模态工具流打破单工具边界**：在 **T3 Code** 中可并行调用 Claude Code、Codex 与 Antigravity；而开源单文件 **`gemini-api` CLI**（纯 Go、零依赖）加上 11 月 23 日新发布的 **Function Result 原生视频/音频/文档回传**，让 Claude Code/Codex 也能一行命令调用 Gemini Deep Research、生图/生视频/TTS/音乐，并让 Neon 直接“看录像修 UI Bug”。
6. **单 Token 标价会骗人，必须看“单任务总成本”**：Neon API 标价虽低（\$3/\$15 per 1M），但因为极爱思考（SimpleBench 平均输出 2,385 tokens vs Opus 5.5 的 575 tokens），单次完整跑分反而比 Opus 5.5 更贵；正确省钱法是把 `AGENTS.md` 与稳定 brief 放顶部吃满 **95% 隐式缓存折扣**（≥4,096 tokens 自动触发），规划/审查用 Neon High，大量代码生成交给 Hydrogen。

---

### 1.3 方法论：8 步构建 Neon 团队全景图

```mermaid
flowchart TD
    S1["01. 选入口与安装<br/>Antigravity App / agy CLI（订阅或 API Key）/ T3 Code"] --> S2["02. 设定大脑与思考档位<br/>选 Orchestrator · Neon High（+ Hydrogen 执行）<br/>日常用 High，架构/深调试才用 xhigh"]
    S2 --> S3["03. 把团队规则写进 .agents/<br/>AGENTS.md（权限边界 + Done 标准）<br/>+ .agents/agents/verifier.md（只读校验器）"]
    S3 --> S4["04. 跑通首个 /swarm<br/>先只读审计（验证路径/行号）→ 再分轨写代码<br/>Verifier 强制使用不同模型"]
    S4 --> S5["05. T3 Code 跨厂混编<br/>Neon 规划/审查/文案 + 别家实现 + 第三方扮演用户"]
    S5 --> S6["06. 全员接入 gemini-api CLI<br/>任何 shell Agent 一行调 Deep Research & 音视频<br/>工具结果原生回传 mp4/音频/文档"]
    S6 --> S7["07. 用 ADK 2.0 工程化上线<br/>Interactions API / Workflow 图部署至 Cloud Run"]
    S7 --> S8["08. 扩展为代码驱动动效工作室<br/>单文件 Canvas/Three.js + window.seek(t) + TTS/配乐 + Verifier 卡节拍"]
```

---

### 1.4 深度启发与实操避坑

1. **一晚 105 分钟上手路线极佳**：15 分钟安装选 Orchestrator → 10 分钟跑代码库地图 → 25 分钟写 `AGENTS.md` 和 `verifier.md` → 30 分钟跑只读 `/swarm` 审计 → 15 分钟装 `gemini-api` 跑竞品 Deep Research → 10 分钟跑第一个异构校验写代码 `/swarm`。
2. **代码化动效视频的可验证范式**：通过暴露 `window.seek(t)`，用 Playwright 60fps 逐帧渲染再经 ffmpeg 合成，把原本主观的“做视频”变成了可量化检验（时长误差 ±0.2s、切镜踩节拍、色值严格限定、音频峰值 < -1 dBFS）的工程流水线。
3. **评论区重磅避坑补充**：**切勿把 Google AI Pro/Ultra 订阅制额度接到 Pi / OMP 等第三方非官方 harness 里跑 Neon**，社区已出现多起封号案例；若需通过第三方或 Workspace 账号使用，请走正规付费 Gemini API Key 或官方支持接入方式。

---

## 第二部分：文章中文全文翻译

# Gemini 4 Neon：8 步用 Google 最强模型搭建 AI Agent 团队（完整实战课）

**Gemini 4 Neon 是本月最被低估的 AI 模型，而 99% 的人只发挥出了它三分之一的功力：**

- 其中一半人在聊天窗口里试了一下，拿到个还凑合的回答，转身就回 Claude 去了；
- 另一半人开着 `xhigh` 单枪匹马猛跑，结果午饭还没吃，额度就烧光了。

**Google 于 11 月 18 日发布了这款模型：**

![方形资料图片](./images/figure-01.jpg)
*Google AI（`@GoogleAI`，11 月 19 日）：认识一下 Gemini 4 Neon —— 我们的最新模型，在复杂软件工程、知识工作与科研工作流中兼具前沿级智能与极速端到端任务完成能力……（3,345 赞 · 405 万浏览）*

> 进入硬核干货前，欢迎关注我的 Substack 获取更多深度内容：[substack.com/@0xmovez](https://substack.com/@0xmovez)

如果你以为 Neon 只是 Google 用来对标 Opus 的便宜平替，你绝不是一个人——我一开始也是这么想的。

但 Neon 压根不是为了当聊天机器人而生的。Google 造它是为了**当一支团队的老板**：规划任务、分派工作、检查验收、拍板签字。

Google 官方自己的评测数据就是明证：同一个模型，单跑在 SWE-sweep 上只拿 **12.8%**，放进它的团队 Harness 里则飙升到 **39.0%**。**同一套权重，3 倍的结果。**

Theo 就是按这种方式跑的：在不到 **10 小时**里，他的 Neon 蜂群（swarm）干翻了另一个模型苦追 7 天多才刷出的纪录——产出了体积缩小 **5.95 倍**的二进制文件，以及提速 **48.6%** 的测试套件。

**在这篇文章里，我会手把手展示如何一步步做到：**

- 获取 Neon 的 4 种途径，包括 \$19.99/月订阅方案，以及面向 Workspace 账号的 API Key 路线
- Orchestrator（编排器）核心设置：让 Neon 与成本仅一半的 Worker 模型搭档协作
- 把整支 AI 团队写进一个文件夹：规划师（planner）、执行者（workers）、验收官（verifier）
- 一套实战 `/swarm` 提示词：它的验收官在交付前亲手拦下了 2 条错误结论
- 把 Gemini 最新工具（11 月 23 日刚上线：支持视频、音频和文档作为工具返回值）接入 Claude Code 和 Codex
- 用 ADK 将同一支团队代码化上线，并在其上搭建一座动效设计工作室
- **9 套即拷即用的实战 Prompt**

只需一个晚上的配置时间。赶紧收藏，你一定会反复回来翻它。

## 全景地图：一支 Neon 团队里谁干什么

Google 官方发布博文用一句话概括了这套预期架构：**一个反应快、判断力强的 Orchestrator，指挥一群并行工作的 Hydrogen 子 Agent。**

![Figure 2](./images/figure-02.jpg)
*完整团队架构图。编号对应一次完整运行：输入指令 (1) → 派发任务简报 (2) → Worker 向 Verifier 汇报 (3) → 按需调用工具 (4) → 输出经验证的结果 (5) → 返回给你 (6)。*

以下是各个席位的分工：

- **Gemini 4 Neon (High)** —— 通读代码库、撰写任务简报、在 Worker 卡壳时修正计划、最终签收。
- **Gemini 4 Hydrogen** —— 每人负责一项边界清晰的任务、拥有独立工作区副本，在被 `@` 提及前处于零消耗休眠状态。
- **独立异构模型 + 全新上下文（Verifier）** —— 核查每一个路径、行号和测试结论。必须换用不同模型，避免与 Worker 共享同样的思维盲区。
- **`gemini-api` CLI** —— Deep Research、生图、生视频、语音合成、音乐生成。只要能跑 shell 的任何 Agent 都能调用它。

**01. 安装并选好你的主入口**

**Neon 通过四扇门抵达你手中，选哪扇门决定了你的付费方式：**

- **Antigravity 桌面应用**与 **`agy` CLI** 走你的 Google AI Pro 或 Ultra 订阅额度。
- **T3 Code** 通过 ACP 驱动同一套 Antigravity 运行时，因此同样消耗你的订阅额度。
- **Gemini API** 与 **ADK** 则按 Token 计费。

现在先挑一个主入口用起来，日后随时可以叠加其他入口，无需任何返工——因为它们全部共用同一套 `.agents/` 目录和 `AGENTS.md`。

> 方案 A · Antigravity 桌面应用或 CLI（订阅制）：

桌面应用是直观观察 `/swarm` 看板最轻松的地方；而 CLI 则是你在服务器或 SSH 环境下的不二之选。

![Figure 3](./images/figure-03.jpg)
*安装、版本检查，以及选中 Orchestrator 后的会话头部界面（基于 Antigravity CLI 官方文档）。*

无论选哪种，先把 CLI 装上，只需两分钟：

```bash
# macOS / Linux（安装至 ~/.local/bin/agy）
curl -fsSL https://antigravity.google/cli/install.sh | bash

# Windows PowerShell
irm https://antigravity.google/cli/install.ps1 | iex

# 检查版本并启动
agy --version
agy
```

在桌面应用中：点击 **New Project → Add Folder → Create**，然后选择 **Local** 或 **New worktree** 模式。首次启动时它会提示：

**Bring over my setup from other Agentic Developer Tools**（从其他 Agent 开发工具迁移配置）。如果你在 Claude Code、Codex、Cursor 或 Gemini CLI 里已经配好了 MCP Server、Skills 或规则文件，直接选“是”即可一键导入，省得手动拷文件。

> 方案 B · 用 API Key 替代订阅制

如果你使用的是无法购买个人 AI Pro 订阅的 Google Workspace 账号（正是下面 Richie 撞上的那堵墙），可以直接让 CLI 跑在付费 Gemini API Key 上。

把下面这行放进 `~/.gemini/antigravity-cli/settings.json`：

```json
{ "modelProvider": "gemini" }
```

```bash
export GEMINI_API_KEY="your-key"
agy   # 此时会话顶部应显示 "Gemini API key"
```

![Figure 4](./images/figure-04.jpg)
*Richie（`@richiemcilroy`，11 月 24 日）提问在 T3 Code 里用 Gemini 4 Neon 额度性价比最高的接入方式，以及此前在 Google Workspace 账号下遇到的购买障碍（36 赞 · 9,746 浏览）。*

> 方案 C · T3 Code（在一个窗口里集齐各家实验室模型）

第 5 步会详细展开。

如果 T3 Code 已经是你的主力工具，直接从这里起步：**Settings → Providers → Antigravity**，安装运行时并登录。Neon 就会和你的 Claude、GPT 席位并排出现在同一个模型列表中。

![Figure 5](./images/figure-05.jpg)

在 Antigravity 中，Neon 正面向付费 Google AI Pro 和 Ultra 订阅用户（以及通过 Gemini for Business 接入的企业用户）推送。

不过 **`/swarm` 本身对所有套餐开放**——哪怕你目前在免费版，也能先用你可见的模型练熟整套工作流，等升级后再把 Orchestrator 切到 Neon 即可。

**02. 设定大脑：Orchestrator 与思考档位（Thinking Levels）**

**全篇最重要的一项设置并不是什么提示词，而是在模型选择器里选定 “Orchestrator”。**

![Figure 6](./images/figure-06.jpg)

Orchestrator 在单个会话里协同运行两个模型：**Neon 当规划师（planner），Hydrogen 当执行者（executor）**。一旦 Hydrogen 遇到阻力卡壳，它会把控制权交回给 Neon，由 Neon 查验现场、修复计划后再继续推进。

这样一来，你在关键决策上享受 Neon 的判断力，而在海量敲代码环节只付 Hydrogen 的低廉价格。

**选定搭档组合：**

1. 点开输入框下方的模型选择器，选中 **Orchestrator · Gemini 4 Neon High**。
2. 如需更换搭档，进入 **Settings → Models → Orchestrator Settings**。规划师可选 Gemini 4 Neon（默认）、Carbon、Argon 和 Claude Opus 5.5；执行者可选 Gemini 4 Hydrogen（默认）和 Claude Sonnet 5.5。
3. 第一周保持默认即可。只有面对跨多天的超长周期工程时，才考虑把规划师换成 Carbon。

## 按任务类型挑选思考档位

Neon 提供四个思考档位：`low`、`medium`、`high`（默认）和 `xhigh`。

旧版参数已经彻底作废：向 API 发送 `thinking_budget` 或 `MINIMAL` 会直接返回 HTTP 400 错误，所以从 Gemini 3.x 迁移代码时务必把它们删干净。

![Figure 7](./images/figure-07.png)

成本曲线比你想象的陡峭得多。Adam Holter 测算四档相对 `low` 的单任务成本倍数为：**1x、2.5x、5x 和 8.6x**。

从 `high` 切到 `xhigh`，单任务成本暴涨约 **72%**，换来的仅是 Terminal-Bench Science +4.3、FrontierCode +1.1、AutomationBench +0.1——而且在 GDP.pdf 上甚至**倒退了 5.4 分**。

Google DeepMind 的 Philipp Schmid 给出了我日常沿用的选档准则：

![Figure 8](./images/figure-08.jpg)
*Philipp Schmid（`@_philschmid`，11 月 23 日）：Gemini 4 Neon 思考档位建议 —— Medium：有人实时互动的快速来回；High：写代码与 Agent 日常主力；xHigh：架构设计、深度调试与复杂推理。一律从 High 起步，把 xhigh 留给评测、调试、测试与长程任务。（1,515 赞 · 8.7 万浏览）*

**03. 把你的团队写进 `.agents/` 目录**

没有书面规则的蜂群，每次运行都得重新摸索一遍你的代码库。Antigravity 会在任何 Agent 启动前读取一组固定文件，所以这里才是你 AI 团队真正安家的地方。

它会从仓库根目录及上级目录加载 `AGENTS.md` 和 `GEMINI.md`，并读取 `.agents/` 里的所有配置；个人全局默认配置则放在 `~/.gemini/config/`。

> 目录结构：

```text
your-repo/
├── AGENTS.md                 # 共享规范：所有 Agent、所有工具通用
├── GEMINI.md                 # Gemini 专属补充（可选）
└── .agents/
    ├── agents/               # 自定义子 Agent，每个一个 .md
    │   ├── planner.md
    │   ├── implementer.md
    │   ├── verifier.md
    │   └── motion-designer.md
    ├── rules/*.md
    ├── skills/<name>/SKILL.md
    ├── hooks.json
    └── mcp_config.json
```

Antigravity 扫描深度为一层；如果某个子 Agent 需要配套辅助文件，也可以放在 `.agents/agents/<name>/agent.md`。

> **`AGENTS.md`：按“给蜂群看”而不是“给个人看”的方式来写**

蜂群在公告板上发布的任务简报包含三段式结构：**Worker 负责什么、严禁触碰什么、做到什么算完成**。

把你的仓库规范也写成完全相同的结构，每一份简报都会自动继承它们：

```markdown
# AGENTS.md

## Project
<用一段话说明这个仓库是什么、技术栈、如何运行>

## Commands (agents may run these without asking)
- install: pnpm install
- test: pnpm test
- typecheck: pnpm tsc --noEmit
- lint: pnpm lint

## Ownership
- app/(marketing)/  → 仅限落地页工作
- content/          → 仅限文案，Markdown 格式
- lib/billing/      → 未经 @verifier 签字任何人不得修改

## Done means
- 测试和类型检查全部通过
- 报告中的每一项断言都必须附带仓库相对路径 + 从 1 开始的行号
- 提交 "@verifier [done]" 并附 15 行以内的摘要

## Never
- 严禁 push、deploy 或触碰 .env* 文件
- 严禁重写归属路径之外的文件
- 严禁编造数字：未实测的数据一律标明 "not measured"
```

> **自定义子 Agent**

每个文件由 YAML frontmatter 加一段系统提示词构成，仅 `name` 和 `description` 为必填项。

下面是我自己用的 **Verifier（验收官）**——它是整套配置里最值回票价的一个：

```markdown
---
name: verifier
description: Read-only reviewer. Checks every path, line number and test claim in worker reports before anything is accepted.
tools: [view_file, grep_search, find_by_name, run_command]
model: pro
commandExecutionPolicy: sandbox
skills: [skills/test-runner]
---
You review, you never edit.
For each report you receive:
1. Open every file path cited. If a path or 1-based line number is wrong, reply to the author with the exact mismatch.
2. Re-run the commands the worker claims passed (test, typecheck). Paste the last 20 lines of output.
3. Flag any number that has no command or file behind it.
Only post "[accepted]" when all three hold. Otherwise post "[rejected]" with a numbered list of fixes.
```

其他值得了解的字段包括：`mainAgent` 与 `subagent`（定义允许使用的位置）、`mcpServers`，以及 `commandExecutionPolicy`（可选 `off`、`auto`、`eager` 或默认的 `sandbox`）。在真正信任 Worker 之前，一律保持 `sandbox`。

![Figure 9](./images/figure-09.jpg)

打开侧边栏的 **Customizations**，你的四个 Agent 就会出现在 Agents 列表下。在对话框里输入 `@verifier check README.md`，它就会在自己独立的上下文里作答。

**04. 跑通你的第一个带验证的 `/swarm`**

**输入 `/swarm`，按 Tab，然后把任务按“并行分轨 + 一个验收官”的方式描述出来。** 此时你的主对话就变成了 `@coordinator`。

![Figure 10](./images/figure-10.jpg)

它会花一分钟左右探查仓库，派生出带名字的各个 Worker，并在共享看板上公开发布各自的任务简报。处于待命状态的 Worker **不消耗任何 Token**。你只需盯着这一块看板，再也不用在十二个聊天标签页之间切来切去。

![Figure 11](./images/figure-11.jpg)
*Kevin Hou（`@kevinhou22`，11 月 24 日）：如果你还没试过用 Neon + Orchestrator 跑 `/swarm`，那你可错过了；额度刚重置，正是试水的绝佳时机。（1,661 赞 · 13 万浏览）*

**你的第一个 swarm，千万别让它改任何代码。**

下面是 Flavio Copes 听了 Kevin Hou 推荐后，在自己网站上跑的原版提示词——它是绝佳模板，因为明确写清了目标文件、输出格式和验收官职责：

```text
/swarm Audit three areas of flaviocopes.com with separate read-only workers:
(1) scripts/check-internal-links.mjs and recent drafts for broken internal links,
(2) scripts/audit-images.mjs and public/images/ for oversized or unused assets,
(3) scripts/build-site.mjs and package.json for the biggest build-time bottlenecks.
Have a verifier cross-check every reported file path and line number,
then post one ranked summary on the board.
```

把里面换成你自己的三个审计方向，但保留骨架：**带编号的独立轨道、只读模式、验收官逐条核查路径和行号、最终汇总成一份排序简报**。

![Figure 12](./images/figure-12.jpg)

## 那次运行究竟发生了什么

系统派生出 5 名成员：`@links-auditor`、`@images-auditor`、`@build-auditor`、`@verifier` 和 `@monitor`，全部跑在 `gemini-4-hydrogen` 上。

Worker 们陆续汇报结果。紧接着，**Verifier 在第 7 号报告里揪出了两条错误断言**。9 分 42 秒后，`@links-auditor` 提交了修正后的报告，Verifier 核验签收，随后 Coordinator 作为第 14 号帖子发布了最终的 10 项优先级汇总。

![Figure 13](./images/figure-13.jpg)

揪出的全是实打实的真问题：233 MiB 的闲置或被遮蔽静态资源、一个漏掉了 3,646 张图中 3,021 张的图片审计脚本、一个对 79 个付费应用视而不见的断链检查器，以及在大约 8,721 个产物上仅以并发度 2 慢吞吞跑着的构建脚本。

![Figure 14](./images/figure-14.jpg)

换作普通单窗口聊天，模型八成会自信满满地把前面那两条错误结论直接交差，根本不会回头核查。

> 接着，再放手让它写代码

一旦只读审计跑顺了，就可以下放修改权限。以下是改编自 Antigravity 官方文档的两条实用 Prompt：

```text
/swarm Add input validation to the three API handlers in src/routes/users.ts,
src/routes/orders.ts and src/routes/products.ts. Give each handler its own worker,
add tests next to each handler, and have a verifier run npm test when they finish.
```

```text
/swarm Add retry with exponential backoff to the HTTP client in pkg/httpclient
and the webhook sender in pkg/webhooks. Run the verifier on a different model
than the workers, and have it check for race conditions and run go test -race ./...
```

第二段里那句**“让 Verifier 跑在和 Worker 不同的模型上”**至关重要。默认情况下 Worker 与你的主对话使用同一模型；显式指定异构模型做 Verifier，才能获得一份**不与 Worker 共享盲区**的第二意见。

**05. 在 T3 Code 里混编各家实验室模型**

我见过的最顶级 Neon 工作流，**从不拿 Neon 干所有活**——而是把它安排在它最擅长的席位，把其余环节交给其他实验室的模型，且各自走各自的原生订阅。

T3 Code 让这件事变得轻而易举，因为它把各家原生 Harness 并排跑在一起：Claude Code、Codex，以及现在通过官方 ACP Agent（t3dotgg 的 PR #9348）接入的 Antigravity。

![Figure 15](./images/figure-15.jpg)
*Theo - t3.gg（`@theo`，11 月 19 日）：又一款意外好用的新模型发布，真庆幸自己在用 T3 Code —— Fable 主导实现、GPT-6.2 Astra 当试玩测试员、Gemini 4 Neon 专职文案写作，全部走各自的原生 Harness 与订阅。（3,991 赞 · 21 万浏览）*

Theo 的“选角”极其讲究。Neon 文笔出色，而且非常听从**负面约束指令（negative instructions）**——他专门测试过让 Neon 忽略某个 Skill 里的写作风格，它照做无误。

在代码审查实测中，Neon 交出了 **21 条有效发现、5 条次要建议、0 条错误**；但在纯架构问答上，72 条断言里错了 10 条。于是他的分工清晰无比：**Neon 负责写文档与审代码，另一家模型主导开发实现，第三家模型扮演真实用户挑刺**。

而且不只在 T3 Code，Neon 也在把其他编辑器的重度用户吸引过来：

![Figure 16](./images/figure-16.jpg)
*lauren（`@poteto`，11 月 25 日）：从没想过自己会这么说，但我现在在 Cursor 里主力日用 Gemini Neon，它确实是个好模型。（1.8 万赞 · 99 万浏览）*

> 在 T3 Code 中接入 Antigravity：

1. 进入 **Settings → Providers**，开启 **Antigravity**，点击安装运行时（需 Antigravity 1.5+，推荐 1.5.12，体积约 1.25 GiB）。
2. 通过四种方式之一登录：Google 账号、Gemini Enterprise、Gemini API Key 或 Agent Platform（Vertex）。无法购买个人 AI Pro 的 Workspace 用户应走 API Key 或企业版路线。
3. 在模型列表中选中 Gemini 4 Neon，思考档位选择器就紧挨在旁边。
4. 原生命令直接透传：`/plan`、`/compact`、`/goal`。Skills 自动从 `.agents/skills` 加载——与第 3 步完全共用同一目录。

![Figure 17](./images/figure-17.jpg)

> 一套实测好用的“跨厂选角表”：

- **规划师与代码审查官**：Neon High。判断力强、表达清晰，且便宜到每个 PR 都跑得起。
- **大规模代码实现**：通过 Orchestrator 交给 Hydrogen，或者用你已经付费的 Claude 席位。
- **用户体验测试员（Playtester）**：彻底换另一家实验室的模型，且**绝不让它提前看设计方案**。
- **3D 与重 Shader 任务**：不要只靠 Neon 单挑。Theo 指出其 3D 输出偏弱，那些惊艳的蜂群演示背后往往有人类明确指定的视觉规范。

Theo 自己的配置经历，就是“团队化”理念的最好注脚：他让 Neon 在自己的 Windows 机器上配好带认证的 Antigravity、在 T3 Code 里验证跑通，并去通知另一个对话线程——全程只用了 **8 分钟**。顺手它还揪出 T3 Code 的 Antigravity 适配器存在丢弃 `html_render` 帧的 Bug，自己绕过问题并提了个 PR。

**06. 让你的每一个 Agent 都能调用 Gemini 工具箱**

**过去 72 小时发布的两个东西，彻底改写了 Neon 团队的能力边界：**

11 月 23 日，Gemini API 正式支持将**视频、音频和文档作为 Function Calling 的工具返回值**；11 月 24 日，Google 开源的 **`gemini-api` CLI** 刷爆全网——现在你的 Claude Code 或 Codex 也能直接在 shell 里一键调用整套 Gemini 多媒体栈。

![Figure 18](./images/figure-18.jpg)
*青山（`@lbang_2580`，11 月 24 日）介绍谷歌开源纯 Go 零依赖单文件 `gemini-api-cli`：让 Claude Code、Codex 一行命令调 Gemini 生图、啃 PDF、后台跑调研，无需切窗口重讲上下文。（4,617 赞 · 48 万浏览）*

那条推文的标题虽然有点夸张，却戳中了关键：并不是要告别 Antigravity，而是你团队里属于 Gemini 的那一半能力，再也不必被锁死在 Antigravity 内部了。

> 安装 `gemini-api`（v0.5.0，11 月 20 日版）：

```bash
# macOS / Linux
curl -fsSL https://raw.githubusercontent.com/google-gemini/gemini-api-cli/main/scripts/install.sh | bash
# Windows PowerShell
iwr -useb https://raw.githubusercontent.com/google-gemini/gemini-api-cli/main/scripts/install.ps1 | iex
# 或通过 Go 安装
go install github.com/google-gemini/gemini-api-cli/cmd/gemini-api@latest

# 将密钥存入系统钥匙串并自检
gemini-api configure --api-key "YOUR_API_KEY"
gemini-api whoami
gemini-api generate "Hello from my agent" --dry-run
```

> 告诉你的 Agent 它拥有这件武器：

把 README 里的这段指令直接粘贴进 `AGENTS.md`、`CLAUDE.md` 或 `.cursorrules`：

```text
You have access to gemini-api through the shell.
Use it to call Gemini models, generate or edit media, analyze files, or launch managed agents.
1. Inspect --help or --usage to choose a command, and --schema when building a --body JSON payload.
2. Preview API calls with --dry-run (or --dry-run --output-format json).
3. For discrete JSON output or --jq filtering on streaming commands (generate, agent run, agent status --stream), pass --stream=false --output-format json (--background on agent run returns a single interaction without streaming unless --stream is passed).
4. Capture returned file paths (from media commands) and interaction IDs (from agent/model runs) to continue multi-step tasks.
```

它在设计上是完全无状态的：由你的主 Agent 掌管计划与上下文，`gemini-api` 只负责发起调用并返回一个本地文件路径或 Interaction ID。

你的团队最常用的命令清单：

```bash
# 后台启动 Deep Research 深度调研，立即返回任务 ID
ID=$(gemini-api agent run "Research competing pricing pages for dev tools and cite sources" \
  --agent deep-research-preview-04-2026 --background --jq '.id')
gemini-api agent status "$ID" --stream=false --output-format json

# 研读 PDF / 对比前后界面截图
gemini-api analyze --input product-brief.pdf "What should we build first, and why?" > plan.md
gemini-api analyze --input before.png --input after.png "Summarize the visual design changes"

# 多媒体生成：Nano Banana 2.1 生图、Omni 1.2 Flash 生视频、3.8 Flash TTS、Lyria 音乐
gemini-api image "A friendly robot mascot, soft studio lighting" --out ./assets/mascot.jpg
gemini-api video "A slow camera move through a sunlit workshop" --out ./assets/
gemini-api tts "Welcome. Let's build something together." --out ./assets/welcome.wav
gemini-api music "Warm ambient music for a product walkthrough" --out ./assets/
```

## 11 月 23 日重磅更新：工具可以直接返回视频

![Figure 19](./images/figure-19.jpg)
*Philipp Schmid（`@_philschmid`，11 月 24 日）：Gemini 4 Neon 现已支持直接原生读取来自工具或子 Agent 返回的文档、音频与视频片段，Function Calling 全面覆盖原生多模态。（2,379 赞 · 12 万浏览）*

在这之前，工具只能给 Neon 返回纯文本。现在，一个 UI 测试子 Agent 可以直接把复现 Bug 的过程录成一段 `.mp4` 当作函数结果返回，**Neon 自己亲眼看录像定位问题**，而不是去读别人转述的文字描述。

![Figure 20](./images/figure-20.png)

电话录音、`.docx` 需求文档或电子表格标签页同理。让它正确生效的铁律只有一条：**务必把媒体直接封装在工具返回结果（tool result）内部**，千万别把它重新贴成一条新的用户消息，否则会打断整个函数调用链。

**07. 用 ADK 把整支团队代码化部署上线**

Antigravity 是给你自己个人跑团队的地方；而当这支团队需要对外服务别人（比如做成 Slack 机器人、夜间定时任务或线上 API）时，你只需在 **ADK 2.0** 里把同一张协作图用代码搭出来，一键部署到 Cloud Run。

![Figure 21](./images/figure-21.png)

模型分工丝毫不变：Neon 负责规划与验收，Hydrogen Worker 并行扇出，再配一条条件边（conditional edge）把被拒的产出退回去返工。

> 最小实用交接：Interactions API

直接取自 Google 的 Neon 开发者指南：Neon 制定计划，随后 Hydrogen 通过 `previous_interaction_id` 直接接手同一条上下文线程，完全不必重复发送计划文本：

```python
from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

plan_turn = client.interactions.create(
    model="gemini-4-neon",
    input="Design a 3-step plan to migrate our REST order service to gRPC in Go.",
    store=True,
)
exec_turn = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Implement step 1 (.proto service definition) from the plan.",
    previous_interaction_id=plan_turn.id,
)
print(exec_turn.output_text)
```

> 完整编排图：ADK 2.0 Workflow

ADK 2.0 的工作流就是节点之间的有向边：用元组（tuple）实现并行扇出，`JoinNode` 等待所有分支汇合并按节点名打包成字典交给下一站，路由字典则定义条件跳转。

只要回退边是条件边，就允许构建循环。下面是可直接套改的团队代码骨架（注意对照你所用 ADK 版本的最新命名）：

```python
from pydantic import BaseModel
from google.adk import Agent, Workflow, Event
from google.adk.workflow import START, JoinNode
from google.genai import types

HIGH = types.GenerateContentConfig(thinking_config=types.ThinkingConfig(thinking_level="HIGH"))

class Verdict(BaseModel):
    accepted: bool
    fixes: list[str]

planner = Agent(name="planner", model="gemini-4-neon", generate_content_config=HIGH,
    instruction="Split the request into api, ui and tests briefs. Each brief: owns / must not touch / done.")
worker_api   = Agent(name="worker_api",   model="gemini-4-hydrogen", instruction="Do only the api brief.")
worker_ui    = Agent(name="worker_ui",    model="gemini-4-hydrogen", instruction="Do only the ui brief.")
worker_tests = Agent(name="worker_tests", model="gemini-4-hydrogen", instruction="Do only the tests brief.")
join = JoinNode(name="join")
verifier = Agent(name="verifier", model="gemini-4-neon", generate_content_config=HIGH,
    output_schema=Verdict, instruction="Check every claim against the code. Reject anything unverified.")

def check(node_input: Verdict):
    yield Event(route="pass" if node_input.accepted else "revise")

def respond(node_input):
    return "Done. Summary for the user."

root_agent = Workflow(
    name="neon_team",
    edges=[
        (START, planner, (worker_api, worker_ui, worker_tests), join, verifier, check),
        (check, {"pass": respond, "revise": planner}),
    ],
)
```

在 Workflow 内部，Agent 节点默认处于 `mode="single_turn"`，也就是不继承历史对话——这对 Worker 来说求之不得：一份干干净净的任务简报，零冗余上下文干扰。如果你想从 ADK 里直接驱动真实的 Antigravity Agent，也可以调用 `google.adk.labs.antigravity` 中的 `AntigravityAgent`。

**08. 把它变成一座动效设计工作室**

本周流传最广的 Neon 演示作品其实不是 App，而是**宣传视频**——而且每一支惊艳的作品都是纯代码写出来的：单个 HTML 文件里写满 Canvas、Three.js 或 WebGL，再逐帧渲染成片。

![Figure 22](./images/figure-22.jpg)

这让动效设计成了 AI 团队的绝佳练兵场，因为**用代码写出来的影片，可以像代码一样被严格验证**：总时长、每次切镜是否踩在节拍上、音频有没有破音削波。

> 创作者们实际输入的指令：

- [**@IshanJX**](https://x.com/@IshanJX) **（Extra Effort）**：“用单个纯代码文件（HTML/CSS/JS + WebGL/Canvas）做一支 15 秒 60FPS 动态图形样片。零外部库、零外部素材。全力拉满 3D 镜头转场、动态排版、程序化 Shader、物理粒子和踩点音效。”
- [**@atomtanstudio**](https://x.com/@atomtanstudio)：“仅用代码制作一支向世界介绍 Gemini 4 Neon 的动态图形宣传片……全力拉满，不用外部素材。”
- [**@cfenghub**](https://x.com/@cfenghub) 让 Neon 先自己写提示词，再自己生成影片：单页 Three.js + GLSL 广告、15 秒、明亮高调发布会风格、Gemini 渐变色——零人工修改。
- [**@Jonathascosta89**](https://x.com/@Jonathascosta89) 在 XHIGH 档位只丢给它一个项目文件夹加一句话“给我的项目做一支演示视频”，其余什么都没说。

![Figure 23](./images/figure-23.jpg)
*AshutoshShrivastava（`@ai_for_success`，11 月 20 日）：只丢给 Gemini 4 Neon 一张静态图让它在 Three.js 里动起来，它自己去 Hugging Face 下载了 Depth Anything V2 Large 在 Mac 本地跑出深度图并自动分层动画化。（2,496 赞 · 16 万浏览）*

那个雨景案例是最值得偷师的范式——压根没人教 Neon 去下深度估计模型，是它自己判断这张图需要景深，主动拉来 Depth Anything V2 Large 本地跑完再建图层。**给一支团队明确目标和一位验收官，它自己会去造工具。**

![Figure 24](./images/figure-24.jpg)
*のえる｜AI動画クリエイター（`@noel_ai_lab`，11 月 19 日）：吐槽完全甩手不给配色要求时，一发成片虽然成型但“品味”不足，容易落入固定渐变套路。（13 赞 · 2,020 浏览）*

Noel 的吐槽很公允，但本质上是 **Brief（任务简报）没写细**。如果你不给色板，Neon 就会默认用它自带的渐变色。把品牌色值 Token 和精确节拍时间轴写进简报里，“设计品味”立刻就回来了。

> 完整流水线：

![Figure 25](./images/figure-25.png)

用 `/swarm` 跑起来就像下面这样——先把简报存成 `film/brief.md`：

```text
/swarm Make a 20-second launch film for this repo from film/brief.md.
Workers:
(1) @film writes film/film.html: one file, Canvas + Three.js, no external assets,
    exposes window.seek(t) so frames can be rendered deterministically.
(2) @copy writes film/script.md: 4 lines of voiceover, max 9 words each, timed to the beats in the brief.
(3) @sound runs: gemini-api tts -f film/script.md --voice-prompt "calm, warm narrator" --out film/vo.wav
    and gemini-api music "minimal pulse, 120 bpm, 20 seconds" --out film/
(4) @render uses Playwright to call seek(t) at 60 fps, then ffmpeg to mux frames + vo + music into film/out.mp4.
Verifier on a different model: duration 20.0s ±0.2s, every cut lands on a beat in the brief,
brand colors only from brief.md, audio peak below -1 dBFS. Reject with the scene number, not "make it better".
```

**9 套即拷即用 Prompt 工具包**

囊括上面全部实战指令，外加我私藏在代码片段库里的压箱底模板（尖括号 `<...>` 为占位符）：

- **1 · Orchestrator 开局探图**（进任何新仓库的第一句话，动手前先摸清地图）

```text
Read AGENTS.md and the repo. Don't edit anything yet.
Give me: (1) a 10-line map of the codebase, (2) the 3 riskiest files and why, with paths and line numbers,
(3) which commands prove the project works. Then propose how you would split <goal> into 2-4 worker tracks
with owned paths, forbidden paths and a done condition for each.
```

- **2 · 只读审计 Swarm**

```text
/swarm Audit <N> areas of <repo> with separate read-only workers:
(1) <files> for <problem>, (2) <files> for <problem>, (3) <files> for <problem>.
Every finding needs a repo-relative path and 1-based line number.
Have a verifier on a different model cross-check every path and line, then post one ranked summary.
```

- **3 · 明确归属边界的功能开发 Swarm**

```text
/swarm Build <feature>. One worker per track:
@api owns <paths>, @ui owns <paths>, @tests owns <paths>. Nobody edits <shared files> without asking @coordinator.
Done = <test command> and <typecheck command> pass.
Verifier on a different model reads every diff and reruns both commands before accepting.
```

- **4 · 通用 Verifier 系统提示词**（第 3 步精简版，适配任何 Harness）

```text
You review, you never edit. Open every cited path. Re-run every command claimed to pass.
Reject any number without a command or file behind it. Reply "[accepted]" or "[rejected]" + numbered fixes
naming the file and line. Never write "looks good".
```

- **5 · 标准 Worker 任务简报模板**

```text
You are @<name>. You own: <paths>. You must not touch: <paths>.
Task: <one sentence>. Done when: <command> passes and <observable result>.
When finished, post "@verifier [done]" with: files changed, commands run with last 10 lines of output,
anything you could not verify marked "not measured". If blocked for more than 2 attempts, tag @coordinator.
```

- **6 · 深度排错（Deep Debugging）**（专攻顽固单 Bug，不用 swarm；正源于 Theo 追查 VPS 故障的实战——Neon 把 6.3 秒 worktree 延迟里的 3.8 秒定位到了他三周都没注意到的机械盘格式化配置上）

```text
<symptom with exact numbers> happens on <machine>, not on <other machine>.
Measure before you theorize: time each stage, show me the table, then rank causes by measured share of the delay.
Check the boring layers too (disk format, mount options, DNS, CPU governor). No fix until the cause is measured.
```

- **7 · 调用 Gemini 多媒体做落地页**（README 官方示例，任何读过第 6 步 `AGENTS.md` 片段的 Agent 均可直接跑）

```text
Build a landing page for this app. Use Gemini to create a mascot image and a welcome voiceover,
and launch a managed research agent to investigate competing products.
Incorporate the assets and findings into the page.
```

- **8 · 按 Brief 写代码驱动动效视频**

```text
Write film/film.html: a <duration>s motion graphics film about <subject>, 1920x1080, 60 fps.
One file, Canvas + Three.js only, no external assets. Colors only from: <hex list>. Fonts: <font>.
Beats at: <0.0, 2.4, 4.8 ...> seconds; every cut lands on a beat.
Expose window.seek(t) that renders the exact frame at time t. Add a 2-line comment per scene with its time range.
```

- **9 · 终局一页纸验收简报**

```text
Summarize this run for someone who saw none of it: what changed (files + one line each), what was verified
and how, what was rejected and why, what is still unverified, and the one thing I should check by hand.
Max 15 lines. No adjectives.
```

## 真实成本究竟是多少

两种计费方式，账单表现截然不同：

- **订阅制（Antigravity 应用、`agy`、T3 Code）**：Google AI Pro 为 **\$19.99/月**。包月制吸收了思考 Token，所以 `xhigh` 用起来像免费一样——但别被骗了：跑一次 `/swarm` 消耗的额度是单 Agent 的 **4 到 5 倍**，完全可能跑到一半额度见底。
- **Gemini 4 Neon（API）**：输入 \$3.00 / 输出 \$15.00 每百万 Token，缓存命中输入仅 **\$0.15**（95% 折扣）。只要提示词 ≥ 4,096 Token 就会自动触发隐式缓存，因此务必把你的 `AGENTS.md` 和简报固定放在提示词最顶部保持稳定。
- **Gemini 4 Hydrogen（API）**：输入 \$1.50 / 输出 \$7.50，缓存仅 \$0.075——专职干活的 Worker。
- **Gemini 4 Carbon（API）**：11 月 30 日前推广价 \$2 / \$10，**12 月 1 日起恢复原价 \$4 / \$20**。如果你这个月拿 Carbon 做过原型，下周记得复核一下账单。

![Figure 26](./images/figure-26.jpg)

**按 Token 标价很容易掩盖“单次回答的真实花费”。** Neon 非常爱深度思考：在 SimpleBench 上它平均每题输出 **2,385 个 Token**，而 Opus 5.5 只有 575 个。所以跑完整套评测，Neon 花了 **\$7.99**，而标价更高的 Opus 5.5 反而只花了 **\$2.74**。

![Figure 27](./images/figure-27.png)

落到实战里的铁律就是：**用 Neon High 做规划和审查（每一分 Token 都买在判断力上），把大批量写代码交给 Hydrogen，把 `xhigh` 留到你真正卡壳的那个夜晚。**

Google 官方自己的成本数据也印证了这种切分：在 High 档位下，Neon 的单任务成本比 Carbon 低 **32%**。

**你的第一个夜晚实战日程（105 分钟上手）**

1. **15 分钟**：安装 `agy` 或桌面应用，登录并选定 **Orchestrator · Neon High**。
2. **10 分钟**：在你的主力仓库上跑 **Prompt 1**，仔细看它返回的代码库地图。
3. **25 分钟**：写好包含常用命令、目录归属和 “done means” 的 `AGENTS.md`，外加 `.agents/agents/verifier.md`。
4. **30 分钟**：跑一次三轨道的只读 `/swarm` 审计。只看最终排名简报，然后手工抽查其中两条发现核实真假。
5. **15 分钟**：装上 `gemini-api`，把 `AGENTS.md` 片段贴进去，让你常用的 Agent 跑一份竞品 Deep Research 报告。
6. **10 分钟**：从刚才的审计报告里挑一条问题，跑起你的第一个写代码 `/swarm`，并且把 Verifier 指定为不同模型。

**结语：写 Prompt 如今就是搭组织架构（Prompting is now staffing）**

同一个模型从 12.8% 到 39.0% 的差距，靠的是 Harness；Theo 从 7 天缩到 10 小时的差距，靠的是一支目标明确的团队；Flavio 拿到真实审计报告而不是一本正经胡说八道的差距，靠的是一个逐行核对路径和行号的 Verifier。

过去“用好 Neon”意味着写出一条更巧妙的 Prompt；从这周开始，它意味着画出一张更合理的组织架构图——谁规划、谁敲代码、谁验收，以及什么叫“完成”。

**让 Neon 做决策，让 Hydrogen 敲代码，让陌生模型来验收。**

---

## 第三部分：评论区总结内容

- **采样说明**：原帖总回复数 **119 条**。通过 `browse` MCP 合并采集「最近」与「相关」双视图去重并剔除正文内嵌的 10 条历史引用推文后，共获得 **89 条**真实有效公开评论（`2026-11-25 13:09 UTC` 至 `2026-12-01 07:05 UTC`）。

### 3.1 总体构成与作者答疑

```mermaid
flowchart LR
    Total["89 条有效公开评论"] --> Dev["实质性实战讨论、避坑与反馈<br/>42 条 (47.2%)"]
    Total --> Bot["召唤 AI Bot 翻译/总结/存 Notion<br/>32 条 (36.0%)"]
    Total --> Author["原作者 Movez 亲自答疑互动<br/>14 条 (15.7%)"]
    Total --> Noise["无意义字符<br/>1 条 (1.1%)"]
```

- **作者 `@0xMovez` 关键补充**：亲自回复 14 条，明确说明 Verifier 通过 `run_command` **既读 diff 也真跑测试**，且必须贴出最后 20 行输出才给 `[accepted]`；一旦 reject，任务会打回给 Neon **修正计划本身**而不只是修代码。

### 3.2 四大核心讨论亮点

1. **重磅防封号红线预警**：`@Neur000` 发出高危提示——**用 Google 订阅额度接入 Pi/OMP 等第三方 harness 跑 Neon 极易导致封号**（已有多人中招）；他推荐反过来在 `agy` 内部用 Neon 编排跑在 Pi 里的 DeepSeek Agent（[原评](https://x.com/Neur000/status/2125836493201805372)）。
2. **高度认同“三权分立”与异构 Verifier**：`@OverviewEffect6`（基于同理念打造了 Mac 端 `Forge Desktop`）、`@birdna_engineer`、`@BlueTearsPT`（23 赞）、`@vexor4i`（12 赞）与 `@AiwithVinay`（10 分钟配完实测极佳）一致肯定“异构只读校验官”是整个流程里最不可替代的核心；`@li_xiao48563` 证实正用 Neon 当导演做系列视频。
3. **实战痛点与分歧**：`@gippp69` 点出让 Hydrogen 乖乖按计划执行仍需不少调教；`@LKingdoms` 吐槽“没额度就没威力”；`@Usasbsp` 认为 Carbon 更好用；`@SolaxisX` 呼吁推出中文版 Antigravity。
4. **36% AI Bot 导档潮**：32 条评论召唤 `@grok` / `@bot` / `@readwise` 逐段翻译中文、写成落地实操手册并同步至 Notion / Huntly，甚至转发给自家 AI 研究团队学习。
