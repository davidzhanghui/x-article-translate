# GPT-6.3 Astra 终极提示词课程：如何榨干 OpenAI 最强模型的 101% 实力（概要总结 · 全文翻译 · 评论洞察）

> **英文原标题**：GPT-6.3 Astra - how to get 101% of the best OpenAI model ( full prompting course)
> **作者**：Codez（`@0xCodez`）
> **发布时间**：2026-12-11T19:11:38.000Z
> **原文链接**：https://x.com/0xCodez/status/2131667061084446925
> **配套本地文件**：[英文原稿](./gpt-6-3-astra-how-to-get-101-of-the-best-openai-model-full-prompting-course.md) ｜ [独立评论区报告](./comments-summary.md)

![Cover](./images/cover.jpg)

---

## 第一部分：整篇文章概要总结

### 1.1 一句话定位

这是一份面向 Codex、ChatGPT Work 与 OpenAI API 用户的 **GPT-6.3 Astra 全链路实操指南**：系统拆解了从环境升级、清理过时 `AGENTS.md` 规则、以“结果 + 验收标准”重构提示词、驾驭最长 24 小时的 Persistent（持久化）长程模式、运行中实时纠偏（Steering）、原生音视频自检，到多子代理（Subagents）并行开发与 10 套即拿即用提示词模板的完整工作流。

### 1.2 核心观点

1. **GPT-6.3 Astra 不是“跑分更高的 6.2”，而是长程自治与原生多模态协作者**：它能接收一个明确目标、原生“看”和“听”自己的产出，并持续自我验证迭代最长 24 小时。在 Terminal-Bench 4.1 上以每任务 $4.40 拿到 67.3%（对比 Claude Fable 5.2 的 65.8% / $49.98，成本低约 11 倍），且 Plus/Pro/Business 订阅额度提升至 6.2 的 3 倍。
2. **给 6.3 写提示词，首先做“减法”**：为旧模型堆砌的数百行 `AGENTS.md`（泛化格式约束、编码风格说教、前端审美细则、动辄停下请示等）反而会拉低 6.3 的上限；应直接让 Astra 对照 OpenAI 官方最新指南自我审计、逐条删测，只保留架构规范、安全边界、解析格式和既有设计 Token，同时补回 OpenAI Codex 系统提示词中防“盲从、卡死、失联”的 3 条核心工作纪律。
3. **从“写步骤清单”转向“写结果 + 硬约束 + 自动验收”**：与其把实现细节和工具参数写死，不如明确 `GOAL / CONTEXT / OUTPUT / BOUNDARY / VERIFY`（目标、上下文、产出、边界、验收），在设计/3D/动画中描述感受与参考图，让 Astra 自主挑选工具并自己运行测试或用 Playwright/录屏做视觉验收。
4. **Persistent 模式威力巨大但必须绑定客观终点**：在 KernelGen 1P 上 Persistent 模式把准确率从 max effort 的 60.8% 拉升到 76.5%，但它会快速消耗额度；必须配有自动化检查（单测、编译、帧率）或明确的时间预算（如 30 分钟 / 6 小时），否则模型会无止境烧 Token。
5. **长跑中实时转向（Steer），并用原生音视频与多子代理放大上限**：无需等任务跑完再返工，可在运行中按 `Enter`（或 API 的 `ws.response.steer`）随时注入新约束；利用原生音频/视频 Token 理解让它“先听音频定位、再高帧率细看画面”，并强制它在交付前观看自己的渲染结果排查抽帧与音画同步；面对方案抉择时，直接开两个独立 Git worktree 子代理并行做出双版本并排打分。
6. **正视短板，用结构化提示词兜底**：结合重度测试者 Matt Shumer（一周消耗 450B Token）的冷静反馈——Astra 在软件工程、3D、沟通和设计品味上极强，但作为个人 Agent 仍可能偏离目标、把问题过度简化或缺乏推动时偷懒；而“书面目标 + Verify 验收 + 同线程生产级自审”正是对症解药。

### 1.3 方法论

```mermaid
flowchart TD
    S0["1. 环境与档位选型<br/>升级 Codex/CLI · 默认 medium 档 · 按任务分流 6.3/6.2/6.1"]
    S1["2. 审计与瘦身 AGENTS.md<br/>删旧模型补丁规则 · 迁除 Pro/Ultrafast · 补回 3 条反卡死/反盲从纪律"]
    S2["3. 结果导向提示词<br/>GOAL + CONTEXT + OUTPUT + BOUNDARY + VERIFY"]
    S3{"任务复杂度与耗时评估"}
    S4["常规复杂任务<br/>medium/high 档单程推进"]
    S5["长程难题 / 视觉创作<br/>开启 Persistent (∞ / /goal) + 客观验收或时间预算"]
    S6["运行中实时纠偏 (Steer)<br/>CLI Enter / 手机端追加约束 · 不重启保上下文"]
    S7["原生音视频与多子代理<br/>看/听自研产出 QA · 独立 worktree 并行对比方案"]
    S8["同线程生产级自审<br/>按影响排 Top 10 问题 · 实证修复 Top 3"]

    S0 --> S1 --> S2 --> S3
    S3 -- "单次可收敛" --> S4 --> S7
    S3 -- "多轮迭代/数小时" --> S5 --> S6 --> S7
    S7 --> S8
```

| 模型 / 运行模式 | 核心适用场景 | 上下文与成本特点 | 使用关键要点 |
| --- | --- | --- | --- |
| **GPT-6.3 Astra（medium 档）** | 日常主力：跨服务 Bug、系统迁移、视觉设计、文档与深度调研 | Codex 默认 272K 上下文（API 达 1.05M）；付费计划额度为 6.2 的 3 倍；性价比最高 | 首选默认档位；非必要不拉到 high/max |
| **GPT-6.3 Astra（Persistent ∞）** | 单一宏大目标、需反复试错数小时（API 最长 24h）的硬骨头 | Token 消耗极快，易提前打满周额度 | **必须**带自动化检查或硬性时间预算；绝不用于无终点的模糊任务 |
| **GPT-6.3 Astra（Ultra / Subagents）** | 大型任务拆解、AB 方案并行实现、多模块同时推进 | 并行提速，缩短端到端交付墙钟时间 | 每个并行子代理必须隔离在独立 Git `worktree`，切勿同写一套文件 |
| **GPT-6.2 Sol** | 单文件小改、起草报告、日常轻量杂活 | OpenAI 官方推荐的“低价快车道” | 常规琐事分流到此，省下 Astra 额度 |
| **GPT-6.1 Terra** | 快速文案、截屏交互、Computer Use | 极致响应速度 | 面向轻量操作与极速响应场景 |

### 1.4 关键启示与实操避坑

- **踩坑 1：直接沿用旧 API 参数导致硬报错**：6.3 已移除 `reasoning: {"mode": "pro"}` 和 `service_tier: "ultrafast"`，不会静默降级而是直接失败；Agents API 更新已保存 Agent 时，必须在**同一个请求**里同步修改 `model` 与 `service_tier`（改为 `"fast"` 或 `"auto"`）。
- **踩坑 2：在 Codex 里硬塞超大 Monorepo**：API 支持 1.05M Token 上下文，但 Codex 默认上限为 272,000 Token；超大库倾倒应改走 API 或做好线程拆分。
- **踩坑 3：无验收标准的 Persistent 空转烧额度**：如果不告诉 Astra 什么叫“达标”，它会一直自我折腾直到烧光额度；要么写死客观测试（`tsc --strict`、单测、60fps），要么针对审美类任务显式写入时间预算（如 `6h budget`）。
- **踩坑 4：让视频模型整段硬啃帧画面**：处理视频时应利用“音频先行定位 + 高帧率局部放大”策略，既省 Token 又精准；做渲染/动画任务务必加上“完整回看带音轨视频并核查帧率错配与穿模”的 QA 指令。
- **踩坑 5：开新对话做代码审查**：不要另起干净线程做 Code Review，而应在**保留完整上下文的同一线程**让 Astra 以生产环境负责人身份自审，往往能连带挖出需求文档漏掉的产品逻辑缺口。

---

## 第二部分：文章中文全文翻译

# GPT-6.3 Astra：如何榨干 OpenAI 最强模型的 101% 实力（完整提示词课程）

GPT-6.3 Astra 是 OpenAI 迄今发布的最强模型，但 99% 的人仍在拿对待 GPT-6.2 的方式去给它写提示词：

- 一半人原封不动粘贴了旧的 `AGENTS.md`——整整 400 行当初为较弱模型打补丁写下的规矩——然后纳闷为什么 Astra 干起活来显得“缩手缩脚”；
- 另一半人随手敲一行含糊不清的指令，不管三七二十一全开 Persistent（持久化）模式，结果还没到周日就把一整周的额度烧光了。

OpenAI 于 12 月 11 日正式发布了它：

![方形资料图片](./images/figure-01.jpg)
*OpenAI（@OpenAI · 12月11日）*
*GPT-6.3 Astra 能够端到端构建出此前任何模型都无法完成的成果——包括这段视频本身。它在编程、视觉设计和专业工作领域全面刷新前沿上限，同时在协作过程中也表现得更加出色。今日起陆续推送，Plus、Pro 和 Business 用户的可用额度提升至此前版本的 3 倍……（3,782 回复 · 1.6万 转发 · 9.2万 点赞）*

