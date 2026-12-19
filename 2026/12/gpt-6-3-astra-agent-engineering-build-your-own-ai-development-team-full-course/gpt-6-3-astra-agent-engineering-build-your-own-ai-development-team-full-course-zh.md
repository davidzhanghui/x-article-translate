# GPT-6.3 Astra Agent 工程实战全教程：搭建属于你的 AI 开发团队（概要总结 · 全文翻译 · 评论洞察）

> **英文原标题**：GPT-6.3 Astra Agent Engineering: Build Your Own AI Development Team (Full Course)
> **作者**：beamnxw (@beamnxw)
> **发布时间**：2026-12-11T19:11:38.000Z
> **原文链接**：https://x.com/beamnxw/status/2132619201038680210
> **配套本地文件**：[英文原稿](./gpt-6-3-astra-agent-engineering-build-your-own-ai-development-team-full-course.md) ｜ [独立评论区报告](./comments-summary.md)

![Cover](./images/cover.jpg)

---

## 第一部分：整篇文章概要总结

### 1.1 一句话定位

这是一份面向开发者的 **GPT-6.3 Astra + Codex 端到端 Agent 工程实战手册**：作者用 9 个可执行步骤和一套仅 7 个文件的极简仓库结构，教你如何在 15 分钟内搭建由 **Architect、Builder、UI Reviewer、QA Verifier** 组成的 4 角色 AI 开发团队，并结合 **三车道模型路由、Playwright MCP 实时视觉自检与 24 小时 Persistent（∞）持久化模式**，在睡前启动通宵自主研发冲刺。

### 1.2 核心观点

1. **换代不仅是换模型，更是换工作流**：90% 的人依然在空白聊天窗口里粘贴旧模型的冗长规则、动辄开满推理档位，20 分钟烧光一周额度；真正的效率飞跃来自「瘦身后的 `AGENTS.md` + 按需触发的角色 Skill + 自动化验收门禁」。
2. **「三车道路由」决定你的额度能撑一周还是二十分钟**：把日常开发默认钉在 `gpt-6.3-astra (medium)`，琐碎脚本交给 `gpt-6.2-sol`，只在有清晰 `DONE.md` 和自动化测试护航的大里程碑上开启 `Persistent (∞)` 长程模式。
3. **给 `AGENTS.md` 做减法，并植入 OpenAI 官方三条核心执行法则**：清除历史模型积累的防御性废话，聚焦「目标结果、硬边界、验收标准」，同时引入 OpenAI 官方 Codex 系统提示词中的三条规则——**面对质疑时理性辩护或纠错（On pushback）**、**遇到阻塞时在范围内自主绕行（On blockers）**、**长任务期间约每 60 秒主动同步进展（On long runs）**。
4. **让 AI 团队拥有真实的「眼睛」与「门禁」**：通过 `playwright-mcp` 在真实 Chromium 中检查桌面端（`1440x900`）与移动端（`390x844`）页面截图和控制台报错，并利用 GPT-6.3 Astra 原生音视频理解能力（`video_read` / `input_audio`）直接根据录屏复现 Bug，再由 QA Verifier 凭真实命令输出勾选 `DONE.md`。

### 1.3 方法论

整套工作流围绕「**三车道选型 → 7 文件团队脚手架 → 4 角色流水线闭环 → Persistent / Responses API 无人值守执行**」展开：

```mermaid
flowchart LR
    subgraph Routing["三车道模型路由"]
        L1["Lane 1 · 日常琐碎<br/>gpt-6.2-sol"]
        L2["Lane 2 · 主力开发<br/>gpt-6.3-astra (medium)"]
        L3["Lane 3 · 通宵冲刺<br/>gpt-6.3-astra Persistent (∞)"]
    end

    subgraph Team["4 角色仓库内 AI 开发团队 (.agents/skills/)"]
        R1["Architect<br/>拆解里程碑 · 写 DONE.md"]
        R2["Builder<br/>最小 Diff 实现 · 写 PROGRESS.md"]
        R3["UI Reviewer<br/>Playwright MCP 桌面/移动双端视觉巡检"]
        R4["QA Verifier<br/>审计 git diff · 跑全量检查并验签 DONE.md"]
    end

    Routing --> R1
    R1 --> R2
    R2 --> R3
    R3 -- "发现视觉/控制台问题" --> R2
    R3 --> R4
    R4 -- "门禁未通过 · 记录复现步骤" --> R2
    R4 -- "全部 PASS" --> Done["可交付代码与验证证据"]
```

**4 角色分工与核心文件对照表**：

| 角色 / 文件 | 所在路径 | 触发时机与核心职责 | 关键产出 / 门禁 |
| --- | --- | --- | --- |
| **Architect** | `.agents/skills/architect/SKILL.md` | 需求定界、模块重构或写代码前 | 阅读入口/类型/测试，拆分里程碑、划定文件边界、编写可量化验收项到 `DONE.md` |
| **Builder** | `.agents/skills/builder/SKILL.md` | 编写功能代码、修复 Bug、执行里程碑 | 严守 `AGENTS.md` 与文件边界，提交最小干净 Diff，跑单测与类型检查，每 30 分钟更新 `PROGRESS.md` |
| **UI Reviewer** | `.agents/skills/ui-reviewer/SKILL.md` | 前端改动完成后 | 用 Playwright MCP 在 `1440x900` 与 `390x844` 下截图、查控制台报错/间距/对比度/溢出，直接修复并重拍验证图 |
| **QA Verifier** | `.agents/skills/qa-verifier/SKILL.md` | 最终交付前 | 审计 `git status` / `git diff`，从头跑通 lint/typecheck/build/full tests，仅凭实测命令输出在 `DONE.md` 标 `PASS` |
| **协作中枢三件套** | `AGENTS.md` / `DONE.md` / `PROGRESS.md` | 全局常驻（Codex 向上合并上限 32 KiB） | 分别承载「技术栈命令 + 3 条核心法则 + 安全红线」「硬验收门禁」「每 30 分钟进度检查点」 |

### 1.4 关键启示与实操避坑

- **先确认真正切到了 `gpt-6.3-astra`**：旧的 ChatGPT 或 Codex 线程可能仍锁定在 `gpt-6.2-astra`，务必先升级 Codex CLI 至 `0.177.1+` 并新开会话，再用 `$openai-docs migrate this project to gpt-6.3-astra` 迁移旧项目。
- **善用 `/subagents` 并行对比方案**：拿不准两个架构或交互方案时，直接让两个子 Agent 并行实现 `/preview-a` 和 `/preview-b`，由 UI Reviewer 双端截图对比后再拍板。
- **通宵冲刺必须设「有界预算 + 硬门禁」**：不要抛一句模糊的「优化一下仪表盘」就去睡觉；先在 `DONE.md` 写死可执行验证条件（如 4 个路由返回 200、390px 零横向滚动、`pnpm test` 退出码为 0），预算先设 4–8 小时，中途可通过 `PROGRESS.md` 随时纠偏而无需重置上下文。
- **规避 Responses API 的 3 个静默踩坑点**：
  1. 切勿传 `effort: "none"`（合法值仅为 `low` / `medium` / `high` / `xhigh` / `max`，传 `"none"` 直接报错 HTTP 400）；
  2. 使用 `persistent` 模式时**严禁**同时传固定 `reasoning.effort`（必须省略），且必须开启 `background=True` 并传入 `tools=[{"type": "clock"}]`；
  3. 移除已废弃的 `mode: "pro"`，勿使用不支持的 `service_tier: "ultrafast"`（改用 `"fast"` 或省略）。

---

## 第二部分：文章中文全文翻译

# GPT-6.3 Astra Agent 工程实战全教程：搭建属于你的 AI 开发团队

**12 月 11 日，OpenAI 正式发布了 GPT-6.3 Astra，用 AI 构建软件的工作流从此彻底换挡进入了一个全新维度。**

OpenAI 直接用这款模型本身制作了它的官方发布宣传片，将付费套餐的使用额度提升了 3 倍，并带来了 **1,050,000 token 上下文窗口**、**原生音频与视频审阅能力**，以及 Codex 内置的 **24 小时 Persistent（持久化）模式**。

![方形资料图片](./images/figure-01.jpg)
*OpenAI（@OpenAI）· 12 月 11 日*
*GPT-6.3 Astra 能够端到端构建此前任何模型都无法做到的事物。*
*包括这支宣传视频本身。*
*它在编程、视觉设计与专业工作领域树立了新前沿——同时也是过程中更出色的协作者。*
*今日起面向 Plus、Pro 和 Business 用户陆续推出，用量额度较前代提升 3 倍……*
*（3,782 回复 · 1.6 万转发 · 9.2 万点赞）*

**Sam Altman** 在发布之夜罕见地发出了一条极其直白的消息：

> **「GPT-6.3 Astra 来了！请原谅我们上一版模型。我们彻底杀回来了。团队这次真的做炸了。」**

![Figure 2](./images/figure-02.jpg)
*Sam Altman（@sama）· 12 月 11 日*
*GPT-6.3 Astra 来了！*
*请原谅我们上一版模型。我们彻底杀回来了。团队这次真的做炸了。*
*它自己做了自己的发布视频，我爱死了。*
*引用 OpenAI（@OpenAI）· 12 月 11 日：GPT-6.3 Astra 能够端到端构建此前任何模型都无法做到的事物。包括这支视频本身。它在编程、视觉设计与专业工作领域树立了新前沿——同时也是过程中更出色的协作者。今日起推出，Plus、Pro 和 Business 用量额度提升 3 倍……*
*（2,677 回复 · 4,372 转发 · 5.8 万点赞）*

然而，90% 的人依然在打开一个空白聊天窗口、粘贴从旧模型攒下来的老规矩，然后在二十分钟内烧光自己一整周的额度。

只要你把 Codex 正确编排起来，GPT-6.3 Astra 就能直接在你的代码仓库里运行一支高度专注的 **4 角色开发团队**：负责划定里程碑范围的 **架构师（Architect）**、交付干净 Diff 的 **构建者（Builder）**、在 Chromium 中检查实时桌面端与移动端截图的 **UI 审查员（UI Reviewer）**，以及在交付前强制执行每一道测试门禁的 **QA 验收员（QA Verifier）**。

今晚你只需 15 分钟就能搭好这整套 7 文件目录，在睡觉前启动你的第一次通宵冲刺。