> 进入核心干货之前，欢迎关注我的 Substack 获取更多深度内容：[substack.com/@0xmovez](https://substack.com/@0xmovez)

如果你觉得 Astra 只是“跑分高一点的 6.2”，你并不是一个人。上手头一个小时我也是这么想的。

但 6.3 的设计初衷并不是“把单轮提示词答得更好”。它是为了接住一个目标、亲眼“看”并亲耳“听”自己的产出，然后持续推进长达 24 小时，直到目标真正达成。

在 Terminal-Bench 4.1 基准测试中，它拿到了 **67.3%** 的成绩，单任务平均成本仅 **$4.40**。作为对比，Claude Fable 5.2 的成绩是 **65.8%**，单任务成本高达 **$49.98**。干同样的活，便宜了大约 **11 倍**。

而提前一周拿到内测权限的人，早就把整套工作流都迁移过来了。Matt Shumer 一周内烧了 4500 亿（450B）Token 来狂测它；另一位开发者在一次 12 小时的连续运行中，直接从自己的代码仓库里精简删掉了 25 万行代码。

在这篇文章里，我会手把手带你掌握以下全部实战细节：

- 在哪里运行 Astra（Codex、ChatGPT Work、API）以及各档位的真实成本；
- 你的 `AGENTS.md` 里哪 3 类旧规则正在把 6.3 变笨，以及如何让 Astra 自己动手删掉它们；
- 如何把提示词写成“结果 + 验收标准”，而不是冗长的“步骤清单”；
- Persistent 模式详解：`∞` 按钮、`/persistent`、API 中的 24 小时上限，以及**什么时候绝不要开它**；
- 如何在任务跑了一半时从手机端实时纠偏（Steer），而且不破坏原有上下文；
- 原生音频与视频能力：把真实录音喂给它，并让它亲自“观看”自己的渲染成品做质检；
- 催生发布日刷屏级 Demo 的设计、3D 与视频提示词写法；
- 10 套即拿即用的复制粘贴提示词、真实成本账单，以及你的首个晚上上手行动计划。

只需花一个晚上配置完毕。建议先收藏这篇，你之后一定会反复翻看。

---

### GPT-6.3 Astra 到底变了什么

有三项核心变化，每一项都直接改变了你写提示词的方式。本指南剩下的全部内容，都建立在下面这张图的基础上。

![Figure 2](./images/figure-02.jpg)

- **GPT-6.3 Astra（medium 档思考力度）**——高难度工作的日常主力：跨多文件 Bug 排查、视觉设计、文档撰写与深度调研；
- **GPT-6.3 Astra（Persistent `∞` 持久化模式）**——锁定一个目标、展开多轮尝试、最长连续运行 24 小时，并对照你的验收标准自我检查；
- **GPT-6.3 Astra（Ultra / 子代理 Subagents）**——将大型任务拆解给多个并行代理，显著加快端到端交付；
- **GPT-6.2 Sol**——OpenAI 官方亲自推荐的日常编程“平价快车道”；
- **你（人类）**——定义清晰的结果与验收方式、在需求变化时实时纠偏、对最终成品做出判断。

用一句话概括 OpenAI 官方指南的精髓：**写得更少，验证得更多，让它跑得更久。**

---

### 01. 配置并上手 GPT-6.3 Astra

![Figure 3](./images/figure-03.jpg)

> **方案 A · Codex 桌面端或 CLI（订阅制）：**

发布日那些刷屏全网的惊艳 Demo 基本都出自这里。务必先更新版本，新模型只会在最新版客户端中显示。

```python
# CLI（12 月 11 日发布的 Codex CLI 0.177.x）
npm install -g @openai/codex@latest
codex
/model        # 选择 gpt-6.3-astra

# 桌面端应用：先升级版本，再点击输入框下方的模型选择器
# 如果你看到的是 Power 滑块，点开 Advanced（高级）选择 GPT-6.3 Astra
```

![Figure 4](./images/figure-04.jpg)
*Tibo（@thsottiaux · 12月11日）*
*我们正式发布 GPT-6.3 Astra，付费订阅方案的可用额度达到此前 Astra 模型的 3 倍。更新桌面端或 CLI 即可获取。同时全新推出 Persistent 模式，让 GPT-6.3 Astra 能够走得更深、探索更多方案，甚至在你最棘手的任务上连续工作数天。*
*引用 OpenAI Developers（@OpenAIDevs · 12月11日）：GPT-6.3 Astra 是我们在编程、专业工作与设计领域的全新旗舰模型。它更擅长理解你的真实意图、遵循指令并解释自己的工作，同时原生理解音频与视频。GPT-6.3 Astra 是我们迄今最快的前沿模型……（1,004 回复 · 913 转发 · 1.1万 点赞）*

Plus、Pro 和 Business 订阅拿到的 Astra 用量是 6.2 时期的 **3 倍**。这正是你现在完全负担得起把它设为默认主力模型的最核心原因。

> **方案 B · ChatGPT Work（网页端、桌面端、移动端）：**

背后是同一个模型，但专为文档、演示文稿、深度调研以及 Drive、Slack 等外部数据源连接打造。当你要的交付物是“一份文件”而不是“一份代码 diff”时，用它就对了。

> **方案 C · API（按 Token 计费）：**

![Figure 5](./images/figure-05.png)

有一个很多人会漏掉的关键数字：API 提供高达 **1.05M Token** 的上下文窗口，但 Codex 运行 Astra 时的默认上下文是 **272,000 Token**。把巨型 Monorepo 一股脑全塞进去的活儿，应该留给 API，或者拆分成边界清晰的 Codex 线程，别指望用一条巨无霸提示词硬塞进 Codex。

> **什么活该派给哪个模型：**

- 跨越多个服务的复杂 Bug、系统架构迁移、视觉设计、视频制作、深度调研 —— **GPT-6.3 Astra**
- 修改单个文件、起草常规报告、日常零碎开发杂活 —— **GPT-6.2 Sol**（OpenAI 官方推荐）
- 极速文案生成、屏幕截图交互、Computer Use —— **GPT-6.1 Terra**

Theo 用了一天后的评价，足以说明这款模型如今所处的江湖地位：

![Figure 6](./images/figure-06.jpg)
*Theo - t3.gg（@theo · 12月11日）*
*GPT-6.3 Astra 毫无疑问是我用过最好的模型。他们唯一做错的一件事就是把它叫做 GPT-6.3——他们本该管它叫 GPT-7。OpenAI 直接从第 3 名一口气跃回第 1 名。现在它几乎成了我干所有事的默认模型。*
*引用 OpenAI（@OpenAI · 12月11日）：GPT-6.3 Astra 能够端到端构建出此前任何模型都无法完成的成果……（729 回复 · 883 转发 · 1.5万 点赞）*

**思考力度（Effort）的重要性远超多数人的想象。** OpenAI 表示，在大多数人日常实际使用的 `medium` 档位下，6.3 在核心基准测试中同时取得了最高分和最低单任务成本。所以请从 `medium` 起步；仅当任务确实需要深度规划时再调到 `high`；至于 `max`，留给那些没有其他验证手段的硬骨头。

---

### 02. 为 Astra 重写你的 AGENTS.md

这是投入产出比最快的一步，却恰恰与绝大多数人换新模型时的习惯背道而驰。

OpenAI 官方的 6.3 提示词指南开篇第一条指令就是：**从你现有的提示词出发，尝试把关于排版格式、编码风格和前端设计的泛化规则一条一条删掉。**

那些规则原本是给较弱模型打的补丁。放到 6.3 身上只会适得其反——它们会把一个更聪明的模型死死按在一个更平庸的默认水准上。

![Figure 7](./images/figure-07.jpg)

- **最先砍掉**：“每次结尾必须附总结和下一步计划”、“务必使用无序列表”、泛泛而谈的代码风格说教、冗长的前端审美条条框框；
- **接着砍掉**：在本身配有自动化测试的任务里要求模型“每次改动前先停下来请示确认”的规则；
- **坚决保留**：系统架构约定、安全边界与权限红线、应用程序需要严格解析的输出格式、既有产品的设计 Token（Design Tokens）。

OpenAI 的 Eric Lim 在发布当晚给出了完全一致的建议，还顺带强调了一句常被忽略的话：**从 `medium` 思考力度起步。**

![Figure 8](./images/figure-08.jpg)
*eric（@ericlim · 12月12日）*
*把 6.3 Astra 发挥到极致的几点建议：*
*- 重新审视你的 AGENTS.md 和现有提示词。删掉为旧模型攒下来的多余指令，同时保留关键架构约定与安全边界。*
*- 聚焦于期望达成的最终结果和相关上下文……（附链接：Using GPT-6.3 | OpenAI API，来自 developers.openai.com；27 回复 · 58 转发 · 745 点赞）*

> **让 Astra 亲自审计自己的规则：**

别自己手动一条条抠。直接把官方指南丢给 Astra，让它反过来审查你当前的配置。Vox 在发布第一天抛出的这个思路迅速火遍全网：

![Figure 9](./images/figure-09.jpg)
*Vox（@Voxyz_ai · 12月11日）*
*OpenAI 官方的 GPT-6.3 Astra 指南已经发布了。你可以直接让 Astra 读完它，然后帮你把现有提示词、规则和 API 调用全部升级适配到新模型。Persistent 模式：Astra 会持续深耕同一项任务，质疑自己的假设，并把每一次尝试的经验用来改进下一次……*
*引用 OpenAI（@OpenAI · 12月11日）：GPT-6.3 Astra 能够端到端构建出此前任何模型都无法完成的成果……（32 回复 · 73 转发 · 1,032 点赞）*

> **我针对 Codex 精炼后的规则审计提示词版本：**

```python
Read https://developers.openai.com/api/docs/guides/latest-model
(section "Prompting best practices").

Then review AGENTS.md, every skill under .agents/ and any OpenAI API
calls in this repo against it.

Flag, with file and line:
1. Broad rules on formatting, code style or frontend design that the
   guide says to test-remove. Rank them by how much they constrain you.
2. Configs still using Pro mode or Ultrafast.
3. Rules that make you stop for confirmation on tasks that have tests.
4. Tasks with no way to verify the result.

For each: quote my line, quote the guide, propose the smallest diff.
List security and permission rules separately and do NOT touch them.
Show me the plan first. Change nothing yet.
```

> **修复必定报错的旧版配置：**

`Pro mode` 和 `Ultrafast` 在 6.3 中已经被彻底移除。旧配置会直接报错失败，**不会**静默降级回退。

```python
# 在 Codex 中：直接用 OpenAI Docs 技能自动迁移整个项目
$openai-docs migrate this project to gpt-6.3-astra

# Responses API 迁移对照
model: "gpt-6.2-astra"  ->  "gpt-6.3-astra"
reasoning: {"mode": "pro"}  ->  remove "mode" (defaults to standard)
service_tier: "ultrafast"  ->  "fast" or omit

# Agents API（已保存的 Agent）：必须在修改 model 的同一个请求里
# 同步把 service_tier 设为 "fast" 或 "auto"，否则更新请求会直接失败
```

改完之后，在相同的任务集上跑你的评估用例（evals），每次只测试删掉一条规则。只要输出质量没掉，那条规则就可以永久删除。

“规则越少越好”的理念，也解释了为什么下面这篇帖子会在发布前一晚彻底爆火。Gabriel 写的那篇“修复 Vibe Coding 项目的终极母提示词”拿下了 1.1 万收藏，其核心金句正是：**每多加一条死板规则，都在消耗模型的智商。**

![Figure 10](./images/figure-10.jpg)
*gabriel（@gabriel1 · 12月9日）*
*我让 AI 翻遍了我历史上写过的每一条提示词，把所有提示词黑魔法浓缩进了一份母提示词。用这份提示词重构你的 vibe coded v2 项目，复杂度直接砍掉 10 倍，开发顺手程度大幅飙升。*
*文章：《终极母提示词（拯救任何 Vibe Coding 项目）》——在你动手做任何事之前，先通读我为这个项目写过的每一条原始提示词与完整对话记录，不要看摘要，并赋予近期记录更高的权重；然后后退十步……（122 回复 · 520 转发 · 7,299 点赞）*

Owen Gretzinger 用 Astra 跑完这份提示词后，几乎是在哀求每个人都去试一遍：

![Figure 11](./images/figure-11.jpg)
*owen（@owengretzinger · 12月12日）*
*我求求你们了，赶紧用 GPT-6.3 Astra 把这个提示词在你们所有项目上都跑一遍！*
*引用 gabriel（@gabriel1 · 12月9日）：我让 AI 翻遍了我历史上写过的每一条提示词……（44 回复 · 137 转发 · 3,491 点赞）*

> **接着，把真正管用的那 3 行规则加回来：**

做减法只完成了一半。OpenAI 官方指南里还直接节选了自家 Codex 系统提示词中的三条规则，专门根治 Agent 最常见的三大顽疾：**一被质疑就滑跪、碰到第一个障碍就躺平卡死、闷头干活一小时毫无音讯**。Vox 连夜把它们摘了出来，帖子立刻爆火：

![Figure 12](./images/figure-12.jpg)
*Vox（@Voxyz_ai · 12月12日）*
*强烈建议把 OpenAI 自家 Codex 系统提示词里的这 3 条规则加进你的 AGENTS.md。OpenAI 刚在新的 GPT-6.3 Astra 指南里分享了它们，专治 Agent 半路滑跪、卡壳或失联。关于质疑反驳：“当用户质疑你的工作时，请就事论事评估反馈……”（28 回复 · 53 转发 · 800 点赞）*

```python
## Working style (AGENTS.md)
- When I push back, judge it on the merits. Defend your reasoning if
  it still holds, investigate if unsure, name the exact mistake if wrong.
- If your approach hits an obstacle, change approach inside the task
  scope and keep going. Stop only for my instructions, a policy, or a
  real technical dependency.
- On long runs, post a short progress update about every 60 seconds,
  at a natural break, then continue.
```

---

### 03. 用“结果导向”给 Astra 写提示词

Astra 现在非常擅长自己想出“怎么做（How）”。你的职责已经转移到了说清楚“做什么（What）”、“给谁用（For whom）”以及“怎样才算大功告成（Done）”。

![Figure 13](./images/figure-13.jpg)

> **真正好用的提示词骨架：**

```python
GOAL      Users on Safari can export the report as PDF again.
CONTEXT   Broke after the Dec 3 deploy. Repro: /reports/42 -> Export.
          Logs in @logs/safari-export.txt. Old working commit: a1f9c2e.
OUTPUT    A fix + regression test + 3-line note for the changelog.
BOUNDARY  Don't change the public API. Don't touch billing/.
VERIFY    Repro passes in Playwright WebKit. Full test suite green.
          If a blocker hits one part, finish the rest and tell me
          exactly what you couldn't do and why.
```

最后那句话直接借鉴了 OpenAI 调校自家 Codex 系统提示词的技巧：**把能完成的部分先做完，把做不了的部分和原因说清楚。** 如果少了这句，Astra 要么半途提前收工，要么悄悄给你偷梁换柱换成另一个结果。

> **描述观感与体验，把工具选型交给它：**

早期测试者 Pavel Rabtsevich 一口气烧了 180 亿（18B）Token。他最大的习惯改变，就是**不再在提示词里点名具体的工具和参数设置**。

![Figure 14](./images/figure-14.jpg)
*Pavel Rabtsevich（@p_rabtsevich · 12月12日 · 回复 @p_rabtsevich）*
*我写的提示词依然挺长，但 Astra 彻底改变了我往里写的内容。过去我会把每一个工具和每一项参数设置都写死。现在做网页设计、3D 和动画时，我只描述我想要的观感与氛围，让 Astra 自己挑工具，出来的效果反而好得多。（3/5 · 2 回复 · 3 转发 · 13 点赞）*

OpenAI 对动画制作也给出了同样建议：把 WebGL 和 Blender 当成“示例”而非“死命令”，重点描述动作本身应该呈现怎样的物理质感。他们举的例子是：“角色迈出下一步之前，前脚必须稳稳踩在地面上不能滑步。”

> **大方告诉它“你也不确定原因”：**

Gegam 之前爆火的 6.2 指南（3.2K 收藏）总结出一条经验，放在 6.3 上更是效果拔群：**说“修好 X”，它只会给你打一个字面补丁；说“这里出问题了我不知道为什么，帮我一起查清楚”，它才会真正做根因诊断。**

![Figure 15](./images/figure-15.jpg)
*Gegam（@Gegam245074 · 12月7日）*
*我之前看走眼 GPT-6.2 Astra 了，这模型其实强得离谱——正确驾驭它的实战指南。在 Opus 5.5 被削弱之后，我开始寻找替代品；我一直用不惯 Gemini 4 Neon，它在具体实现时总习惯浮于表面不深挖……（119 回复 · 219 转发 · 2,351 点赞）*

> **明确允许它反驳你：**

6.3 经过专门训练：只要手头有证据支撑，面对你的质疑它会据理力争。但你最好把这份“反驳许可”明文写进提示词，否则它仍可能为了讨好你而向一个糟糕的建议妥协：

```python
If my suggestion conflicts with what you see in the code or data,
say so and explain why. If you're unsure, investigate before you
answer. If you were wrong, name the exact mistake and fix it.
```

只要目标够清晰，超短提示词照样能出神迹。下面这款第一人称射击游戏（FPS）只花了一句话（还是全大写）加 18 分钟就做出来了：

![Figure 16](./images/figure-16.jpg)
*Rez（@RezAIT00 · 12月11日）*
*GPT 6.3 Astra 18 分钟做出了一款 FPS，没错，18 分钟……提示词只有一句：“MAKE AN FPS, EVERYTHING ULTRA REALISTIC then make a beautiful trailer mp4”（做一个极度逼真的 FPS，再做一条惊艳的预告片 mp4）。你是在逗我吗？我手里还有超多料想发，但得先冷静一下免得 X 算法把我的号干掉……（69 回复 · 141 转发 · 1,428 点赞）*

这里真正的教训并不是“提示词越短越好”，而是：**一个清晰明确的结果，远胜过一份冗长琐碎的操作步骤。**

---

### 04. 驾驭 Persistent（持久化）模式

Persistent 模式是本次发布最重磅的头牌功能，也是最快把你一周额度烧个精光的“大杀器”。

它能给单次请求远远超出 `max` 思考力度的运行时间：Astra 会不断质疑自己先前的假设、反复重试、对照你的验收标准自检，并持续运转数小时。在 API 中，这个时间窗口最长可达 **24 小时**。

![Figure 17](./images/figure-17.jpg)

> **如何开启：**

- **桌面端应用**：前往 `Settings › General › Persistent mode` 开启，随后在模型选择器里点亮 `∞` 图标；
- **Codex 应用、CLI 或 IDE**：直接输入 `/persistent` 或 `/goal`，两者在受支持模型上都会启动 Persistent 模式；
- **还没想清楚“完成”长什么样？** 先用 `/plan`，让它通过提问访谈帮你理清需求，再把方案一键转成 `/goal`。

OpenAI Codex 团队的 Eric Provencher 专门提醒，上手前先读一遍官方文档：

![Figure 18](./images/figure-18.jpg)
*eric provencher（@pvncher · 12月11日）*
*用 Astra 6.3 尝试 Persistent 模式之前先读读这篇！这是一种取代旧 Goal 模式的新工作范式——面对开放式任务，它可以近乎无限期地持续干下去！把它用在最具野心或最具创意的任务上吧！（附链接：Long-running work | ChatGPT Learn，来自 learn.chatgpt.com；36 回复 · 104 转发 · 1,104 点赞）*

**为什么多花这些时间物超所值：**

![Figure 19](./images/figure-19.jpg)

在 KernelGen 1P 测试集上，它的得分从 `max` 思考力度的 **60.8%** 飙升至 Persistent 模式的 **76.5%**；在困难开放式数学题上，则从 **67.3%** 跃升至 **78.5%**。

落到真实任务里差距更是肉眼可见。同一个需求——为纳维-斯托克斯（Navier–Stokes）方程证明制作一段可视化动画：Persistent 模式耗时约 25 分钟，对比 Ultra 模式 7 分钟的成片质量如下：

![Figure 20](./images/figure-20.png)

> **来自 OpenAI 官方文档的 `/goal` 标准模板：**

```python
/goal Migrate this codebase from JavaScript to TypeScript.

Outcome:      Same behavior, every file in .ts, strict mode on.
Constraints:  No explicit `any`. Don't change public exports.
              Don't upgrade dependencies unless a type needs it.
Verification: tsc --strict passes with zero errors.
              Full test suite passes. Report the diff stats.

Send a short update when you finish each package or change
direction. If nothing changed, skip the update.
```

如果目标里没有写明验收检查项，Astra 就分不清“足够好”和“还可以更好”，Persistent 模式就会一直烧着你的 Token 没完没了地折腾下去。

OpenAI 自己把话讲得很直白：Persistent 模式可能会消耗明显更多的 Token，让你更快触及额度上限。

![Figure 21](./images/figure-21.jpg)

> **内测玩家用它跑出来的真实战果：**

![Figure 22](./images/figure-22.jpg)
*Pietro Schirano（@skirano · 12月11日）*
*我简直无法形容 Astra 6.3 有多强。它强到完全配得上叫 GPT-7。你想要什么它几乎都能凭空变出来——它既是大语言模型，又是原生理解音视频的世界模型。下面这个作品是用单条提示词开 Persistent 模式连续跑 24 小时造出来的。（264 回复 · 522 转发 · 6,727 点赞）*

![Figure 23](./images/figure-23.jpg)
*claire vo 🖤（@clairevo · 12月11日 · 回复 @clairevo）*
*是的，我当然也拿它干了“正经”工程活——包括让 gpt-6.3 + codex Persistent 模式连续跑了 12 小时，直接从我的代码库里剥离删掉了 250,000 行冗余代码。（4 转发 · 79 点赞）*

注意看其中的共同规律：**这些成功案例都有一个 Astra 能独立自我验证的客观标准**——游戏能跑起来玩、代码能编译通过、1,200 场模拟对局全部打完。

> **30 分钟的 Persistent 模式能换来什么：**

发布当晚，供职于 OpenAI 的 Jason（`@jxnlco`）公开向网友征集提示词，每条都在 Codex 中开启 GPT-6.3 Astra Persistent 模式跑满 30 分钟后直接晒结果。那条推文的回复区堪称目前全网最棒的免费 6.3 提示词宝库：

![Figure 24](./images/figure-24.jpg)
*jason（@jxnlco · 12月11日）*
*在评论区丢一条提示词吧。我会用 Codex + GPT-6.3 Astra 开启 Persistent 模式替你跑 30 分钟，然后把成品分享出来！（385 回复 · 63 转发 · 1,777 点赞）*

凡是跑出惊艳成品的提示词，结构全都如出一辙：**一个具体的交付物 + 硬核技术约束 + 一个成品必须扛得住的内置检验。**

比如这个单文件 Three.js 场景：暴风雨海面上的发条灯塔，Gerstner 波浪海洋着色器，小船和浮标在 JS 里随同一套海浪物理起伏，互相咬合的黄铜齿轮、体积光束、晴天/风暴滑块、泛光（Bloom），且零外部资源依赖。

仅用 28 分钟完工：

![Figure 25](./images/figure-25.jpg)
*jason（@jxnlco · 12月11日 · 回复 @humbljedi）*
*28 minutes（2 回复 · 4 转发 · 168 点赞）*

再比如这个完全从零手写的 WebGPU 计算着色器实时路径追踪器（Path Tracer），单 HTML 文件、零第三方库：

康奈尔盒（Cornell box）、玻璃龙、黄金兔、折射出光谱彩虹的棱镜、水体焦散（caustics）、体积雾、GPU 端构建 BVH 加速结构，以及面向 1,000 块发光瓷砖的 ReSTIR 采样：

![Figure 26](./images/figure-26.jpg)
*jason（@jxnlco · 12月11日 · 回复 @karanganesan）*
*（2 回复 · 1 转发 · 64 点赞）*

还有一个更开放的题目：贴了一篇康奈尔大学纺织品研究的帖子，只要求“给它做一个 3D 模拟，并在此基础上创造一件新东西”。

30 分钟后，Astra 交出了一套织布机 3D 模拟器，外加一款受其启发设计的灯具作品：

![Figure 27](./images/figure-27.jpg)
*jason（@jxnlco · 12月12日 · 回复 @ChangJonathanC）*
*GPT-6.3 Astra 在 30 分钟内构建了 3D 混合织布机模拟程序 Interlace，以及受其启发设计的织物灯具 Bloom。视频见下方。（2 回复 · 1 转发 · 25 点赞）*

反过来看看那条帖子底下那些跑砸了的弱提示词有什么共性——比如“帮我解决这个著名开放难题，不许犯任何错误”。既没有 Astra 能自动运行的检验标准，也没有可计分的阶段性产出。**再强的 Persistent 模式，也拯救不了一个根本没有终点线的目标。**

```python
[Persistent, 30 min budget]
Build <one artifact> as <single file / repo / printable parts>.
Hard constraints: <tech>, <no external assets>, <perf target>.
It counts as done only when <a test it must survive: sim passes,
60fps on a laptop GPU, every part prints without supports>.
Record a 20s capture of the result, watch it, fix what looks wrong.
If time runs out, ship the best working version + a list of gaps.
```

至于我目前见过耗时最长的单条提示词大作，来自 OpenAI 开发者体验（DevX）团队的 Dominik Kundel：一段 40 秒的林间日落驾车视频，由 Astra 用 C++ 或 Rust 从零手写的一套 GPU 渲染器直接渲染而成。

一条提示词、开启 Persistent、把“6 小时预算”直接写进提示词里：

![Figure 28](./images/figure-28.jpg)
*dominik kundel（@dkundel · 12月12日）*
*这是用单条提示词、开启 GPT-6.3 Astra Persistent 模式并设定 6 小时预算跑出来的。整套渲染器都是从零手写的。👇 完整提示词如下 👇 能否渲染一段 40 秒的片段：从车内驾驶员第一视角（POV）开车穿过一片稀疏森林，夕阳正……（68 回复 · 159 转发 · 1,460 点赞）*

看看他写得有多简洁：场景、机位、光线、画面质感、工具约束（“自己写一套渲染器”），再加上一句时间预算：“在这个任务上花 6 小时打磨，做出你能达到的最好效果。”

**当验收标准偏主观审美时，就把明确的时间预算写进提示词，模型就会把用足整个预算打磨品质当成自己的本职工作。**

---

### 05. 在长跑中实时纠偏（Steering）

过去的旧习惯是：干等 Agent 跑完，再事后让它返工。但在 6.3 时代，这种习惯会白白浪费你好几个小时。

Astra 天生支持在任务执行中途接收新指令，并将其无缝揉进当前长跑中，而不会忘掉最初的核心目标。

> **Codex 中的“实时转向（Steer）”与“排队（Queue）”：**

- **CLI**：在它干活时直接按 `Enter` 发送消息会**实时转向当前轮次**；按 `Tab` 则将消息**排队等待下一轮执行**；
- **桌面端应用**：在 `Settings › General › Follow-up behavior` 中设定默认追问行为；
- **只想打听进度？** 直接在当前线程里问一句（如“大概还要多久？”），或者另开一个侧边小窗（side chat），避免打断主线程节奏。

![Figure 29](./images/figure-29.jpg)

OpenAI 官方发布会宣传视频本身，就是 Dominik Kundel 用这种方式“执导”出来的——绝大多数工作都在同一个开启 Persistent 模式的 Codex 线程里完成。他的复盘长文是目前关于这一特性最扎实的实战手册：

![Figure 30](./images/figure-30.jpg)
*dominik kundel（@dkundel · 12月12日）*
*文章：《用 GPT-6.3 Astra 执导一支官方发布宣传片是什么体验》——今年早些时候我开始在 Codex 里捣鼓小动画，每次模型更新都能看到一点小进步；但 GPT-6.3 Astra 吐出的头几个视觉片段简直充满魔力，于是我想……（38 回复 · 259 转发 · 1,365 点赞）*

> **他实际的操作节奏：**

- **初剪**：Astra 花 18 分钟拿出 14 个创意方案，随后产出一条 52 秒带音效的初版成片，约消耗 3000 万 Token（算上前期调研共 4000 万 Token）；
- **睡前交代**：8 分钟内连发 5 条指令，最后定下截止时间并授权拆分子代理：“你可以调用子代理分头并行。完成所有任务你总共有 6.5 小时”；
- **45 分钟后，用手机补刀**：又发了一条实时纠偏，让它给机械臂镜头补充一张 ImageGen 视觉参考图；
- **5.5 小时后**：两个剪辑版本全部按时就绪，所有修改意见一项不落。

> **能让长跑稳稳不跑偏的纠偏提示词模板：**

```python
Steer, don't restart: keep the original goal and all finished work.
New constraint: no team plays three away games in a row.
Re-check only the parts this affects, then continue where you were.
Deadline unchanged: everything ready for review by 07:00.
```

在 API 层面，中途转向通过 WebSockets 的 `ws.response.steer(...)` 接口触发。注意：**一次 steer 并不会自动延长 24 小时的截止窗口**；如需续期，必须再追加一条带 `persistent` 配置的 `configuration_update` 条目。

Gegam 早在 6.2 指南里就点出过一个差异：用 Claude 时，你随口提一个旁支问题，它往往会把旁支当成新的主目标；而 Astra 会牢牢咬住原始目标不松口。他在 6.3 初体验里表示，这代模型变得更加勤勉专注了：

![Figure 31](./images/figure-31.jpg)
*Gegam（@Gegam245074 · 12月12日）*
*GPT-6.3 Astra 初体验：1. 6.3 变得勤奋得太多太多了。它对意图的理解极佳，连模糊提示词都能处理得严丝合缝，几乎任何任务都能独立完美交付。它不会半路停工，也不会偷工减料，完全是一个好模型该有的工作样子……（45 回复 · 69 转发 · 1,001 点赞）*

---

### 06. 善用原生音频与视频输入

在此之前，模型处理音视频只能靠外部工具先转写文字或抽帧拼图；而 6.3 直接以原生 Token 吃进声音与画面。

这带来了两种全新的提示词玩法：**把真实录音/录像直接喂给它分析**，以及**让它像人类审片员一样亲自验收自己渲染出来的成品**。

> **在 API 中使用音频输入：**

```python
response = client.responses.create(
    model="gpt-6.3-astra",
    input=[{"role": "user", "content": [
        {"type": "input_audio", "file_id": "file-abc123"},   # Files API，purpose=user_data
        {"type": "input_text", "text":
         "When did the customer first ask for a refund? Give mm:ss "
         "from the start of this clip and quote them. Mark speakers "
         "you're unsure about as unknown."},
    ]}],
)
```

- 单段录音最长支持 **20 分钟**，单文件上限 **100 MiB**（内联直传上限 **50 MiB**）；
- 支持 `wav`、`mp3`、`m4a`、`webm`、`ogg` 及原始 `pcm`（8–48 kHz）；
- 面对 1 小时的通话录音：切成 4 段各 15 分钟的片段并行处理，再给时间戳加上各段起始偏移即可；
- 需要围绕同一段录音连问多个问题？保持指令与音频内容完全一致、把具体问题放在最末尾，就能稳稳触发提示词缓存（Prompt Caching）。

> **在 API 中使用视频输入：**

```python
response = client.responses.create(
    model="gpt-6.3-astra",
    tools=[{"type": "video_read", "execution": "server"}],
    input=[{"role": "user", "content": [
        {"type": "input_video_reference", "execution": "server",
         "file_id": "file-xyz789"},
        {"type": "input_text", "text":
         "Listen for the presenter to say the price changed. Read the "
         "price on screen just before and after. Monthly or annual?"},
    ]}],
)
```

这段提示词范式原样出自 OpenAI 官方文档，里面藏着核心窍门：**先用音频定位关键时间点，再让 Astra 以更高帧率放大细看那短短几秒画面**，而不是傻傻把整部视频从头到尾全帧读完。

![Figure 32](./images/figure-32.jpg)

> **发布首日大家已经拿它干出了这些实事：**

![Figure 33](./images/figure-33.jpg)
*Michael Wall（@sound4movement · 12月11日）*
*文章：《面向专业音乐人的 GPT-6.3 Astra》——这个模型真的“听得见”。你可以把音频文件交给他，它能以无数全新的方式聆听、感知并理解声音。先忘掉“生成音乐”这件事，单单是“听懂声音”这件事本身就已经……（84 回复 · 294 转发 · 2,054 点赞）*

![Figure 34](./images/figure-34.jpg)
*jason（@jxnlco · 12月12日）*
*Astra 6.3 的音频感知到底有多强？来看看这段鼓手独奏（drum solo）分析。（24 回复 · 22 转发 · 253 点赞）*

Codex 团队的 Thomas Ricouard 则结合视频与音频理解，在 Blender 里重建并动画化了伦敦水晶宫（Crystal Palace），一边制作一边让模型自己审片调整：

![Figure 35](./images/figure-35.jpg)
*Thomas Ricouard（@Dimillian · 12月11日）*
*欢迎来到 GPT-6.3 Astra 时代！我想展示的第一个 Demo 是在 Blender 中重建被烧毁的伦敦水晶宫。这是我见过模型搭建的最令人震撼的 Blender 场景之一，也是音视频理解辅助动画制作的绝佳范例！（244 回复 · 797 转发 · 7,151 点赞）*

如果你本身从事音频或音乐相关工作，Michael Wall 的那篇长文必读。他一口气喂给 Astra 超过 500 首自己的曲目，让它揪出曲库里的标注错误，甚至还让它“辨认转译”了一段 20 年前老录音里的模糊人声。

> **让它亲自给自己的渲染成品做 QA 质检：**

这是大多数人白白浪费掉的最大质量红利。Kundel 执导宣传片时之所以能抓出一个隐蔽的卡顿 Bug，全靠让 Astra 自己看了一遍钢琴演奏 Demo：原来在 60 fps 的视频里，手部动画却是以 24 fps 驱动的——单抽静态帧张张完美，只有连贯看动图才能发现毛病。

```python
After each render, watch the full clip with audio before you report.
Check: motion between frames (no jitter, no frame-rate mismatch),
contact points (feet planted, hands touching keys), audio in sync
with on-screen hits, text readable for 2+ seconds.
List what you found with timestamps, fix it, render again.
Only stop when a second full watch finds nothing.
```

---

### 07. 打造网站、3D 作品与视频大片

发布日收藏数最高的帖子根本不是基准跑分图，而是大家在单个线程里一手搓出来的游戏、品牌视觉、电路板和短片。

OpenAI 披露的数据显示：在 855 条网站构建提示词的盲测对比中，评审者在**接近五分之四（约 80%）**的对决里更偏爱 6.3 做出的网站而非 6.2。

![Figure 36](./images/figure-36.jpg)
*Theo - t3.gg（@theo · 12月11日）*
*我至今无法理解这个模型怎么能在设计上强得这么离谱。*
*引用 Theo - t3.gg（@theo · 12月11日 · 回复 @ignaciojb）：它在设计上简直是碾压级屠杀。（328 回复 · 378 转发 · 5,167 点赞）*

![Figure 37](./images/figure-37.jpg)
*Yahyavision（@yahyavision · 12月11日）*
*刚用一条提示词拿 GPT-6.3 Astra 做出了整套品牌设计。*
*引用 OpenAI（@OpenAI · 12月11日 · 2:09）：GPT-6.3 Astra 能够端到端构建出此前任何模型都无法完成的成果……（43 回复 · 39 转发 · 1,319 点赞）*

> **设计类提示词的黄金法则：**

描述清楚**受众、产品和氛围感受**，附上一张**真实参考图**，然后果断删掉你当初为 GPT-5.5 写的那 40 行“设计规范”——那正是 OpenAI 明确点名建议删掉测试的泛化前端约束。

```python
Build the landing page for Tidepool, a tide-tracking app for
surfers in Portugal. Audience: locals who check conditions at 6am
on their phone. Feeling: calm, salty, a bit nerdy about data.
Reference: the attached photo of Nazaré at dawn.

Make the first screen the actual forecast, not marketing.
Generate real images, no stock-looking filler.
Before you finish, screenshot desktop and mobile with Playwright,
look at them, fix anything that overlaps or feels generic.
```

发布当晚播放量最高的 Demo（高达 **120 万**次观看）出自一位参与训练这些模型的 OpenAI 工程师之手。

Astra 在 Blender 里精准复原了 1966 年毁于大火的旧金山苏特罗浴场（Sutro Baths）——它先自主搜集历史建筑平面图和数百张老照片，完成考据后再动手建模。先做研究，再进 Blender：

![Figure 38](./images/figure-38.jpg)
*Sharif Shameem（@sharifshameem · 12月11日）*
*6.3 Astra 在 Blender 中重建了当年的苏特罗浴场（Sutro Baths）。这座浴场在 1966 年被大火烧毁，几乎没有留存影像资料；但 Astra 找到了历史建筑图纸和数百张老照片，还原出了这个严谨考据的历史场景：（631 回复 · 1,732 转发 · 1.5万 点赞）*

> **3D 与游戏开发：**

Astra 可以直接为 Blender 和 Three.js 编写 Python/JS 脚本、自己生成美术与音效素材，还能亲自试玩自己构建出的成品。

Matt Shumer 的破坏物理游戏，直接是一条提示词一次成型（one-shot）：

![Figure 39](./images/figure-39.jpg)
*Matt Shumer（@mattshumer_ · 12月11日）*
*GPT-6.3 Astra 一发入魂做出了这款令人下巴掉地的破坏模拟游戏。简直离谱到不真实，快看视频，你一定要亲自试玩：https://spawn.co/@mattshumer/aftershock*
*引用 Matt Shumer（@mattshumer_ · 12月11日）：我曾痛批 GPT-6.2 完全没法用。后来 OpenAI 给我发来了 GPT-6.3 Astra。测了一周后我彻底震撼了，看我的评测视频：https://youtube.com/watch?v=-pgxbOjHsNA（1,030 回复 · 2,150 转发 · 1.7万 点赞）*

Theo 则直接造出一款完整的浏览器游戏，而且自己沉迷玩了好几个小时：

![Figure 40](./images/figure-40.jpg)
*Theo - t3.gg（@theo · 12月11日）*
*Fishslop 对 GPT-6.3 Astra 来说太小儿科了，所以我更进一步。隆重推出 Slopwater——一款我真真切切沉迷玩了好几个小时的好游戏，现在浏览器里就能直接开玩。我还是不敢相信这是真的。（349 回复 · 420 转发 · 9,194 点赞）*

到了次日清晨，游戏 Demo 的体量又上了一个台阶：暴风雨中战火摧残的欧洲城市加上丧尸潮——通过 Blender Python 脚本程序化生成 80 个 3D 网格模型、由模型亲手合成音效，打包进浏览器总大小仅 **9.86 MB**。

全程耗时 **50 分钟**，据作者统计只花掉了 $200 Pro 套餐额度的 **2%**：

![Figure 41](./images/figure-41.jpg)
*Token Gremlin（@TokenGremlin · 12月12日）*
*我彻底说不出话了。GPT-6.3 Astra 用时 50 分钟做出了这款游戏，只消耗了 $200 Pro 套餐额度的 2%。暴风雨中残破的欧洲城市、燃烧的载具、体积雾、实时反射，以及带有 19 根骨骼程序化动画的丧尸潮……（470 回复 · 963 转发 · 8,821 点赞）*

**Amir Mushich** 在一台 RTX 4070 笔记本上拿同一条 Blender 提示词横向对比了 6.2 和 6.3。

6.3 精准拿捏住了 6.2、Fable 5.2 和 Gemini Neon 全部失手的手部空间角度，而且算上缓存后输入 Token 用量还少了 **8.6%**。

不过他也指出，骨骼绑定（Rigging）方面 6.2 依然略胜一筹——这恰恰提醒我们：**永远用实测对比结果说话，别盲目轻信铺天盖地的吹捧。**

![Figure 42](./images/figure-42.jpg)
*AmirMušić（@AmirMushich · 12月12日）*
*GPT-6.3 Astra vs GPT-6.2 Astra / Blender 对比实测：我在 RTX 4070 笔记本上让两个模型建模并动画化同一只机械手，相同提示词、略微不同的裁切图。→ 建模方面：6.3 准确理解了手部角度（6.2、Fable 5.2 和 Gemini Neon 都没做到……）（26 回复 · 17 转发 · 227 点赞）*

> **硬件与工程领域：**

一位参与模型训练的成员展示了一块在 KiCAD 10 里耗时约 6 小时布好的电路板——全程无专用外部框架（harness-free），主要靠模型直接读写底层工程文件完成。

官方发布文章还展示了 3D 转 2D 工程图纸以及高密度机械装配体。

![Figure 43](./images/figure-43.jpg)
*PHBD（@0x50484244 · 12月12日）*
*我们把 Astra 训练成了电气与机械工程领域的 SOTA 模型。在复杂硬件设计中它是不可思议的思考伙伴，请用它把世界变得更美好。（约 6 小时运行时间，无外部脚手架的 KiCAD 10，主要通过直接写文件完成）*
*引用 OpenAI（@OpenAI · 12月11日 · 2:09）：GPT-6.3 Astra 能够端到端构建出此前任何模型都无法完成的成果……（106 回复 · 268 转发 · 3,734 点赞）*

> **可以直接“抄作业”的视觉风格库：**

**Peter Gostev** 开源了 **630 套**适用于 6.3 制作 C++ 渲染视频的可复用视觉风格。与其绞尽脑汁用文字形容画风，不如直接把 Agent 指向这个仓库，按名称点菜选风格。

![Figure 44](./images/figure-44.jpg)
*Peter Gostev（@petergostev · 12月11日）*
*我制作了 630 套可复用风格，供你用 GPT-6.3-Astra 创作 C++ 视频。快去浏览这些设计，并直接把你的 Agent 指向代码仓库。网站：https://cpp-3d-styles.petergostev.chatgpt.site 仓库：https://github.com/petergpt/cpp-3d-styles*
*引用 Peter Gostev（@petergostev · 12月11日 · 2:00）：我用 GPT-6.3-Astra 写 C++ 拍出的短片……（27 回复 · 124 转发 · 1,365 点赞）*

```python
Clone https://github.com/petergpt/cpp-3d-styles and read the style
index. Make a 20-second C++ animation explaining how a CPU cache
works, in the style that fits a technical explainer best.
Tell me which style you picked and why, render it, watch it, fix it.
```

**OpenAI 的 Gabriel Chua** 则公开了他那支“Hello World”宣传短片背后的一发入魂提示词。它的结构非常值得偷师：**角色定位 + 情绪目标 + 硬性红线 + 红线之内的完全创作自由**：

![Figure 45](./images/figure-45.jpg)
*Gabriel Chua（@gabrielchua · 12月12日）*
*我让 GPT-6.3 Astra 向世界打声招呼。这条视频是一次成型（one-shot）跑出来的，提示词见下方 👇（40 回复 · 74 转发 · 937 点赞）*

```python
You are GPT-6.3 Astra. Introduce yourself to the world in one
continuous, unbroken cinematic shot. Leave viewers awestruck by what
you can help them do and eager to start today.
Limits: no ImageGen, no skills, no past chats. No on-screen text
except "GPT-6.3 Astra" in the final frame.
You have full creative freedom and can use multiple agents. Surprise me.
```

（略作意译精简；他的逐字原版提示词在其推文回复中可见。）

发布日还有几条很值得点开围观的作品：柔性电路演示、Keegan 花了 3 天打磨的项目，以及一只“只要你一按暂停键就会消失”的纯代码骑自行车鹈鹕：

![Figure 46](./images/figure-46.jpg)
*Keegan（@keegabit · 12月11日）*
*过去 3 天用 Astra 6.3 造出来的东西——我们彻底回来了（we are so back）。*
*引用 OpenAI（@OpenAI · 12月11日 · 2:09）：GPT-6.3 Astra 能够端到端构建出此前任何模型都无法完成的成果……（130 回复 · 165 转发 · 3,185 点赞）*

![Figure 47](./images/figure-47.jpg)
*Chetaslua（@chetaslua · 12月11日）*
*GPT-6.3 Astra 现已原生理解音频与视频，Plus/Pro/Business 额度达到 GPT-6.2 Astra 的 3 倍。但让我给你看看它纯靠写代码能造出什么——这是我升级版的“骑自行车鹈鹕”测试：当你暂停视频时，鹈鹕就会消失，100% 纯代码实现，点击播放……*
*引用 OpenAI（@OpenAI · 12月11日 · 2:09）：GPT-6.3 Astra 能够端到端构建出此前任何模型都无法完成的成果……（22 回复 · 18 转发 · 386 点赞）*

---

### 08. 用 GPT-6.3 Astra 构建与编排 Agents

单打独斗的 Astra 已经很强；但让**多个 Astra 分别探索不同方案、再按同一套验收标准横向评判**，才是顶尖测试者榨出最高质量成果的秘诀。

![Figure 48](./images/figure-48.jpg)

> **两个点子拿不定主意？干脆两个都做出来：**

Pavel 一周之内跑了 **617 个子代理（subagents）**。他最得意的一招是：在两个方案之间犹豫不决时，干脆分别丢给两个独立代理去实现，把两个成品并排摆在眼前直接挑。

![Figure 49](./images/figure-49.jpg)
*Pavel Rabtsevich（@p_rabtsevich · 12月12日 · 回复 @p_rabtsevich）*
*那一周我一共跑了 617 个子代理。如果你在两个想法之间举棋不定，完全可以让 Astra 把每个想法各交给一个代理去实现，然后并排展示给你看——亲眼见到两个版本之后，做决定容易多了。（2/5 · 1 回复 · 2 转发 · 17 点赞）*

```python
I can't decide between a card layout and a dense table for the
orders page. Spin up two subagents, one per option, each in its own
worktree. Same data, same acceptance criteria: loads under 1s with
5,000 rows, works on a 390px phone, keyboard navigable.
When both are done, screenshot them side by side, score each
criterion, and recommend one. Don't merge anything.
```

**并行铁律**：多个并行会话务必跑在各自独立的 Git `worktree` 里，**绝对不要让它们同时改同一套文件**。如果你用的是笔记本电脑，记得开启“运行时防止休眠（Prevent sleep while running）”。

> **规模化并发实战：**

Ben Davis 直接同时拉起数百个 6.3 实例并发渲染 3D 画面，顺手还让 Astra 自己写了一套家庭服务器负载均衡器来调度这些任务。

![Figure 50](./images/figure-50.jpg)
*Ben Davis（@davis7 · 12月11日）*
*开个串推记录一下我最近拿 GPT-6.3 Astra 折腾的各种好玩东西。这个模型几乎什么都能干，我已经彻底玩上瘾了。首先，这是一个我筹备中的大项目的极早期概念原型。（1/7 · 292 回复 · 703 转发 · 6,316 点赞）*

![Figure 51](./images/figure-51.jpg)
*Ben Davis（@davis7 · 12月11日 · 回复 @davis7）*
*一套替我家所有服务器做负载均衡的调度系统，这样在我同时狂跑几百个 6.3 实例时，所有 3D 渲染任务都能稳稳跑完。（7/7 · 16 回复 · 10 转发 · 536 点赞）*

> **在同一个线程里自审，不要另开新对话：**

Gegam 在 6.2 时代给出的建议如今依然含金量极高：**直接让 Astra 在拥有全部上下文的原线程里审计自己刚写完的工作。** 这样它不仅能抓出代码 Bug，还能连带揪出产品逻辑缺口。

```python
Audit what you just built as if you're the senior engineer who
has to own it in production. Rank the top 10 issues by impact:
bugs, missing states, security, performance, and product gaps
the spec never mentioned. For each, show evidence (file:line,
a failing command, or a screenshot). Then fix the top 3 and
prove each fix. Leave the rest as a list for me.
```

Claire Vo 甚至直接问 6.3：自己产品里哪些第三方供应商可以用自研工具替代掉？大约 6 小时后，它亲手重写了价值 **1.6 万美元**的开发工具与 SaaS 功能：

![Figure 52](./images/figure-52.jpg)
*claire vo 🖤（@clairevo · 12月11日 · 回复 @clairevo）*
*我问 6.3 astra 可以把 @chatprd 里的哪些外部供应商剥离出来换成自研方案，结果大约 6 小时后它直接重写了价值 1.6 万美元的开发工具和 SaaS。说具体哪几家我都有点愧疚了，不过……SaaS 又要死一次了吗？（2 转发 · 63 点赞）*

Replit 团队则玩出了更深一层的“元应用（meta）”：如今 6.3 已经在他们的持续学习流水线里，**亲自编写用于驱动 Agent 的脚手架提示词（agent harness prompts）**。

![Figure 53](./images/figure-53.jpg)
*Michele Catasta（@pirroh · 12月12日）*
*终于迎来了一个能自己给自己做提示词工程的模型。GPT 6.3 Astra 现已上线 @Replit，快来试试。我们在 Replit 内部使用它的 3 种方式 →（22 回复 · 41 转发 · 273 点赞）*

---

### 10 套 GPT-6.3 Astra 实战提示词模板

下面这 10 条提示词覆盖了我日常使用 Astra 的 90% 场景。每一条都同时具备**明确目标、清晰边界和可执行验收标准**。

> **1 · `AGENTS.md` 规则审计**

切换至 6.3 后，在每个代码仓库里立刻跑一次。使用 Codex，`medium` 思考力度。

```python
Read https://developers.openai.com/api/docs/guides/latest-model
(Prompting best practices). Review AGENTS.md and .agents/ against it.
Flag broad formatting, style and frontend rules to test-remove, Pro or
Ultrafast configs, confirmation rules on tested tasks, and tasks with
no way to verify. Quote both lines, propose the smallest diff.
List security rules separately and don't touch them. Plan first.
```

> **2 · 意图先行（梳理烂摊子 / 模糊需求）**

适用于任何历史包袱沉重的混乱项目或模糊诉求。灵感源自 `@gabriel1` 的终极母提示词。

```python
Before doing anything, read everything I've written about this
project, newest first. Tell me in 3 sentences what I'm actually
trying to achieve and who it's for. List what you'd question.
Then propose the simplest version that reaches that goal, and how
we'd prove it works. Wait for my OK.
```

> **3 · 结果 + 验收（修 Bug 标准模板）**

```
GOAL: [what should be true when you're done]
CONTEXT: [repro steps, logs, last good commit]
BOUNDARY: [what must not change]
VERIFY: reproduce first, fix, re-run the repro, run the smallest
relevant test suite, report commands and results.
If a blocker hits one part, finish the rest and explain what's left.
```

> **4 · Persistent 长程目标模板**

适用于 Codex 开启 `∞` 持久化模式。**仅在验收检查可自动执行时使用。**

```python
/goal [outcome in one sentence].
Constraints: [tools, boundaries, things to avoid].
Verification: [tests, metric, screenshot check] must pass.
Deadline: ready for review by [time]. Use subagents if it helps.
Update me when you finish a stage or change direction.
```

> **5 · 通宵批处理任务**

```python
Here's all my feedback for tonight, in priority order:
1. [...]  2. [...]  3. [...]
You have [N] hours. Use subagents to divide the work.
Don't wait for me. When something needs my decision, make the
safest reversible choice, note it, and keep going.
Morning report: what changed, what you chose for me, what's left.
```

> **6 · 原生音频深度复盘**

```python
Listen to the attached recording. [Who is speaking, what it is.]
Give me: the 5 moments that matter most (mm:ss + quote), tone
shifts, background events, and anything a transcript would miss.
Mark unsure speakers as unknown. No summary paragraph.
```

> **7 · 原生视频逐帧拆解**

```python
Watch the attached video with sound. [What happens in it.]
Find [the moment / the mistake / the change] using the audio to
narrow the search, then inspect those seconds at a higher frame rate.
Answer with timestamps and what you saw frame by frame.
Then make a 30s explainer clip with arrows and a voiceover.
```

> **8 · 视觉设计简报**

```python
Build [product] for [audience] who [situation].
It should feel [3 words]. Reference: [one real image or site].
First screen = the real product, not marketing.
Before finishing: Playwright screenshots on desktop + 390px mobile,
look at them, fix overlaps and anything generic. Show me both.
```

> **9 · 双方案并排对比**

```python
Build [option A] and [option B] in two subagents, separate worktrees,
same data and acceptance criteria: [criteria].
Screenshot both side by side, score every criterion, recommend one.
Don't merge.
```

> **10 · 生产级自我审计**

```python
Audit what you just built as the engineer who owns it in production.
Top 10 issues by impact with evidence (file:line, failing command,
screenshot). Include product gaps the spec missed.
Fix the top 3, prove each fix, list the rest for me.
```

---

### Astra 目前依然会翻车的地方

发布当晚的吹捧声浪铺天盖地，因此下面这份冷静视角显得尤为珍贵。Matt Shumer 表示自己在一周内给 Astra 狂烧了 4500 亿（450B）Token，他的评测是目前为止最客观平衡的一份：

![Figure 54](./images/figure-54.jpg)
*Matt Shumer（@mattshumer_ · 12月12日）*
*我花了一周时间烧了 4500 亿 Token 测试 GPT-6.3 Astra！极速 TLDR 评价：*
*优点：略聪明于 Fable 5.2；现象级的软件工程师；3D 能力断层第一；我用过沟通体验最好的模型；High 思考模式下出奇地快；极佳的设计品味……（附链接：My GPT-6.3 Astra Review，来自 somethingbig.ai；127 回复 · 80 转发 · 1,005 点赞）*

- **强项**：软件工程、3D 建模与渲染、沟通表达、设计品味、面向长任务的 Persistent 持久化模式；
- **短板**：作为个人通用 Agent 时，容易忘记大目标、倾向于把复杂问题“偷换简化”而不是正面攻克，而且没人催促时容易犯懒；
- **他的实际组合拳**：用 **Opus 5.5 担任总管**，去调度底下的 **6.3 干活节点（workers）**。

仔细对照一下，你就会发现他的每一条吐槽，恰恰对应前面所有章节的解法：**书面写死 Outcome 让它盯紧目标，写上 Verify 验收防它偷工减料简化问题，再加上一轮 Self-audit 逼它迈过“差不多得了”的及格线。**

---

### 你与 Astra 的第一个晚上（75 分钟上手计划）

1. 升级 Codex 并切换至 GPT-6.3 Astra，思考力度保持 `medium`（5 分钟）
2. 在你的主力代码仓库里跑一遍「Prompt 1（规则审计）」，审阅它给出的修改计划，安全删掉过时规则（20 分钟）
3. 把手头下一个真实任务改写成 `Goal / Context / Output / Boundary / Verify` 结构后跑起来（30 分钟）
4. 随手丢一段真实录音或录屏进 Codex，试跑「Prompt 6」或「Prompt 7」（10 分钟）
5. 在 `Settings › General` 中打开 Persistent 模式，发起一个带自动化测试验收的 `/goal` 任务（5 分钟）
6. 睡前从手机上给它发一次实时纠偏（Steer），第二天早上醒来直接看晨报（5 分钟）

---

### 结语

给 6.3 写提示词，核心工作其实是**做减法**。

你过去为较弱模型堆叠的条条框框，如今反而成了捆住 Astra 手脚的绳索；而你为了像保姆一样盯梢旧模型写下的步骤清单，恰恰是使用 6.3 效率最低的方式。

留给人类去做的事情更少了，但也更考验真功夫：**定义清晰的结果、立下硬核的验收标准，以及在成品不对味时果断说出“这不是我要的”的判断力。**

说清楚“完成”长什么样。把通往终点的路交给 Astra 去找。让它亲眼看着自己的作品交付。

*(原文末尾草稿注记：Covers (pick one; A is my pick))*

---

## 第三部分：评论区总结内容

### 1. 元信息与采样说明

- **原帖链接**：https://x.com/0xCodez/status/2131667061084446925
- **原作者**：Codez（`@0xCodez`）
- **采样视图与数量**：合并「相关（Relevance，130 条）」与「最近（Recency，59 条）」双视图去重后共 **140 条**；按时间降序截取最近 **100 条**有效公开回复作为分析窗口（**已触达 100 条上限**）。
- **样本时间跨度（UTC）**：`2026-12-16T07:21:03Z` 至 `2026-12-18T23:47:35Z`（集中于文章发布数日后的长尾转发与中文圈扩散高峰期）。

---

### 2. 总体概览与情绪分布

在 100 条样本评论中，预分类统计与人工复核结果如下（经逐条人工复核，未发现卖号、代理或币圈推广等漏网引流广告，**疑似垃圾/引流广告确认为 0 条**）：

| 评论类别 | 条数 | 占比 | 说明 |
| --- | ---: | ---: | --- |
| AI Bot / 工具召唤指令 | 60 | 60% | `@bot`（35 条）、`@grok`（24 条）、`@threadreaderapp`（1 条），以“总结/翻译成中文”为主 |
| 实质性人类讨论与定制提问 | 21 | 21% | 含一线实测印证、架构与上下文追问、质疑与反驳、跨模型迁移及 3 条较长的 Bot 定制指令 |
| 简短互动 / 致谢 / 短问 | 18 | 18% | 收藏致谢、观望求证（“真的有用吗”）、询问链接或满血版要求 |
| 原作者回复 | 1 | 1% | 礼节性致谢回应 |
| 疑似垃圾 / 伪装引流广告（已剔除） | 0 | 0% | 复核无漏网广告 |

```mermaid
flowchart LR
    T["采样窗口: 最近 100 条去重评论<br/>(总去重 140 条)"]
    T --> B["AI Bot / 工具召唤: 60 条 (60%)<br/>@bot 35 · @grok 24 · @threadreaderapp 1"]
    T --> H["实质讨论与定制提问: 21 条 (21%)<br/>实测认可 · 参数追问 · 理性质疑 · 跨工具迁移"]
    T --> S["简短互动与短问: 18 条 (18%)<br/>致谢收藏 · 求证效果 · 问链接/版本"]
    T --> A["原作者回复: 1 条 (1%)<br/>礼节性致谢"]
    T --> X["引流/垃圾广告: 0 条 (0%)<br/>已复核确认无漏网"]
```

> **一句话核心结论**：这是一篇被大量读者（尤其是中文开发者与进阶用户）当作“工具书”收藏并频繁召唤 `@bot`/`@grok` 翻译摘要的长文；人类实质讨论呈现**“一线实践者高度认同‘删旧规则’策略，但对默认上下文调优、任务分级成本以及文章整合度存在理性追问与质疑”**的务实氛围。

---

### 3. 原作者官方补充

在本次 100 条时间窗口内，原作者 `@0xCodez` 仅留下 1 条礼节性互动，暂无额外技术增补或链接勘误：

- **`@0xCodez`**（回复 `@RuuOnChain` 的夸赞）：*"Thanks mate. Happy it’s useful for you"* —— [原评链接](https://x.com/0xCodez/status/2133107371471962232)

---

### 4. 核心讨论主题归类

#### 4.1 一线实测印证与工作流重构（高度共鸣）

文章最核心的“给旧 `AGENTS.md` 做减法”观点在实操用户中获得了最直接的正向反馈：

- **规则自查立竿见影**：**`@Huang1ZZ`**（1 赞）表示拿到 GPT-6.3 Astra 后做的第一件事就是让模型扫描自己原有的规则，检查是否有束缚其发挥的地方，“一扫描果然……”印证了旧规则确实拖累新模型 —— [原评链接](https://x.com/Huang1ZZ/status/2133419415702225150)。
- **直接指导系统重构**：**`@Magical_Shooter`** 认为文章很有参考价值，并表示正在据此重构自己的开发系统 —— [原评链接](https://x.com/Magical_Shooter/status/2133322479867498545)。
- **工作流自动化落地与口碑传播**：**`@jrforeal`** 直接调用 `@bot` 要求基于本文输出一份“如何在现有工作流与系统中落地”的简报，待其审批后执行（[原评链接](https://x.com/jrforeal/status/2133972237934071963)）；**`@HaoHaofighting`**（[原评链接](https://x.com/HaoHaofighting/status/2133272634398044278)）、**`@OneAutumnMaple`**（[原评链接](https://x.com/OneAutumnMaple/status/2133778466784924046)）、**`@NqingyeN`**（[原评链接](https://x.com/NqingyeN/status/2133110044606816544)）与 **`@bigfacemiao123`**（[原评链接](https://x.com/bigfacemiao123/status/2133353386884112756)）等均明确表示少走了弯路、准备立即实测；**`@Xgchange86`** 甚至感叹“我开始相信我们能成为神仙了”（[原评链接](https://x.com/Xgchange86/status/2134073117693849701)）。

#### 4.2 批评、质疑与“人适应模型”的反思

评论区并非一边倒吹捧，高赞质疑直指内容聚合性质、Token 消耗观与产品交互范式：

- **质疑“大杂烩”与营销引流（本窗口最高赞人类评论）**：**`@cto_to17`**（6 赞）直言“完全看不懂——作者只是把所有东西混在一起”，认为 Token 该怎么花以后还是怎么花，即便小任务也应尽可能让模型全力以赴，并怀疑该长文主要是为了刷赞和引流 —— [原评链接](https://x.com/cto_to17/status/2133446437161582905)。
- **反思“提示词工程”本身的负担**：**`@MatGagnonTech`** 指出：“如果 Astra 足够聪明，能够主动适应我，而不是让我去适应它，那就好了……” —— [原评链接](https://x.com/MatGagnonTech/status/2133356785360568813)。
- **理性划定适用边界**：**`@edwardgu0428`** 强调，改写规则的前提是当前任务确实使用 GPT-6.3 Astra，而现实中并非所有任务都需要上 6.3，因此只需针对真正需要 Astra 的任务做调整，避免一刀切破坏其他模型的配置 —— [原评链接](https://x.com/edwardgu0428/status/2133638117387370753)。
- **观望与求证心态**：**`@VASKOTOOLS`**（[原评链接](https://x.com/VASKOTOOLS/status/2133169357991907728)）及简短互动中的 **`@FisherAyan55382`**（[原评链接](https://x.com/FisherAyan55382/status/2133219951674814884)）、**`@DonghaoHm`**（[原评链接](https://x.com/DonghaoHm/status/2133219853523620074)）均追问“有没有人实测过、到底有没有用”；**`@FuzzyRaf`** 则玩梗调侃“不如直接发一段 xQc 的剪辑视频”（[原评链接](https://x.com/FuzzyRaf/status/2133449740671209901)）。

#### 4.3 参数配置与机制细节追问

不少已上手 Codex 的开发者提出了非常具体的配置与迁移疑问：

- **Codex 默认上下文是否需要手动调高**：**`@GoodWay0223`** 追问，自己 Codex 当前默认上下文仍为 258K，是否有必要手动调高至 500K+ 或 800K+ —— [原评链接](https://x.com/GoodWay0223/status/2133223779736396278)。
- **用旧模型（6.2）反向转换新提示词是否有效**：**`@kikuchi_765`** 询问在 GPT-6.2 里让模型“把旧提示词转写成适合 6.3 的版本”是否靠谱 —— [原评链接](https://x.com/kikuchi_765/status/2133624931418353917)。
- **入门门槛与文档指向困惑**：**`@hb92419`** 困惑于“要把哪篇文章发给 Codex，搞不明白推特界面”（[原评链接](https://x.com/hb92419/status/2133800175101681957)）；短问中 **`@baitiaochen`** 询问是否必须用“满血版”（[原评链接](https://x.com/baitiaochen/status/2133259169247678674)），**`@duanxianjun`** 询问原文提到的参考链接在哪（[原评链接](https://x.com/duanxianjun/status/2133196829898768490)）。

#### 4.4 跨模型、跨工具与跨场景迁移

读者并不满足于只把这套方法用在 Codex + GPT-6.3 Astra 上，而是主动向其他模型与非代码场景外推：

- **跨模型测试（Claude 5.6 / Claude 指南）**：**`@Phillippe_Jayco`** 表示准备把这套方法论拿到 Claude 5.6 上实测反馈（[原评链接](https://x.com/Phillippe_Jayco/status/2133730943122980913)）；**`@FreakWeek356`** 顺势催更 Claude 专属指南（[原评链接](https://x.com/FreakWeek356/status/2133499045431714222)）。
- **个人 Agent 工具兼容**：**`@frichdandy`** 询问直接把这篇教程扔给自己的 Dot 是否也能生效 —— [原评链接](https://x.com/frichdandy/status/2133183004197654996)。
- **向学术科研迁移**：**`@Zhang0kk`** 借助 `@grok` 尝试将本文的“目标 + 边界 + 验证”范式转写为一份“基于给定文献库挖掘研究空白（research gaps）与前沿方向”的科研提示词 —— [原评链接](https://x.com/Zhang0kk/status/2133486006565531793)。

#### 4.5 AI Bot 召唤潮折射长文阅读痛点

高达 **60%**（若计入实质讨论中 3 条带定制指令的召唤则达 **63%**）的评论都是直接 `@bot` 或 `@grok` 要求“翻译成中文”“总结要点”“提炼可直接复制给 Codex/Astra 的配置步骤”（例如 **`@jony_yang78615`** 的 [原评链接](https://x.com/jony_yang78615/status/2133524709069443578)）。这既反映了本文信息密度高、英文篇幅长导致中文读者存在阅读与提取门槛，也说明大家更想要**可直接粘贴执行的最小配置清单**。

---

### 5. 实操建议与共识提炼

结合正文方法论与评论区的真实疑虑，可提炼出以下 5 条落地建议：

1. **优先做一次无损规则审计，而非凭感觉全删**：如 `@Huang1ZZ` 实测所示，直接让 **GPT-6.3 Astra 自己**对照 OpenAI 官方最新文档（`https://developers.openai.com/api/docs/guides/latest-model`）扫描 `AGENTS.md`，比用旧模型 GPT-6.2 去改写（回应 `@kikuchi_765`）更准确；同时遵循“先出 plan、逐条删测、严禁动安全边界”的原则。
2. **按模型区分规则作用域，避免一刀切**：采纳 `@edwardgu0428` 的提醒——若团队日常同时混用 GPT-6.2 Sol、Claude 5.6 与 GPT-6.3 Astra，不要把适用于弱模型的约束一锅端删除，而应按模型档位或目录/分支分层维护规则。
3. **关于 Codex 默认上下文（回应 `@GoodWay0223`）**：不必盲目把 Codex 默认的 ~258K–272K 上下文拉到 500K–800K；除非确有超大型 Monorepo 全库分析需求（此时更推荐走支持 1.05M 上下文的 API 或做好线程拆分），否则保持默认上限既省 Token 又能避免长上下文注意力稀释。
4. **给新人一条最清晰的起步指令（回应 `@hb92419`）**：不必把推特整页转发给 Codex，只需把 OpenAI 官方指南 URL `https://developers.openai.com/api/docs/guides/latest-model` 连同正文里的「Prompt 1（AGENTS.md 审计提示词）」直接粘贴到 Codex 对话框即可开跑。
5. **警惕“为了用 Persistent 而用 Persistent”**：结合 `@cto_to17` 对额度消耗的现实提醒，只有当任务具备**客观、可自动验证的验收标准**（单测、编译、`tsc --strict`、Playwright 截图/录屏自检）时，才值得开启 Persistent 模式；常规单文件修改用 medium 档或 GPT-6.2 Sol 性价比最高。