> 开始之前，欢迎关注我获取完整视频实操演示与每周 Agent 工程实战手册：
> YouTube：[https://www.youtube.com/@beamnxw](https://www.youtube.com/@beamnxw)
> Substack：[https://substack.com/@beamnxw](https://substack.com/@beamnxw)

**收藏这篇文章，或者直接把链接粘贴进 Codex。以下是完整的 9 步实战课程：**

- **Step 01**：更新 Codex 并确认你真正运行在 `gpt-6.3-astra` 上
- **Step 02**：配置三车道模型路由，让你的用量额度撑满整周
- **Step 03**：结合 OpenAI 官方 3 条 Codex 法则，编写精简版 `AGENTS.md`
- **Step 04**：设计你的 4 角色 AI 开发团队架构
- **Step 05**：用 1 条提示词在 90 秒内自动生成整套脚手架
- **Step 06**：为团队装上 Playwright「眼睛」与视觉自检能力
- **Step 07**：在 Persistent（∞）模式下启动你的首次通宵冲刺
- **Step 08**：今晚就能复制粘贴直接跑的 3 套团队实战任务
- **Step 09（进阶加餐）**：通过 Responses API 无头自动化运行你的 24 小时团队

### Step 01：更新工具栈并切换至 GPT-6.3 Astra

在动手改任何提示词或 Skill 之前，先确认你跑的确实是新模型。旧的 ChatGPT 和 Codex 会话线程可能会继续锁定在 `gpt-6.2-astra` 上。

OpenAI Codex 负责人 Thibault Sottiaux 已经确认：只要你更新了桌面端应用或 CLI，付费套餐（Plus、Pro、Business）在首发时就自带相较前代 Astra 模型 **3 倍更高的使用额度**。

![Figure 3](./images/figure-03.jpg)
*Tibo（@thsottiaux）· 12 月 11 日*
*我们发布 GPT-6.3 Astra 时，为付费套餐提供了相较前代 Astra 模型 3 倍的使用额度。*
*更新桌面应用或 CLI 即可使用。同时带来了全新的 Persistent（持久化）模式，在该模式下 GPT-6.3 Astra 会走得更深、探索更多，甚至能为你最棘手的任务持续工作数天。*
*引用 OpenAI Developers（@OpenAIDevs）· 12 月 11 日：GPT-6.3 Astra 是我们面向编程、专业工作与设计的新一代旗舰模型。它更擅长理解你的意图、遵循你的指令并解释自身工作，同时原生理解音频与视频。GPT-6.3 Astra 是我们迄今最快的前沿模型……*
*（1,004 回复 · 913 转发 · 1.1 万点赞）*

**依次执行以下四项检查：**

1. **更新 Codex CLI**：运行 `npm i -g @openai/codex`（需 `0.177.1` 或更新版本）。如需通过 Homebrew 或源码安装，请查阅 [openai/codex 仓库](https://github.com/openai/codex)。
2. **开启全新会话线程**：确认模型选择器显示为 `GPT-6.3 Astra`。
3. **核对精确规格参数**：根据 [GPT-6.3 Astra 模型文档](https://developers.openai.com/api/docs/models/gpt-6.3-astra) 与[官方发布博文](https://openai.com/index/introducing-gpt-6-3-astra/)，`gpt-6.3-astra` 拥有 **1,050,000 token 上下文窗口**（最高 922,000 输入 token）、**128,000 最大输出 token**、**2026 年 5 月 18 日**知识截止日期，并支持原生音频与 Agent 式视频输入。
4. **迁移既有项目**：运行 OpenAI 在[迁移指南](https://developers.openai.com/api/docs/guides/latest-model/gpt-6.3-astra)中给出的官方命令：

```plaintext
$openai-docs migrate this project to gpt-6.3-astra
```

![方形资料图片](./images/figure-04.jpg)
*OpenAI Developers（@OpenAIDevs）· 12 月 11 日*
*GPT-6.3 Astra 是我们面向编程、专业工作与设计的新一代旗舰模型。*
*它更擅长理解你的意图、遵循你的指令并解释自身工作，同时原生理解音频与视频。*
*GPT-6.3 Astra 是我们迄今最快的前沿模型……*
*（400 回复 · 1,762 转发 · 1.2 万点赞）*

### Step 02：将团队分配到 3 条路由车道，让额度更耐用

在微小改动上开满最大推理强度，会极快榨干你的每周额度。OpenAI 的[模型选择指南（Model Selection Guide）](https://developers.openai.com/api/docs/guides/model-selection)恰好可以映射为一套清晰的「三车道」分工方案：

- **车道 1：快速常规任务（`gpt-6.2-sol`）**——用于代码格式化、样板脚本以及小型 PR 修复。
- **车道 2：日常主力开发（`gpt-6.3-astra`，`medium` 推理强度）**——用于跨文件功能开发、调试、UI 构建与代码审查。
- **车道 3：通宵长程冲刺（`gpt-6.3-astra` Persistent `∞`）**——用于耗时数小时的代码迁移、大型重构与完整应用构建。

发布首周的真实社区实测，足以证明 `medium` 档位有多能打。[@shownotover](https://x.com/@shownotover) 在 20 美元 Codex 套餐下用 `medium` 档测试 `gpt-6.3-astra`，跑出了 **340 万 tokens** 的工作量；[@TokenGremlin](https://x.com/@TokenGremlin) 则在 50 分钟内做出了一款可玩的 3D 游戏，只消耗了 200 美元 Pro 套餐额度的 **2%**。

![Figure 5](./images/figure-05.jpg)
*shownotover（@shownotover）· 12 月 12 日*
*🚨 我在 20 美元的 Codex 套餐上测试了 GPT-6.3 Astra*
*我使用的是 medium 推理强度*
*我原本以为只能用大约 20 分钟*
*结果我得到了：*
*- 340 万 tokens！！！！！*
*- 仅消耗了每周额度的 3%！！*
*- 相当于 2 美元的 API 用量*
*- 整整 40 分钟的工作时长！！！！*
*这简直彻底改变了游戏规则！！！*
*我可以用 GPT-6.3 Astra 完成整个……*
*引用 shownotover（@shownotover）· 12 月 11 日：不！！！！GPT-6.3 Astra 没能打败 Fable 5.2！！！Anthropic 连续第三年守住王座！！！我原本抱了那么大希望！！*
*（96 回复 · 51 转发 · 1,223 点赞）*

![Figure 6](./images/figure-06.jpg)
*Token Gremlin（@TokenGremlin）· 12 月 12 日*
*我彻底说不出话了。GPT-6.3 Astra 只用 50 分钟就做出了这款游戏，而且只花掉了 200 美元 Pro 套餐额度的 2%。*
*一座暴风雨中饱受战火摧残的欧洲城市、燃烧的车辆、体积雾、实时反射，还有带着 19 根骨骼程序化动画骨架的丧尸群。*
*Astra……*
*（470 回复 · 963 转发 · 8,821 点赞）*

请始终将 `medium` 作为默认档位；把 `high`、`xhigh`、`max` 和 `Persistent ∞` 留给范围清晰、且配有自动化测试护航的大里程碑。

### Step 03：用 OpenAI 官方 3 条 Codex 法则写一份精简版 `AGENTS.md`

如果你是从老模型那里复制粘贴了一份长达 400 行的 `AGENTS.md`，今天就把它们瘦身吧。

OpenAI 工程师 Eric Lim（[@ericlim](https://x.com/@ericlim)）在发布当天结合[提示词最佳实践（Prompting Best Practices）](https://developers.openai.com/api/docs/guides/latest-model#prompting-best-practices)与[《重新思考面向 GPT-6 Astra 的 Skills 与提示词》](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra)分享了四条核心建议：

1. **剥离从旧模型不断堆砌下来的遗留指令，同时保留关键架构约定与安全边界。**
2. **聚焦于期望的结果、约束条件与验收标准，把具体实现步骤交给 Codex 自主决策。**
3. **鼓励 Astra 在任务范围内质疑假设、深挖故障根因并测试替代方案。**
4. **默认从 `medium` 推理强度起步，仅在复杂度确实需要时再往上调档。**

![Figure 7](./images/figure-07.jpg)
*eric（@ericlim）· 12 月 12 日*
*充分发挥 6.3 Astra 实力的几条建议：*
*- 重新审视你的 AGENTS.md 和既有提示词。移除从旧模型积累下来的多余指令，保留重要的架构约定与安全边界。*
*- 聚焦于期望的结果、相关……*
*（卡片链接：Using GPT-6.3 | OpenAI API，来自 developers.openai.com）*
*（27 回复 · 58 转发 · 745 点赞）*

根据 [ChatGPT AGENTS.md 文档](https://learn.chatgpt.com/docs/agent-configuration/agents-md)与 [agentsmd/agents.md](https://github.com/agentsmd/agents.md)，Codex 会自顶向下合并指令，总上限为 32 KiB：顺序为 `~/.codex/AGENTS.md`（全局）→ `<repo-root>/AGENTS.md`（仓库根目录）→ 嵌套子目录中的 `AGENTS.md`。

务必把发布周公开分享的 **OpenAI 自家 Codex 系统提示词中的 3 条原版法则**加进去：

![Figure 8](./images/figure-08.jpg)
*Vox（@Voxyz_ai）· 12 月 12 日*
*强烈建议把 OpenAI 自家 Codex 系统提示词里的这 3 条规则加到你的 AGENTS.md 里。*
*OpenAI 刚刚在全新的 GPT-6.3 Astra 指南中公开了它们，专门治理运行中途轻易妥协、卡死停摆或突然失联的 Agent。*
*关于面对质疑（On pushback）：*
*「当用户质疑你的工作时，根据事实依据评估反馈……」*
*（28 回复 · 53 转发 · 800 点赞）*

直接把下面这份干净利落的 `AGENTS.md` 模板放进你的仓库根目录：

```markdown
# Project AGENTS.md

## Stack & Commands
- Package manager: pnpm (never use npm or yarn)
- Dev server: pnpm dev
- Lint & typecheck: pnpm lint && pnpm typecheck
- Tests: pnpm test
- Build: pnpm build

## Team Execution Rules (OpenAI Codex Core)
1. On pushback: When the user challenges your work, evaluate the feedback on its merits. If your reasoning still holds, defend it. If you're unsure, investigate further. If you were wrong, acknowledge the specific mistake and correct it.
2. On blockers: If your chosen approach creates an obstacle causing you to stop or pause work, change your approach within the task scope and continue unless the user's instructions, an applicable policy, or a genuine technical dependency independently requires that condition.
3. On long runs: During ongoing work, aim to send a brief commentary update roughly every 60 seconds. Send the update at a natural time after the step you are working on. Then carry on with the task.

## Hard Boundaries
- Never read or print .env files, API keys, or credentials.
- Never run destructive database resets, force pushes, or external deploys without user confirmation.
- Stay inside repo scope. If an external call fails twice, log it in PROGRESS.md and use a testable mock.
- Leave lint, typecheck, and relevant tests green before handoff.
```

> **译注（三条核心执行法则中文含义）**：
> 1. **面对质疑（On pushback）**：当用户质疑你的工作时，按事实论据评估反馈；若你的推理依然成立，则据理力争；若不确定，进一步调查；若确实错了，承认具体错误并立即修正。
> 2. **遇到阻塞（On blockers）**：若你选定的方案制造了障碍导致工作停滞或暂停，应在任务范围内更换方案继续推进，除非用户指令、适用策略或真实的技术依赖独立要求保持该条件。
> 3. **长程运行（On long runs）**：持续执行期间，争取大约每 60 秒在当前步骤自然结束的节点发送一条简短进度说明，然后继续推进任务。

如果你想清理一份已有的 `AGENTS.md`，直接在 Codex 里运行这条审计提示词：

```plaintext
Audit AGENTS.md and .agents/skills/ against OpenAI's GPT-6.3 Astra guidance:
- shorten skill triggers so each loads only when strictly relevant
- remove redundant reminders to run tests or read docs before every edit
- replace vague rules with explicit forbidden actions and exact verify commands
Propose a minimal diff and ask before deleting any security rule.
```

### Step 04：架构你的 4 角色 AI 开发团队

把规划、写代码、UI 审查和最终 QA 全塞进一个巨型提示词里，只会拖慢持续数小时的长程运行。利用 Codex 的 Skills 和 `/subagents`，把你的仓库拆分为 **4 个专注的角色**：

![Figure 9](./images/figure-09.jpg)

在你的项目根目录创建下面这个精确的 **7 文件结构**：

```plaintext
your-project/
  AGENTS.md
  DONE.md
  PROGRESS.md
  .agents/
    skills/
      architect/SKILL.md
      builder/SKILL.md
      ui-reviewer/SKILL.md
      qa-verifier/SKILL.md
```

![Figure 10](./images/figure-10.jpg)

遵循 OpenAI 官方的 [openai/skills 目录规范](https://github.com/openai/skills)，每个 `SKILL.md` 都使用紧凑精准的触发描述，确保 Codex 只加载当前活跃角色的规则：

**角色 1：架构师 Architect（`.agents/skills/architect/SKILL.md`）**

```markdown
---
name: architect
description: Trigger when scoping a feature, refactoring modules, or writing DONE.md before code edits begin.
---

# Architect
Read entry points, types, and existing tests before proposing edits.
Break work into testable milestones and write measurable checks into DONE.md.
Define file ownership boundaries for Builder and list edge cases.
```

**角色 2：构建者 Builder（`.agents/skills/builder/SKILL.md`）**

```markdown
---
name: builder
description: Trigger when writing code, fixing bugs, or executing milestones defined in DONE.md.
---

# Builder
Follow AGENTS.md commands and Architect boundaries strictly.
Ship minimal, clean diffs and reuse existing project helpers.
Run unit tests and typecheck per milestone; log updates to PROGRESS.md every 30m.
```

**角色 3：UI 审查员 UI Reviewer（`.agents/skills/ui-reviewer/SKILL.md`）**

```markdown
---
name: ui-reviewer
description: Trigger after frontend edits to inspect live desktop/mobile screenshots and browser console logs.
---

# UI Reviewer
Open target routes in Playwright MCP at 1440x900 (desktop) and 390x844 (mobile).
Capture screenshots, inspect console errors, spacing, contrast, and overflow.
Fix visual bugs directly and capture fresh verification screenshots.
```

**角色 4：QA 验收员 QA Verifier（`.agents/skills/qa-verifier/SKILL.md`）**

```markdown
---
name: qa-verifier
description: Trigger before final handoff to verify every DONE.md check, run full suites, and audit git diff.
---

# QA Verifier
Audit git status and git diff against AGENTS.md boundaries.
Run lint, typecheck, build, and full tests from scratch.
Mark DONE.md items PASS only with observed command output; log failures with exact repro steps.
```

**利用 `/subagents` 进行并行方案测试**

Codex 可以并行拉起彼此隔离的子 Agent，并在完成后向主线程汇报。在 Codex CLI 中运行 `/subagents` 即可查看或切换子线程。

当你对两套设计或架构方案举棋不定时，可以照搬 [@p_rabtsevich](https://x.com/@p_rabtsevich) 在一周跑了 617 个子 Agent 后总结的工作流：把方案 A 和方案 B 分别交给不同的子 Agent，然后并排审阅两套真实运行效果。

![Figure 11](./images/figure-11.jpg)
*Pavel Rabtsevich（@p_rabtsevich）· 12 月 12 日*
*回复 @p_rabtsevich*
*那一周我一共跑了 617 个 subagent*
*如果你在两个点子之间纠结不下，可以直接让 Astra 把两个想法分别交给不同的 Agent，然后把两个版本并排展示给你看*
*我发现只要真正亲眼看到成品，做决定就容易太多了*
*（2/5 · 1 回复 · 2 转发 · 17 点赞）*

### Step 05：一条提示词 90 秒自动搭好脚手架

在你的仓库根目录用 GPT-6.3 Astra（`medium` 推理强度）打开 Codex，直接粘贴下面这条提示词，即可自动生成全部 7 个文件：

```plaintext
Set up a 4-role AI development team in this repo for GPT-6.3 Astra.

First inspect the repo files (package.json, pyproject.toml, Cargo.toml, or config) to detect the stack. Then ask me 3 short questions in one message and wait:
1. Main goal for this repo over the next 7 days?
2. Exact build, lint, and test commands that must pass before handoff?
3. Any protected files, folders, or actions never to run automatically?

After I reply, create these files tailored to my repo:
- AGENTS.md (include OpenAI's 3 core Codex rules: On pushback, On blockers, On long runs, plus stack commands and boundaries)
- DONE.md (template with Outcome, Automated Checks, Visual Checks, Out of Scope)
- PROGRESS.md (table with Timestamp, Milestone, Status, Next Step)
- .agents/skills/architect/SKILL.md
- .agents/skills/builder/SKILL.md
- .agents/skills/ui-reviewer/SKILL.md
- .agents/skills/qa-verifier/SKILL.md

Keep every file concise and show me the final tree and wired commands.
```

### Step 06：给你的团队装上真正的「眼睛」（Playwright MCP + 音视频理解）

像 [@theo](https://x.com/@theo) 这样的开发者已经盛赞过 GPT-6.3 Astra 产出的 UI 极其精致——关键原因之一正是模型能够亲自从视觉上验证自己的输出。

![Figure 12](./images/figure-12.jpg)
*Theo - t3.gg（@theo）· 12 月 11 日*
*我到现在还是想不通，这个模型怎么能他妈的这么擅长设计。*
*引用 Theo - t3.gg（@theo）· 12 月 11 日（回复 @ignaciojb）：它在设计上简直是降维屠杀。*
*（328 回复 · 378 转发 · 5,167 点赞）*

OpenAI 开发者体验工程师 Dominik Kundel（[@dkundel](https://x.com/@dkundel)）仅用一条 6 小时预算的 Persistent 提示词，就从零交付了一整套自定义渲染器——秘诀就是让 Astra 自己检查渲染出来的每一帧画面，并自主修复视觉 Bug。

![Figure 13](./images/figure-13.jpg)
*dominik kundel（@dkundel）· 12 月 12 日*
*这是用 GPT-6.3 Astra 的 Persistent 模式、6 小时预算，仅靠一条提示词跑出来的成果。整个渲染器完全从零编写。*
*👇 完整提示词 👇*
*你能渲染一段 40 秒的视频吗？内容是在稀疏的森林里驾车行驶，从车内司机的第一人称视角拍摄。阳光正……*
*（68 回复 · 159 转发 · 1,460 点赞）*

使用微软开源的 [playwright-mcp](https://github.com/microsoft/playwright-mcp)，只需一条命令就能给你的 **UI Reviewer** 装上实时浏览器视觉：

```bash
codex mcp add playwright -- npx @playwright/mcp@latest
```

配置完成后，UI Reviewer 就能在真实的 Chromium 浏览器里打开你的应用、检查控制台报错、截取桌面端（`1440x900`）与移动端（`390x844`）截图，并在交付前把错乱的布局直接修好。

面对录屏形式的 Bug 报告或用户访谈录音，GPT-6.3 Astra 同样原生支持视频与音频处理（`video_read` 与 `input_audio`），详见官方[视频理解指南（Video Understanding Guide）](https://developers.openai.com/api/docs/guides/tools-video-understanding)。直接把一段 `.mp4` 录屏拖进 Codex，就能让 Builder 精准复现出问题发生的那个时间戳。

### Step 07：在 Persistent（∞）模式下启动你的首次通宵冲刺

在 Codex App 或 ChatGPT Desktop 中，点击推理强度滑块旁边的 **无穷大按钮（∞）**（或输入 `/persistent`）。正如 [@OpenAIDevs](https://x.com/@OpenAIDevs) 与 Codex 工程师 Eric Provencher（[@pvncher](https://x.com/@pvncher)）在发布当天介绍的那样，Persistent 模式可持续连续运行最长 24 小时，不断验证假设并自我纠错，直到你的所有检查项全部通过。

![方形资料图片](./images/figure-14.jpg)
*OpenAI Developers（@OpenAIDevs）· 12 月 11 日*
*回复 @OpenAIDevs*
*借助 Codex 与 API 中全新的 Persistent 模式，你可以设定一个截止时间，或者让 GPT-6.3 Astra 不间断工作直至任务彻底完成。*
*你可以用它迁移大型代码库、模拟数千种用户使用你应用的方式，或者承接那些原本会让你熬一整夜的项目……*
*（51 回复 · 74 转发 · 750 点赞）*

![Figure 15](./images/figure-15.jpg)
*eric provencher（@pvncher）· 12 月 11 日*
*用 Astra 6.3 体验 Persistent 模式之前先读读这篇！这是一种取代 Goal Mode 的全新工作方式，面对开放式任务时它可以无限期地持续推进！*
*拿它去挑战你最具野心、最有创意的任务吧！*
*（卡片链接：Long-running work | ChatGPT Learn，来自 learn.chatgpt.com）*
*（36 回复 · 104 转发 · 1,104 点赞）*

遵循 OpenAI 官方[长程工作文档（Long-Running Work docs）](https://learn.chatgpt.com/docs/long-running-work)里的这四条铁律，确保你一觉醒来看到的是真正能用的成品代码：

![Figure 16](./images/figure-16.jpg)

1. **先把硬检查项写进 `DONE.md`**：把*「优化一下仪表盘」*这类含糊提示，替换成可测试的明确门禁（*「4 个路由全部返回 200、390px 宽度下零横向滚动、`pnpm test` 退出码为 0」*）。
2. **每 30 分钟记录一次 `PROGRESS.md`**：即便半夜因为额度限制暂停运行，你也能一眼看清已经稳妥落袋的里程碑进度。
3. **设定有界时间预算**：初期先从 4 到 8 小时起步，对标 [@dkundel](https://x.com/@dkundel) 的 6 小时渲染器构建，或 [@clairevo](https://x.com/@clairevo) 的 12 小时清理 25 万行代码实战。
4. **中途纠偏而不重置**：在笔记本或手机上查看 `PROGRESS.md`，直接针对当前活跃里程碑发一条简短纠正指令即可。

![Figure 17](./images/figure-17.jpg)
*claire vo 🖤（@clairevo）· 12 月 11 日*
*回复 @clairevo*
*当然我也干了真正的硬核工程活，包括让 gpt-6.3 + codex persistent 模式连跑 12 小时，直接从我的代码库里刨掉了 250,000 行冗余代码*
*（4 转发 · 79 点赞）*

### Step 08：今晚就能复制粘贴直接跑的 3 套团队实战任务

**任务 1：端到端交付一个 MVP 功能或落地页**

```plaintext
Run our 4-role team (Architect -> Builder -> UI Reviewer -> QA Verifier) to ship [FEATURE OR PAGE].

Outcome:
- [User flow, routes, and visual layout]
- Responsive at 1440px desktop and 390px mobile

Constraints:
- Follow AGENTS.md inside [target directories]. Do not alter DB schemas or auth routes without asking.

Verification (write to DONE.md first):
- pnpm lint, pnpm typecheck, and pnpm build exit 0
- Playwright MCP screenshots show 0 console errors on desktop and mobile
- Regression tests cover the happy path and 2 edge cases

Log PROGRESS.md every 30 minutes. Report exact command outputs and screenshot paths when all checks pass.
```

**任务 2：通宵仓库大扫除与死代码清理**

```plaintext
Run Architect, Builder, and QA Verifier on a [6-hour] budget.

Outcome:
- Find unused files, dead exports, duplicate helpers, and outdated packages across [src/].
- Remove dead code safely in staged batches, running tests after each module.

Constraints:
- Verify dynamic imports, CI scripts, and config references before deleting anything. Never touch .env files.

Verification:
- Full test suite passes after every batch and at final handoff
- Removed line count and build delta logged in PROGRESS.md
```

**任务 3：并行 A/B 原型对决**

```plaintext
Use Codex subagents to build two competing implementations for [COMPONENT OR FLOW] side by side.

Subagent A (route /preview-a): [Minimal fast server-rendered version]
Subagent B (route /preview-b): [Interactive client-rich version]

Rules:
- Both must pass typecheck and render cleanly.
- UI Reviewer captures Playwright screenshots of both at 1440x900 and 390x844.
- Return a side-by-side summary (tradeoffs, bundle impact, screenshot paths) so I can pick the winner.
```

### Step 09（进阶加餐）：通过 OpenAI Responses API 自动化运行你的 24 小时团队

如果你想从 CI/CD 流水线或 Python 脚本中触发 24 小时持续任务，请使用 [Persistent Reasoning API](https://developers.openai.com/api/docs/guides/persistent-reasoning) 与[推理指南（Reasoning Guide）](https://developers.openai.com/api/docs/guides/reasoning)。Persistent 模式要求开启 `background=True`、挂载 `tools=[{"type": "clock"}]`，并且**省略固定的 `reasoning.effort` 参数**：

```python
from openai import OpenAI

client = OpenAI()

response = client.responses.create(
    model="gpt-6.3-astra",
    background=True,
    tools=[{"type": "clock"}],
    reasoning={"experimental": {"persistent": {"deadline": "24h"}}},
    input=(
        "Follow AGENTS.md and DONE.md in this repo. "
        "Refactor the billing webhook handler, add regression tests, "
        "and log milestones to PROGRESS.md."
    ),
)

print(response.id, response.status)
```

务必避开 [GPT-6.3 Astra 迁移文档](https://developers.openai.com/api/docs/guides/latest-model/gpt-6.3-astra)与[更新日志（Changelog）](https://developers.openai.com/api/docs/changelog)中提到的 **3 个静默 API 陷阱**：

1. **切勿传入 `effort: "none"`**：合法档位只有 `low`、`medium`、`high`、`xhigh`、`max`，传入 `"none"` 会直接抛出 HTTP 400 错误。
2. **切勿同时组合 `reasoning.effort` 与 `persistent`**：在持久化调用中必须省略固定的 effort 字段。
3. **移除 `mode: "pro"` 与 `service_tier: "ultrafast"`**：`mode` 参数已被彻底移除，而 `"ultrafast"` 不受支持（请改用 `"fast"` 或直接省略）。

如果需要在同一条流水线里实现自动化音视频审计，可以参照[音频理解指南（Audio Understanding Guide）](https://developers.openai.com/api/docs/guides/audio-understanding)，将 `gpt-6.3-astra` 与原生 `input_audio` 组合使用。

### 你的今晚启动清单（15 分钟开跑）

1. 运行 `npm i -g @openai/codex`，并打开一个全新的 GPT-6.3 Astra（`medium`）会话。
2. 添加 Playwright MCP：`codex mcp add playwright -- npx @playwright/mcp@latest`。
3. 粘贴 **Step 05 自动脚手架提示词**，一键生成全部 7 个文件。
4. 从 **Step 08** 里选一个任务，在 `DONE.md` 里写好 3 条验收检查，点下 **∞**，让你的 AI 团队通宵交付。

**收藏这篇文章**，让每一份模板和提示词都触手可及；或者直接把链接贴进 Codex，今晚就把你的仓库编排妥当。

欢迎关注我获取更多 Agent 工程深度拆解、实操视频演示与每周手册：

- YouTube：[https://www.youtube.com/@beamnxw](https://www.youtube.com/@beamnxw)
- Substack：[https://substack.com/@beamnxw](https://substack.com/@beamnxw)
- X：[@beamnxw](https://x.com/beamnxw)

![Figure 18](./images/figure-18.png)

---

## 第三部分：评论区总结内容

### 元信息与采样说明

- **原帖链接**：https://x.com/beamnxw/status/2132619201038680210
- **原作者**：beamnxw（[@beamnxw](https://x.com/beamnxw)）
- **采样视图与数量**：合并「相关（Relevance，31 条）」与「最近（Recency，30 条）」双视图去重后，共获得 **31 条** 有效公开评论（未触达 100 条采样上限，全量覆盖）。
- **评论时间跨度（UTC）**：`2026-12-14T23:33:55.000Z` 至 `2026-12-18T19:47:33.000Z`

---

### 总体概览与情绪分布

**一句话核心结论**：评论区整体呈现高度正向与实战跃跃欲试的氛围——读者不仅盛赞 GPT-6.3 Astra 的编码与长程执行能力，更对「给 `AGENTS.md` 做减法」和「直接粘贴文章链接让 Codex 自举搭建环境」等工程细节产生强烈共鸣，同时也有少数理性声音呼吁看到硬核基准测试数据。

**精确分类统计（共 31 条，复核确认 0 条疑似引流/币圈/卖号广告，已剔除 0 条）**：

| 分类 | 数量 | 占比 | 说明 |
| --- | ---: | ---: | --- |
| 实质人类讨论 | 20 | 64.5% | 涵盖工作流实测共鸣、分发机制肯定、模型口碑与基准测试质疑 |
| 简短互动 / 表情 / 打卡 | 7 | 22.6% | 短句点赞、收藏指令（`@TwosApp save`）及零星吐槽 |
| AI Bot / 工具召唤指令 | 3 | 9.7% | 均为中文用户召唤 `@bot` 总结或转发文章 |
| 原作者回复 | 1 | 3.2% | 同步 GPT-6.3 Astra 限时免费 3 天动态 |
| 疑似引流广告（已剔除） | 0 | 0.0% | 人工复核全部评论，未见营销引流或垃圾推广 |

```mermaid
flowchart LR
    A["双视图去重采样<br/>共 31 条有效评论"] --> B["实质人类讨论<br/>20 条 · 64.5%"]
    A --> C["简短互动与收藏<br/>7 条 · 22.6%"]
    A --> D["AI Bot 总结召唤<br/>3 条 · 9.7%"]
    A --> E["原作者官方补充<br/>1 条 · 3.2%"]
    A --> F["疑似引流广告<br/>0 条 · 0.0%"]

    B --> B1["正向认可与实操收藏<br/>18 条"]
    B --> B2["求证基准 / 审美疲劳<br/>2 条"]
```

---

### 原作者官方补充

- **限时免费试用通知**：[@beamnxw](https://x.com/beamnxw) 于 2026-12-18 在评论区补充了一条高价值更新——「**GUYS, GPT 6.3 Astra FREE for 3 days**」（[原评](https://x.com/beamnxw/status/2133998181637603568)，♥1）。这一限时免费窗口让尚未升级付费订阅的开发者也能零成本体验文中的 Codex 多角色团队与 Persistent 模式。

---

### 核心讨论主题归类

#### 1. 工作流重构与「`AGENTS.md` 做减法」的实战共鸣
多位已经深度使用多代编程模型的开发者，对本文的方法论——特别是精简旧规则、以角色拆分替代大杂烩提示词——给出了直接的实践印证：
- **删减旧规则比堆砌更有效**：[@helicerat0x](https://x.com/helicerat0x) 现身说法，称自己的 `AGENTS.md` 横跨三代模型越积越厚，结果「给它做减法解决的问题比不断加规则还要多」（[原评](https://x.com/helicerat0x/status/2132828521320091791)，♥2），直接呼应了文章 Step 03 的核心建议。
- **改变使用范式**：[@ClientFox](https://x.com/ClientFox) 表示 GPT-6.3 Astra 本身就已经强到吓人（「is menace」），但这篇文章真正改变了自己驾驭它的方式（[原评](https://x.com/ClientFox/status/2132630649911537786)，♥2）。
- **单套配置拉起完整团队**：[@shikamarutsai](https://x.com/shikamarutsai) 对「用一套 7 文件配置即可组建一整个开发团队（a whole dev team from one setup）」的范式感到惊叹（[原评](https://x.com/shikamarutsai/status/2132623838391513436)，♥4）。
- **强落地意愿**：[@GeniusPothead](https://x.com/GeniusPothead) 表示已收藏留待周末亲测这次工作流升级（[原评](https://x.com/GeniusPothead/status/2132927900550832457)），[@slash1sol](https://x.com/slash1sol) 也明确表态一定会照着实操（[原评](https://x.com/slash1sol/status/2132620129519247757)，♥1）。

#### 2. 「把文章直接贴给 Codex 自举」的新型分发巧思
- [@starmexxx](https://x.com/starmexxx) 敏锐地捕捉到了文章的交互设计亮点——「把文章链接直接贴进去让 Codex 自动完成环境搭建，比丢一个 GitHub 仓库链接是更聪明的分发方式」（[原评](https://x.com/starmexxx/status/2132810005598359947)，♥1）。这代表了一种面向 Agent 时代的新趋势：技术文档本身就是可执行的初始化脚手架。

#### 3. 对 GPT-6.3 Astra 模型实力的高口碑与社区热度
评论区对 GPT-6.3 Astra 本身的评价呈现压倒性好评，高赞评论几乎都聚焦在模型代差级别的体感提升上：
- [@kobaHUB](https://x.com/kobaHUB) 留下本帖最高赞评论（♥10），盛赞「astra 6.3 强得离谱，太喜欢这版了」（[原评](https://x.com/kobaHUB/status/2132634812011978772)）。
- [@shmidtqq](https://x.com/shmidtqq) 直接将其称为「目前最强模型（strongest model for now）」（[原评](https://x.com/shmidtqq/status/2132628486066209233)，♥1）。
- [@bckfv_eth](https://x.com/bckfv_eth) 认为 GPT-6.3 Astra 是真正改变游戏规则的作品（[原评](https://x.com/bckfv_eth/status/2132726750606246241)，♥1），[@gippp69](https://x.com/gippp69) 则感叹它正处于社区热议的风口浪尖（[原评](https://x.com/gippp69/status/2132738207712440477)，♥2）。

#### 4. 理性质疑：先看基准测试、对营销感与频繁更新的抵触
在整体热捧之外，评论区也保留了健康的冷静声音：
- **呼吁硬核基准数据**：[@fluixoo](https://x.com/fluixoo) 指出文章的视觉展示（赛车镜头）确实把速度感拉满了，但自己更希望先看到客观的 benchmark 评测数据（[原评](https://x.com/fluixoo/status/2132788022714535983)，♥3）。
- **对长文营销感的即时免疫**：[@Forhanix](https://x.com/Forhanix) 坦言「在 X 上刷到后直接关掉了标签页」（[原评](https://x.com/Forhanix/status/2132841424647553527)，♥1）。
- **升级疲劳吐槽**：在简短互动中，[@SpartanDraco](https://x.com/SpartanDraco) 简短吐槽「fuck update」（[原评](https://x.com/SpartanDraco/status/2132974732068655498)），折射出开发者对工具链和模型高频迭代所产生的疲惫感。

#### 5. 高收藏价值与跨语种（中文社区）关注
- 多位老读者和开发从业者将本文评为「真干货（real alpha）」（[@rvaniaaaa](https://x.com/rvaniaaaa)，[原评](https://x.com/rvaniaaaa/status/2132623260919517364)，♥2）和「详尽宝藏指南」（[@monokern](https://x.com/monokern)，[原评](https://x.com/monokern/status/2132624075189059695)，♥2；[@marvin_x1](https://x.com/marvin_x1)，[原评](https://x.com/marvin_x1/status/2132782656656134347)，♥1；[@kiira7094](https://x.com/kiira7094)，[原评](https://x.com/kiira7094/status/2132745906625863779)，♥1）。
- 中文读者参与度突出：除 [@EeAkkzdtv](https://x.com/EeAkkzdtv)（[原评](https://x.com/EeAkkzdtv/status/2133005042517201242)）与 [@QingZai46511](https://x.com/QingZai46511)（[原评](https://x.com/QingZai46511/status/2133144472318063058)）直接留言赞赏外，还有 3 位用户（`@Dicky0727`、`@chengyilin100`、`@tendersun_`）通过 `@bot` 请求中文总结，外加 `@da5is` 使用 `@TwosApp save` 收藏归档，说明本文非常适合转化为结构化中文研读手册。

---

### 实操建议与共识提炼

1. **优先给现有 `AGENTS.md` 瘦身，再谈加规则**：社区实战反馈（`@helicerat0x`）与 OpenAI 官方建议完全一致——升级到 GPT-6.3 Astra 后，第一步应清理历史模型遗留的冗长防御性提示词，只保留架构约定、明确命令与安全红线。
2. **用「自举提示词」替代手动复制粘贴**：参考 `@starmexxx` 认可的分发思路，直接在项目根目录把教程链接或 Step 05 的自举 Prompt 交给 Codex，让它先扫描技术栈（`package.json` / `pyproject.toml` 等）再量身生成 7 个配置文件，省时且贴合仓库实况。
3. **理性验证而非盲信宣传效果**：回应 `@fluixoo` 对基准数据的关切，在全面切换重度生产任务前，建议先趁免费窗口或以 `medium` 档位在一个独立分支上跑通 1 个带明确验收标准（`DONE.md`）的小任务，实测 token 消耗、代码质量与回归通过率后再扩展到 4–8 小时通宵冲刺。
