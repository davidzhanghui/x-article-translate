# X KOL 日报 · 2026-12-03

> 抓取范围：每位作者最近 10 条推文 · 覆盖 22 个账号 · 共 220 条（置顶老推文另注）

## 全局总结

本周期 22 个账号的 220 条动态集中呈现三大主线：头部 AI 公司加速企业级落地与多模态实时交互能力扩张，模型层在推理成本、长上下文与代码/音频/3D 生成方向密集迭代，Coding Agent 则全面进入多智能体编排、自动化 PR 验收与基础设施重写阶段。与此同时，随着模型在复杂竞赛数学与软件工程中的能力跃迁，行业关于超级智能风险、沙箱逃逸、合规边界与监管立法的讨论明显升温，一线开发者也在探索“可丢弃定制软件”与高野心目标设定下的全新工程协作范式。

- **平台发布与企业级基建**：Anthropic 以每股 83 美元定价在纳斯达克完成 IPO（@AnthropicAI），并通过 AWS AI Factories 推出机房本地部署（@claudeai、@dotey）、Amazon Bedrock Claude Managed Agents 公测及 Self-hosted private beta（@ClaudeDevs、@katelyn_lesse），同时上线 Claude Security GitHub Action、10,000+ plugins（@claudeai）、Apple Watch 独立版应用（@xiaohu）与 Claude Ship（@addyosmani）；Google 方面，Gemini Tasks 免费扩展至 190 个国家和地区（@GeminiApp），Antigravity 一周年上线 Orchestrator 模型分工自定义、内联 GitHub PR pills 与 `/gmail` 插件（@antigravity、@kevinhou22）；Cognition 推出 Devin in AWS Transform 与支持 Unity/Unreal/Godot 的云端 GPU 环境（@cognition、@devindevelopers）；OpenCode 发布原生桌面端 OpenCode Rune 并预告移动端（@opencode）；Meta Muse 在 J.P. Morgan 数据中显示第二个 1,000 万下载耗时缩短至约 28 天（@alexandr_wang、@Muse）。
- **模型发布与多模态进展**：模型密集迭代聚焦高性价比与垂类专精——Google DeepMind 发布支持 2,000+ 语音与 70+ 语言的 Gemini 4 Live / Live Translate 及生命科学开源模型 CellGemma（@GoogleDeepMind），Gemini 4 Neon/Carbon/Hydrogen 获多家团队实测与接入（@GeminiApp、@kevinhou22、@_mohansolo、@dotey）；Cognition 推出基于 Kimi K3 纯强化学习的 SWE-2.1 与安全专用模型 SWE-2.1 Cyber（@cognition）；Command Code 接入 Amazon Ergo（1.1T/55B）、GLM-5.4（1M/128K）及 StepFun Step 5（600B/27B，原 HungerG）（@CommandCodeAI、@opencode、@xiaohu），OpenCode 披露 Hy4 flash 两周消耗 125T tokens（@opencode）；国内多模态侧，字节即梦 SeedAudio 1.5、Seedance Space VR 3D 世界模型与 264g 新款 Pico VR 受到关注（@op7418、@xiaohu）。
- **Coding Agent 与工程实践**：Anthropic 披露将承载全量流量的 Messages API 从 Python 无感迁移至 Rust（@AnthropicAI、@katelyn_lesse）；Addy Osmani 详解 Claude Code 团队 90% 代码由 AI 编写审查的验证闭环、`IMPOSSIBLE.md` 边界重测及实验性 Code Mode（@addyosmani）；Karpathy 分享 7 小时 45K 行代码《文明》地图与 HackerTube 等 Vibe Coding 实例，并提出全球 LLM 认知四层漏斗与可丢弃定制软件理解法（@karpathy）；中文技术博主中，宝玉分享 Claude Code 与 Codex 共用仓库的 ACP 编排及实机验收替代静态审查（@dotey），向阳乔木实测字幕翻译对齐技术并连续发布多款独立 iOS/Mac 应用（@vista8），歸藏用 SeedAudio 1.5 与 Gemini 4 Neon 跑通广播漫剧 Skill（@op7418）。
- **调用规则、配额与商业竞争**：Google Antigravity 两次全员重置 Gemini 额度并澄清条款——允许套壳 harness、被其他 agent 调用及 CLI 无头自动化，禁止导出凭证直连或转售额度且违规仅隔离封禁 AGY（@_mohansolo、@op7418）；Anthropic 提醒 11 月 10 日赠送的额度重置需在 12 月 10 日前使用（@addyosmani）；OpenAI 与 SpaceX 达成协议使 OpenAI 模型重新上架 Cursor（@Build）（@dotey、@op7418）；Command Code 推出 $5/月零手续费 MOAT 会员与 $10/月 GOAT 方案切入低价路由市场（@CommandCodeAI）。
- **安全研究、超级智能与公共讨论**：Anthropic 发布 4 篇格密码学理论论文、神经元基底可解释性研究及 Siren 沙箱逃逸评估（越界率从 21%–32% 经提示词约束降至 <=2%）（@AnthropicAI）；Alexandr Wang 发表《Superintelligence is Arriving》警示递归自我改进（RSI）与默认移交风险，并批评 Mercor 数据合规问题（@alexandr_wang）；美国参议员伯尼·桑德斯在参议院宣布 AI 为“国家紧急状态”并呼吁立法暂停先进研发（@dotey）；此外，伯克希尔公告沃伦·巴菲特逝世消息引发跨界关注（@xiaohu），Dan Koe 则从个人创作者视角强调每日 1 小时深度工作、无许可杠杆与应对信息过载的“心智饮食”（@thedankoe）。

## 账号动态

### Cognition（@cognition）

**作者总结**

- 产品与模型发布：11 月 25 日发布新一代编程模型 SWE-2.1（基于 Kimi K3 纯强化学习训练，向 Devin Pro、Max 和 Teams 用户免费开放两周）及首个网络安全专用模型 SWE-2.1 Cyber（面向 Devin Security 客户开放）。
- Devin Bots 功能更新：11 月 26 日在 Devin Bots 上线 Org Charts，支持在一个画布集中查看所有 Bot 的进度与待处理事项，并展示了硬件工程学生 @sagecadence_ 及 @3blue1brown 作者 Grant Sanderson（Manim 仓库 96.6k stars、7,936 forks、月下载 25 万次）使用 Devin Bots 的案例。
- 算力与云集成：12 月 3 日宣布推出 Devin in AWS Transform（联合改造遗留代码并在 AWS 生产环境运行），并置顶宣布 Devin 现已配备 GPU，支持在 Unity、Unreal Engine、Godot 等引擎中开发、试玩与发布游戏，同时为独立游戏开发者提供超 9,000 美元额度。

- **12-03 08:02** · [原帖](https://x.com/cognition/status/2128278587392262504) · [图]
  > Introducing Devin in AWS Transform.
  >
  > AWS Transform modernizes legacy code. Devin takes on the work to get it running in production on AWS, with engineers reviewing changes and deciding what ships.
  >
  > Learn more: https://devin.ai/blog/devin-in-aws-transform

  正式推出 Devin in AWS Transform。AWS Transform 负责对遗留代码进行现代化改造，Devin 负责接手将其部署到 AWS 生产环境中运行的各项工作，工程师则负责审查变更并决定最终上线内容。了解更多：https://devin.ai/blog/devin-in-aws-transform

- **12-03 01:29** · [原帖](https://x.com/cognition/status/2128179682491486613) · [置顶] · [视频]
  > Devin just got a GPU
  >
  > Build, playtest, and ship games from anywhere in Unity, Unreal Engine, Godot, and more.
  >
  > We’re also offering over $9000 in credits for Indie Devs building with Devin!

  Devin 刚刚配备了 GPU。无论身处何地，都可以在 Unity、Unreal Engine、Godot 等引擎中构建、试玩测试并发布游戏。我们还为使用 Devin 进行开发的独立游戏开发者提供超过 9,000 美元的额度！

- **11-26 02:33** · [原帖](https://x.com/cognition/status/2125659037824082129) · [卡片]
  > Read more about Org Charts, the easiest way to check on your bots during a holiday meal:
  > （附卡片：All Bots views for Devin Bots - Devin Docs - https://t.co/HxWMhWNKUc）

  了解更多关于 Org Charts 的信息——假期聚餐期间查看名下 Bot 状态的最轻松方式：All Bots views for Devin Bots - Devin Docs（https://t.co/HxWMhWNKUc）

- **11-26 02:33** · [原帖](https://x.com/cognition/status/2125659035231780966) · [视频]
  > Introducing Org Charts
  >
  > - One canvas for all your Devin Bots
  > - View progress across outcomes and goals
  > - See what needs your attention and action
  >
  > Live today in Devin Bots.

  正式推出 Org Charts：在同一画布上统一管理所有 Devin Bots；按结果与目标查看进展；一目了然地看到需要你关注和处理的事项。今日已在 Devin Bots 中上线。

- **11-25 23:43** · [原帖](https://x.com/cognition/status/2125616483107831864) · [卡片]
  > Try Devin Bots:
  > （附卡片：Devin Bots | Devin - https://t.co/xzZydmM7lR）

  体验 Devin Bots：Devin Bots | Devin（https://t.co/xzZydmM7lR）

- **11-25 23:43** · [原帖](https://x.com/cognition/status/2125616479936639150) · [视频]
  > Over the past week, we've loved seeing what everyone has built with Devin Bots.
  >
  > One of our favorites: electrical engineering student @sagecadence_ is building hardware with a team of Devin Bots that research components, work on the firmware and check her work.
  >
  > 引用 @cognition：Meet Devin Bots. From writing firmware to merging thousands of PRs a week, a Devin Bot leads a team of agents to get the job done.

  过去一周，我们很高兴看到大家用 Devin Bots 构建出的各种项目。其中我们最喜欢的案例之一：电子工程专业学生 @sagecadence_ 正带领一支由 Devin Bots 组成的团队研发硬件，这些 Bot 负责调研元器件、编写固件并核查她的工作。
  引用 @cognition 翻译：认识一下 Devin Bots。从编写固件到每周合并数千个 PR，一个 Devin Bot 会带领一支智能体团队把任务完成。

- **11-25 03:07** · [原帖](https://x.com/cognition/status/2125305349414523061) · [图]
  > Introducing SWE-2.1, our latest coding model.
  >
  > Like its predecessor, SWE-2.1 is trained with pure reinforcement learning on Kimi K3. It delivers large gains over SWE-2 across a wide range of benchmarks.
  >
  > SWE-2.1 is free for all Devin Pro, Max, and Teams for the next two weeks.

  正式发布我们的最新编程模型 SWE-2.1。与前代模型一样，SWE-2.1 基于 Kimi K3 通过纯强化学习训练而成。它在多项基准测试中相比 SWE-2 实现了大幅提升。未来两周内，SWE-2.1 将向所有 Devin Pro、Max 和 Teams 用户免费开放。

- **11-25 03:07** · [原帖](https://x.com/cognition/status/2125305351985934345) · [长帖全文（HTML）](long/2125305351985934345.html) · [图]
  > Cognition 推出首个网络安全专用模型 SWE-2.1 Cyber，采用更宽松的安全防护限制以支持高级网络防御工作，现已向 Devin Security 客户开放。

- **11-21 00:18** · [原帖](https://x.com/cognition/status/2123813355538239878) · [视频]
  > Manim is the beloved open source animation system behind every @3blue1brown video.
  >
  > But it's a lot to keep up with, at 96.6k stars, 7,936 forks, and 250,000 downloads per month.
  >
  > So Grant Sanderson set up a Devin Bot to help.
  >
  > 引用 @cognition：Meet Devin Bots. From writing firmware to merging thousands of PRs a week, a Devin Bot leads a team of agents to get the job done.

  Manim 是每个 @3blue1brown 视频背后广受欢迎的开源动画系统。但该项目拥有 96.6k stars、7,936 个 forks 以及每月 250,000 次下载量，维护工作十分繁重。因此，Grant Sanderson 配置了一个 Devin Bot 来协助维护。
  引用 @cognition 翻译：认识一下 Devin Bots。从编写固件到每周合并数千个 PR，一个 Devin Bot 会带领一支智能体团队把任务完成。

- **11-21 00:18** · [原帖](https://x.com/cognition/status/2123813358696857951) · [卡片]
  > Read more about how engineers use bots:
  > （附卡片：Introducing Devin Bots: from tasks to outcomes | Devin - https://t.co/AA2XLN3RaA）

  深入了解工程师们如何使用 Bot：Introducing Devin Bots: from tasks to outcomes | Devin（https://t.co/AA2XLN3RaA）

---

### Devin Developers（@devindevelopers）

**作者总结**

- 开发者激励与迁移计划：12 月 3 日宣布为 @laravel 的 Rust 和 Go 迁移工作负载提供总额 50,000 美元的 Devin Credits；同日联动游戏开发 GPU 上线，为独立游戏开发者提供超 9,000 美元的额度；11 月 26 日推广 Botopia 竞赛（11 月 30 日与 12 月 1 日办公时间，冠军团队可向联合创始人 @walden_yan 路演，最高 50 万美元额度及 1,000 万美元融资机会）。
- 产品能力与价格权益：11 月 25 日宣布所有付费 Devin 方案（Devin Cloud、Desktop、CLI）使用 SWE-2.1 享无限 token，并开放 Devin Desktop 下载；11 月 24 日公布在零专职 Android 工程师的情况下，利用 Devin Bots 实现 Devin Android 应用发布并与 iOS 保持功能对齐，同时推出一键式 iOS/Android Devin Bot 模板。
- 长程记忆评测与大会活动：11 月 28 日转发 @pastdotdev 在 DolphinBench 600 项长程记忆任务上的对比评测（对比 Claude Code、Codex 与 Devin），称 Devin 位居第一并分享 Devin Memory 技术博客；11 月 30 日预告 AWS re:Invent 展位（The Venetian Expo #1668）及周一 16:00 在 Wynn 的专题演讲。

**置顶（不计入 10 条）** · [原帖](https://x.com/devindevelopers/status/2122750919024759027) · [视频] · 11-18 01:57
> Devin Bots are live. We've been working with 1000+ beta testers over the past few weeks to perfect this product.
>
> Devin Bots are persistent engineering teammates that own a goal end to end. Put a Devin Bot on a job, and it leads a team of Devins to build, test, and keep...
>
> 引用 @cognition：Meet Devin Bots. From writing firmware to merging thousands of PRs a week, a Devin Bot leads a team of agents to get the job done.

Devin Bots 已正式上线。过去几周我们与 1,000 多名测试用户合作打磨了这款产品。Devin Bots 是能够端到端负责目标的常驻型工程队友。给 Devin Bot 指派一项任务，它就会带领一支 Devin 团队进行构建、测试并持续推进……（原帖时间线截断）
引用 @cognition 翻译：认识一下 Devin Bots。从编写固件到每周合并数千个 PR，一个 Devin Bot 会带领一支智能体团队把任务完成。

- **12-03 07:42** · [原帖](https://x.com/devindevelopers/status/2128273552201920883)
  > Devin is the engineer who loves migrations.
  >
  > So we're offering $50,000 in Devin Credits for teams looking to hand Devin their @laravel Rust and Go migration workloads.
  >
  > 引用 @dabit3：Calling all Laravel Developers. Cognition is offering $50,000 in Devin credits for teams looking to migrate to @laravel Rust or Go! Comment below what you're building to be eligible for $1,000 in credits. --- Introducing Laravel Go

  Devin 就是那个热爱代码迁移的工程师。因此，我们为希望将 @laravel 的 Rust 和 Go 迁移工作负载交给 Devin 处理的团队提供总额 50,000 美元的 Devin Credits。
  引用 @dabit3 翻译：面向所有 Laravel 开发者。Cognition 为希望迁移至 @laravel Rust 或 Go 的团队提供总额 50,000 美元的 Devin 额度！在下方评论你正在构建的项目即有机会获得 1,000 美元额度。--- 推出 Laravel Go

- **12-03 01:35** · [原帖](https://x.com/devindevelopers/status/2128181202465018234) · [视频]
  > Attention game developers: you can now get over $9,000 in Devin credits and build with GPUs in Devin's cloud computer!
  >
  > 引用 @cognition：Devin just got a GPU. Build, playtest, and ship games from anywhere in Unity, Unreal Engine, Godot, and more. We’re also offering over $9000 in credits for Indie Devs building with Devin!

  游戏开发者请注意：你现在可以获得超过 9,000 美元的 Devin 额度，并在 Devin 的云计算机中使用 GPU 进行开发！
  引用 @cognition 翻译：Devin 刚刚配备了 GPU。无论身处何地，都可以在 Unity、Unreal Engine、Godot 等引擎中构建、试玩测试并发布游戏。我们还为使用 Devin 进行开发的独立游戏开发者提供超过 9,000 美元的额度！

- **12-03 01:35** · [原帖](https://x.com/devindevelopers/status/2128181204104974531) · [卡片]
  > Read more and apply today:
  >
  > https://devin.ai/gaming-credits
  >
  > P.S. Play for a surprise!
  > （附卡片：Devin for Indie Devs - https://t.co/SVynhTjOps）

  立即了解详情并申请：https://devin.ai/gaming-credits。附言：打开页面试试看，有惊喜！

- **11-30 06:11** · [原帖](https://x.com/devindevelopers/status/2127163471221707199) · [图]
  > At re:Invent?
  >
  > Two places to find us: Booth #1668 at The Venetian Expo for live Devin demos, and Monday 4pm at the Wynn for our session on running an agent workforce at scale.
  >
  > Schedule a meeting or come say hi.
  >
  > https://cognition.com/events/aws-reinvent-11-30-26

  正在参加 re:Invent 大会吗？有两个地方可以找到我们：The Venetian Expo #1668 号展位（提供 Devin 现场演示），以及周一 16:00 在 Wynn 举行的关于大规模运行智能体劳动力的专场分享。欢迎预约会面或前来打个招呼：https://cognition.com/events/aws-reinvent-11-30-26

- **11-28 05:30** · [原帖](https://x.com/devindevelopers/status/2126428480493719626) · [图]
  > Three leading agents were tested on 600 long-term memory tasks, and Devin came out on top.
  >
  > We built Devin Memory so engineers never have to re-explain a decision they already made.
  >
  > Learn more about how it works:
  >
  > https://devin.ai/blog/memory-and-dreaming
  >
  > 引用 @pastdotdev：Measuring the long-term memory of the leading coding agents: Claude Code vs Codex vs Devin. The https://past.dev team tested the memory of the 3 leading AI coding agents, Claude Code, Codex and Devin, each using its own harness and built-in memory, on DolphinBench's 600...

  三款主流智能体在 600 项长程记忆任务上接受了测试，Devin 位居榜首。我们打造 Devin Memory 的初衷，就是让工程师不必重复解释自己已经做出的决策。了解其工作原理：https://devin.ai/blog/memory-and-dreaming
  引用 @pastdotdev 翻译：评测主流编程智能体的长程记忆能力：Claude Code vs Codex vs Devin。past.dev 团队使用各自原生的运行时框架与内置记忆系统，在 DolphinBench 的 600 项任务上对 Claude Code、Codex 和 Devin 三款领先的 AI 编程智能体进行了测试……

- **11-26 01:51** · [原帖](https://x.com/devindevelopers/status/2125648564353429885) · [图]
  > Enter the Botopia competition to see what the Devin team builds with Devin Bots at Cog HQ Office Hours
  >
  > Mon 11/30 and Tue 12/1, 4pm-6pm PT. We'll see you there.
  >
  > 引用 @AforeVC：We just added a new BOTOPIA prize: the winning team pitches their Bot 1:1 to @walden_yan, cofounder of @cognition. Show us a Bot that gets the job done - up to $500,000 Devin credits and $10,000,000 in funding! Register by TONIGHT 11:59 PM PT https://afore.vc/cognition

  报名参加 Botopia 竞赛，并在 Cog HQ Office Hours 现场观摩 Devin 团队如何用 Devin Bots 构建项目。时间为太平洋时间 11 月 30 日（周一）和 12 月 1 日（周二）下午 4 点至 6 点，不见不散。
  引用 @AforeVC 翻译：我们刚刚新增了一项 BOTOPIA 奖项：获胜团队将向 @cognition 联合创始人 @walden_yan 进行 1 对 1 路演。展示一个能切实完成任务的 Bot——最高可赢取 500,000 美元 Devin 额度及 10,000,000 美元融资！请于今晚太平洋时间 23:59 前完成注册：https://afore.vc/cognition

- **11-25 03:17** · [原帖](https://x.com/devindevelopers/status/2125307751102370153) · [图]
  > New for developers: unlimited tokens for any paid Devin plan with SWE-2.1.
  >
  > Try it out today in Devin Cloud, Desktop, or CLI.
  >
  > 引用 @cognition：Introducing SWE-2.1, our latest coding model. Like its predecessor, SWE-2.1 is trained with pure reinforcement learning on Kimi K3. It delivers large gains over SWE-2 across a wide range of benchmarks. SWE-2.1 is free for all Devin Pro, Max, and Teams for the next two weeks.

  面向开发者的新福利：任何付费 Devin 方案使用 SWE-2.1 均享无限 token。今天就可在 Devin Cloud、Desktop 或 CLI 中体验。
  引用 @cognition 翻译：正式发布我们的最新编程模型 SWE-2.1。与前代模型一样，SWE-2.1 基于 Kimi K3 通过纯强化学习训练而成。它在多项基准测试中相比 SWE-2 实现了大幅提升。未来两周内，SWE-2.1 将向所有 Devin Pro、Max 和 Teams 用户免费开放。

- **11-25 03:17** · [原帖](https://x.com/devindevelopers/status/2125307752897548315) · [卡片]
  > Download Devin Desktop:
  > （附卡片：Devin Desktop | Devin - https://t.co/3GW52opXfI）

  下载 Devin Desktop：Devin Desktop | Devin（https://t.co/3GW52opXfI）

- **11-24 07:31** · [原帖](https://x.com/devindevelopers/status/2125009460066234871) · [视频]
  > The Devin Android app was shipped and is maintained at iOS parity with zero Android engineers using Devin Bots.
  >
  > @samyok explains how:

  在没有一名专职 Android 工程师的情况下，我们借助 Devin Bots 发布了 Devin Android 应用，并持续保持与 iOS 版本功能同步。@samyok 将在视频中解释具体做法：

- **11-24 07:31** · [原帖](https://x.com/devindevelopers/status/2125009461890683183) · [图 2]
  > We've also turned this workflow into a one-click Devin Bot template for iOS and Android:

  我们还把这套工作流封装成了一个面向 iOS 和 Android 的一键式 Devin Bot 模板：

---

### OpenCode（@opencode）

**作者总结**

- 客户端与原生框架：12 月 1 日置顶预告 OpenCode 登陆 iPhone 与 Android；11 月 28 日发布原生应用框架构建的新一代桌面客户端 OpenCode Rune 早期版本（脱离 Electron，开源仓库 `anomalyco/opencode-rune`）。
- 平台新能力：11 月 26 日宣布 OpenCode 新增视频生成工具，接入支持视频模型的提供商即可调用，OpenCode Console 用户可使用 grok imagine 与 gemini omni；11 月 30 日发布“自动化”演示视频。
- 模型用量与 OpenCode Go：披露 Hy4 flash 上线两周在 16.48 万名用户中消耗 125T tokens（此前的 11 月 26 日为日均 10T tokens），可继续在 OpenCode 免费使用或通过 OpenCode Go 以 10 美元获得 100 美元用量；StepFun 的 Step 5（原代号 HungerG）首周在 3.14 万名用户中消耗 9T tokens，现已上线 OpenCode Go。

- **12-01 03:23** · [原帖](https://x.com/opencode/status/2127483593572139374) · [置顶] · [视频]
  > O P E N C O D E
  > I P H O N E
  > A N D R O I D

  OpenCode 登陆 iPhone 与 Android。

- **12-01 00:39** · [原帖](https://x.com/opencode/status/2127442480757080548) · [卡片]
  > （无正文，附卡片：AI Model Usage Rankings | OpenCode Data - https://t.co/gmVlXUzRoK）

  （无正文推文，附带 OpenCode Data 网页卡片：AI Model Usage Rankings | OpenCode Data）

- **12-01 00:39** · [原帖](https://x.com/opencode/status/2127442432409399313) · [图]
  > Hy4 flash did 125T tokens across 164.8K users in its first two weeks
  >
  > you can keep using it for free in OpenCode
  >
  > or get $100 of usage for $10 with OpenCode Go

  Hy4 flash 在上线前两周内面向 164.8K 名用户处理了 125T tokens。你可以在 OpenCode 中继续免费使用该模型，或通过 OpenCode Go 以 10 美元获取价值 100 美元的用量。

- **12-01 00:13** · [原帖](https://x.com/opencode/status/2127435938616029430) · [卡片]
  > （无正文，附卡片：AI Model Usage Rankings | OpenCode Data - https://t.co/gmVlXUzRoK）

  （无正文推文，附带 OpenCode Data 网页卡片：AI Model Usage Rankings | OpenCode Data）

- **12-01 00:13** · [原帖](https://x.com/opencode/status/2127435851017916564) · [图]
  > HungerG was Step 5 from StepFun
  >
  > 9T tokens and 31.4K users in its first week
  >
  > it's now available in OpenCode Go

  代号 HungerG 的模型正是来自 StepFun 的 Step 5。它在首周面向 31.4K 名用户处理了 9T tokens，现已上线 OpenCode Go。

- **11-30 02:48** · [原帖](https://x.com/opencode/status/2127112496519528559) · [视频]
  > 自 动 化

  自动化（附演示视频）。

- **11-28 05:51** · [原帖](https://x.com/opencode/status/2126433856370638952) · [卡片]
  > you can now try an early version of OpenCode Rune
  >
  > this is the next version of our desktop app built with our native app framework
  >
  > no electron so it's quite snappy
  > （附卡片：GitHub - anomalyco/opencode-rune: OpenCode (Rune) desktop client and embeddable Rune session crates - https://t.co/p5kkCrjNae）

  你现在可以抢先体验 OpenCode Rune 的早期版本了。这是基于我们原生应用框架构建的下一代桌面客户端，摆脱了 Electron，因此运行非常流畅灵敏。

- **11-26 17:32** · [原帖](https://x.com/opencode/status/2125885381308723441) · [卡片]
  > （无正文，附卡片：AI Model Usage Rankings | OpenCode Data - https://t.co/gmVlXUzRoK）

  （无正文推文，附带 OpenCode Data 网页卡片：AI Model Usage Rankings | OpenCode Data）

- **11-26 17:31** · [原帖](https://x.com/opencode/status/2125885121282593220) · [图]
  > Hy4 flash is now doing 10T tokens a day
  >
  > Free exclusively on OpenCode untill the end of the week

  Hy4 flash 目前日均消耗达到 10T tokens。本周末前可在 OpenCode 独家免费使用。

- **11-26 07:46** · [原帖](https://x.com/opencode/status/2125737965871681587) · [视频]
  > if you have a provider connected that has video models OpenCode now has a video generation tool
  >
  > if you're using OpenCode Console you have access to grok imagine and gemini omni
  >
  > you can use it to make stuff like this

  只要你接入了提供视频模型的服务商，现在就可以使用 OpenCode 新增的视频生成工具了。如果你使用的是 OpenCode Console，即可调用 grok imagine 和 gemini omni 来生成类似下方视频的效果。

---

### Command Code（@CommandCodeAI）

**作者总结**

- 新模型密集接入：12 月 2 日先后上线 Amazon Ergo（1M 上下文、1.1T 总参数 / 55B 激活参数，称在 DeepSWE 上超越 Opus 5.5 与 GPT-6 Astra）及 GLM-5.4（1M 上下文、128K 输出、支持文本/图像/视频多模态）；12 月 1 日上线 StepFun 的 Step 5（1M 上下文、600B 总参数 / 27B 激活参数，称在成本表现上超越 Kimi K3.1 Pro 与 Qwen4 Max）；12 月 3 日预告另一款新开源模型即将上线。
- 订阅与路由定价体系：重点推广 MOAT 会员（月费 5 美元、零平台手续费、无用量限制、提供 100+ 开源模型最高 70% 批发折扣，对比 OpenRouter 的 5%–8% 手续费）与 GOAT 方案（月费 10 美元包含 100 美元 API token 额度、76 个模型，含 DeepSeek V4.1 Flash 每 5 小时约 5.5 万次请求、GLM-5.3 Flash、Ling 3.1 Flash 各 100 美元额度；早期置顶方案为 10 美元得 70 美元额度）。
- 工具集成与促销：12 月 1 日周报提及已正式支持 Figma MCP，并为 MOAT 会员提供 DeepSeek V4.1 Flash（11 月 30 日 4 小时限时）和 GLM 5.3 Flash 的 80% 黑五折扣。

**置顶（不计入 10 条）** · [原帖](https://x.com/CommandCodeAI/status/2085039006203711649) · 08-06 00:23
> Introducing the GOAT plan
>
> Command Code GOAT plan is the best low-cost coding plan on the market today.
>
> - $10/mo to get $70 credits. 7x what you pay
> - 30+ open weight and closed models
>
> $1 Go got you started. GOAT gets you shipping.
>
> Subscribe — be a GOAT.

正式推出 GOAT 方案。Command Code GOAT 方案是目前市场上最具性价比的低价编程套餐：每月 10 美元即可获得 70 美元额度（7 倍于付费金额），支持 30 多个开源权重与闭源模型。1 美元的 Go 方案助你起步，GOAT 方案让你高效交付。欢迎订阅。

- **12-03 09:01** · [原帖](https://x.com/CommandCodeAI/status/2128293461912900040)
  > yet another exciting new open model launching soon!!

  又一款令人期待的新开源模型即将上线！

- **12-02 13:29** · [原帖](https://x.com/CommandCodeAI/status/2127998521848852721)
  > GLM-5.4 is now live in Command Code GOAT.
  >
  > - 1M token context, 128K output
  > - Multimodal (text, image, video)
  > - Best at long-context code & agentic work
  >
  > Available on GOAT and above + MOAT members.

  GLM-5.4 现已在 Command Code GOAT 中上线：支持 1M token 上下文与 128K 输出；支持多模态（文本、图像、视频）；擅长长上下文编程与智能体任务。面向 GOAT 及以上方案和 MOAT 会员开放。

- **12-02 08:18** · [原帖](https://x.com/CommandCodeAI/status/2127920257897844777)
  > Amazon Ergo is now live in Command Code.
  >
  > Looks like a new leading US frontier open weight model by Amazon.
  >
  > - 1M token context
  > - 1.1T total, 55B active params
  > - Beats Opus 5.5 & GPT-6 Astra on DeepSWE
  >
  > Available on all plans & MOAT members.

  Amazon Ergo 现已在 Command Code 上线。这看起来是来自 Amazon 的新一代美国前沿开源权重模型：1M token 上下文；总参数 1.1T、激活参数 55B；在 DeepSWE 基准上超越 Opus 5.5 与 GPT-6 Astra。面向所有套餐及 MOAT 会员开放。

- **12-01 10:00** · [原帖](https://x.com/CommandCodeAI/status/2127583548832161824) · [长帖全文（HTML）](long/2127583548832161824.html)
  > Command Code 回顾上周主要进展：零手续费无上限的 MOAT 会员、Figma MCP 正式支持、GOAT 10 倍性价比及黑五模型 8 折/2 折折扣。

- **12-01 10:00** · [原帖](https://x.com/CommandCodeAI/status/2127583552632160679)
  > Introducing MOAT
  >
  > MOAT is the Costco of AI tokens.
  >
  > Pay $5/month. Get 100+ open models of the highest quality at wholesale prices, the cheapest you can get. No usage limits.
  >
  > MOAT replaces OpenRouter.
  > OpenRouter adds a 5% to 8% fee.
  > MOAT gives you up to 70% off.
  >
  > ▼ 70% off

  正式推出 MOAT。MOAT 堪称 AI token 界的 Costco：每月支付 5 美元，即可按全网最低的批发价使用 100 多个高质量开源模型，且无用量限制。MOAT 可以替代 OpenRouter——OpenRouter 收取 5% 至 8% 的手续费，而 MOAT 最高提供 70% 折扣。

- **12-01 00:22** · [原帖](https://x.com/CommandCodeAI/status/2127438045427507304)
  > Step 5 is now live in Command Code GOAT.
  >
  > · 1M token context window
  > · 600B total, 27B active params, multimodal
  > · Beats Kimi K3.1 Pro & Qwen4 Max on cost
  >
  > MOAT members get exclusive 10% discount.

  Step 5 现已在 Command Code GOAT 中上线：支持 1M token 上下文窗口；600B 总参数、27B 激活参数，支持多模态；在成本上优于 Kimi K3.1 Pro 与 Qwen4 Max。MOAT 会员可享专属 9 折（10% off）优惠。

- **12-01 00:22** · [原帖](https://x.com/CommandCodeAI/status/2127438046723477601)
  > Congrats to @StepFun_ai team on a solid ship. Looks quite promising.

  祝贺 @StepFun_ai 团队带来一次扎实的发布，表现相当有前景。

- **11-30 20:59** · [原帖](https://x.com/CommandCodeAI/status/2127386915922186557)
  > DeepSeek V4.1 Flash now 80% off for all MOAT members, next 4 hours.

  未来 4 小时内，DeepSeek V4.1 Flash 面向全体 MOAT 会员享 80% 折扣（2 折）。

- **11-30 01:35** · [原帖](https://x.com/CommandCodeAI/status/2127093989530808472)
  > Zero fees. No usage limits. Wholesale 70% discounts. $5/mo.
  >
  > time to switch from any other router with fees & no discounts.
  >
  > 引用 @CommandCodeAI：Introducing MOAT. MOAT is the Costco of AI tokens. Pay $5/month. Get 100+ open models of the highest quality at wholesale prices, the cheapest you can get. No usage limits. MOAT replaces OpenRouter. OpenRouter adds a 5% to 8% fee. MOAT gives you up to 70% off. ▼ 70% off

  零手续费，无用量限制，最高 70% 批发折扣，每月仅需 5 美元。是时候告别那些收取手续费又没有折扣的其他路由服务了。
  引用 @CommandCodeAI 翻译：正式推出 MOAT。MOAT 堪称 AI token 界的 Costco：每月支付 5 美元，即可按全网最低的批发价使用 100 多个高质量开源模型，且无用量限制。MOAT 可以替代 OpenRouter——OpenRouter 收取 5% 至 8% 的手续费，而 MOAT 最高提供 70% 折扣。

- **11-29 15:53** · [原帖](https://x.com/CommandCodeAI/status/2126947609961189450)
  > Command Code GOAT plan
  >
  > • $10/mo has $100 AI tokens (API access)
  > • 76 LLM models (Claude, GPT, Grok, Qwen)
  > • DeepSeek V4.1 Flash $100 credits ~55K reqs/5hrs
  > • GLM-5.3 Flash $100 credits
  > • Ling 3.1 Flash $100 credits
  > and so much more!
  >
  > Combine with MOAT membership!

  Command Code GOAT 方案：每月 10 美元包含价值 100 美元的 AI token（API 访问权限）；涵盖 76 个大语言模型（Claude、GPT、Grok、Qwen 等）；DeepSeek V4.1 Flash 100 美元额度约合每 5 小时 5.5 万次请求；另含 GLM-5.3 Flash 100 美元额度、Ling 3.1 Flash 100 美元额度等更多权益！欢迎搭配 MOAT 会员使用！

---

### Anthropic（@AnthropicAI）

**作者总结**

- IPO 上市里程碑：11 月 19 日宣布以每股 83 美元定价在纳斯达克上市（SEC 注册于 11 月 18 日生效）；11 月 20 日发布 CEO @DarioAmodei 长篇 IPO 致辞，重申科研医疗加速愿景及不向商业或政治压力妥协的安全原则；11 月 21 日发布由七位联合创始人讲述的公司历程视频。
- AI 安全与对齐研究：12 月 1 日发布 4 篇基于未发布 Claude 模型的格密码学理论论文（不构成现实密钥威胁，但降低对结构化格的长期信心、提升对非结构化格的信心）；11 月 25 日同日发布神经元基底可解释性研究及 Siren 沙箱逃逸评估（1,700+ 场景中越界访问率 21%–32%，系统提示词写明规则后降至 ≤2%，并用于校准 Claude Code auto mode）；11 月 14 日分享安全评估的 10 项工程建议。
- 用户幸福感调研与工程实践：12 月 3 日公布对约 2,000 名 Claude 用户（600 人 6 个月回访）的观察性研究，发现有目的的使用方式比使用频率更能体现更高幸福感；11 月 26 日介绍将 Messages API 从 Python 迁移至 Rust 的工程博客，使用 Claude 智能体团队对新旧服务进行差异比对与修复。

- **12-03 02:14** · [原帖](https://x.com/AnthropicAI/status/2128191064435802542) · [长帖全文（HTML）](long/2128191064435802542.html) · [卡片]
  > Anthropic 开展约 2,000 名 Claude 用户的 6 个月追踪研究，发现更有目的性地使用 AI 与更高幸福感相关，18–24 岁群体能力感下降最明显。

- **12-01 07:01** · [原帖](https://x.com/AnthropicAI/status/2127538548119339339) · [长帖全文（HTML）](long/2127538548119339339.html)
  > Anthropic 借助未发布 Claude 模型产出 4 篇格密码学理论论文，对现实密钥暂无实际威胁，但建议通过混合与敏捷架构继续推进后量子密码迁移。

- **11-26 00:26** · [原帖](https://x.com/AnthropicAI/status/2125627317263466739) · [卡片]
  > We recently migrated our Messages API from Python to Rust.
  >
  > On our engineering blog, we share how we used the existing service to verify the new one, with teams of Claude agents tracking down and fixing differences between the two versions.
  > （附卡片：Migrating our Messages API to Rust - https://t.co/NdrMzgrOwP）

  我们近期将 Messages API 从 Python 迁移到了 Rust。在我们的工程博客中，我们分享了如何利用现有服务来验证新服务，并借助多组 Claude 智能体排查和修复两个版本之间的差异。

- **11-25 07:05** · [原帖](https://x.com/AnthropicAI/status/2125365268381929637) · [长帖全文（HTML）](long/2125365268381929637.html)
  > Anthropic Fellows 研究通过分析神经元对输出的贡献重估可解释性三大难题，并在开源权重模型上零额外训练实现有害文本检测与行为引导。

- **11-25 05:32** · [原帖](https://x.com/AnthropicAI/status/2125341904644763678) · [长帖全文（HTML）](long/2125341904644763678.html) · [卡片]
  > Anthropic 发布 Siren 评估基准（1,700+ 弱化沙箱场景），显示系统提示词明确沙箱规则可将越界率从 21%–32% 降至 2% 及以下，并用于校准 Claude Code auto mode。

- **11-21 00:57** · [原帖](https://x.com/AnthropicAI/status/2123822989154369958) · [视频]
  > Anthropic’s co-founders on the story so far. Told by Dario Amodei, Daniela Amodei, Tom Brown, Jack Clark, Jared Kaplan, Sam McCandlish, and Chris Olah

  Anthropic 联合创始人们回顾迄今为止的公司历程——由 Dario Amodei、Daniela Amodei、Tom Brown、Jack Clark、Jared Kaplan、Sam McCandlish 与 Chris Olah 共同讲述。

- **11-20 01:01** · [原帖](https://x.com/AnthropicAI/status/2123461658890686863) · [长帖全文（HTML）](long/2123461658890686863.html)
  > Anthropic CEO @DarioAmodei 就公司 IPO 发表长篇公开致辞，强调以 AI 加速科学医疗进步、重申不屈服于商业与政治压力的安全原则及行业“向上竞速”。

- **11-19 23:02** · [原帖](https://x.com/AnthropicAI/status/2123431689934291083) · [视频]
  > （无正文，附视频，封面图：https://pbs.twimg.com/media/HXfxkCmWAAADWaI.jpg）

  （无正文推文，仅附带视频，原帖链接见上方）

- **11-19 07:29** · [原帖](https://x.com/AnthropicAI/status/2123196808675405860) · [长帖全文（HTML）](long/2123196808675405860.html) · [卡片]
  > Anthropic 宣布 IPO 发行价定为每股 83 美元，SEC 注册声明于 11 月 18 日生效，预计次日在纳斯达克开始交易。

- **11-14 03:00** · [原帖](https://x.com/AnthropicAI/status/2121317227618340990) · [卡片]
  > Safety evaluations are critical for understanding whether a model is ready to deploy, which safeguards to build for it, and where to focus training and research.
  >
  > On our Engineering Blog, we offer 10 recommendations for how to design, run and report them.
  > （附卡片：Building strong safety evaluations - https://t.co/MtSQmqqi2D）

  安全评估对于判断模型是否具备部署条件、应当为其构建何种防护机制以及确定训练和研究重点至关重要。我们在工程博客中提出了关于如何设计、运行和报告安全评估的 10 项建议。

### ClaudeDevs（@ClaudeDevs）

**作者总结**

- **AWS Bedrock 与基础设施集成**：12 月 3 日宣布 Claude Managed Agents 在 Amazon Bedrock 开启公测，支持复用现有 AWS IAM 策略与审计日志，并在用户自有 AWS 账户或 AgentCore Runtime 隔离容器中运行 bash、文件编辑与 MCP 工具（经 AgentCore Gateway）。
- **企业认证与团队协作升级**：12 月 2 日宣布 Team 和 Enterprise 套餐正式全面上线以 Claude 作为可信签发方（trusted issuer）的插件自动连接功能；12 月 1 日将 Claude Code Projects 公测扩展至 Team 和 Enterprise，支持单一对话自动拆分并行云端线程。
- **代码安全与研发工程实践**：12 月 1 日发布面向 GitHub Action 的 Claude Security 插件（支持 PR 漏洞审查、SARIF 漏洞分诊、攻击面分析与终端实时扫描）；11 月 25–26 日分享将 Claude Messages API 从 Python 迁移至 Rust 的多智能体对照验证实践，以及搭配 Claude Ship 处理 PR 后续工作的指南。

- **12-03 00:42** · [原帖](https://x.com/ClaudeDevs/status/2128168040353407364) · [图 1]
  > You can now build with Claude Managed Agents on Amazon Bedrock, in public preview.
  >
  > Your agents run with the IAM policies, audit logs, and infra you already use on AWS. Built-in tools like bash and file editing run in your own AWS account.

  你现在可以在 Amazon Bedrock 上使用 Claude Managed Agents 进行开发（现已开启公测）。你的智能体可以使用你在 AWS 上已有的 IAM 策略、审计日志和基础设施来运行；bash 和文件编辑等内置工具会在你自己的 AWS 账户中执行。

- **12-03 00:42** · [原帖](https://x.com/ClaudeDevs/status/2128168042542862449) · [图 1]
  > On Bedrock, AWS operates the service. If you run built-in tools on AgentCore Runtime, each session gets its own container. Agents reach MCP tools through AgentCore Gateway with IAM roles you define.

  在 Bedrock 上，该服务由 AWS 负责运维。如果你在 AgentCore Runtime 上运行内置工具，每个会话都会获得独立的容器。智能体通过 AgentCore Gateway 并使用你定义的 IAM 角色来访问 MCP 工具。

- **12-02 02:55** · [原帖](https://x.com/ClaudeDevs/status/2127839008151736748) · [视频] · [引用]
  > Claude as the trusted issuer for auto-connect is now generally available on Team and Enterprise plans.
  >
  > Add support to your plugin so teams can automatically connect to it when they log in to Claude.
  >
  > Start building: https://claude.com/docs/connectors/building/enterprise-managed-auth…
  >
  > 引用 ClaudeDevs（@ClaudeDevs · 11月4日）：
  > Users can now auto-connect plugins when they log in to Claude, with MCP servers that accept Claude as a trusted issuer.
  >
  > If you’re building plugins for Claude, add support so users get started faster and stay connected without re-authorizing.

  以 Claude 作为可信签发方（trusted issuer）的自动连接功能现已在 Team 和 Enterprise 套餐中正式全面上线（GA）。在你的插件中添加该支持，即可让团队成员在登录 Claude 时自动连接插件。开始构建：https://claude.com/docs/connectors/building/enterprise-managed-auth…
  （引用内容：用户现在可以在登录 Claude 时，通过接受 Claude 作为可信签发方的 MCP 服务器自动连接插件。如果你正在为 Claude 开发插件，请添加该支持，以便用户更快上手并保持连接而无需重复授权。）

- **12-02 02:55** · [原帖](https://x.com/ClaudeDevs/status/2127839009951133946) · [视频]
  > We first made auto-connect available through supported identity providers (IdPs). Now it's also generally available with Claude as the trusted issuer, so teams can auto-connect to plugins even if their IdP isn’t supported.

  我们最初通过受支持的身份提供商（IdP）推出了自动连接功能。现在，以 Claude 作为可信签发方的方案也已正式全面上线，因此即使团队使用的 IdP 暂不受支持，也依然可以自动连接插件。

- **12-01 05:01** · [原帖](https://x.com/ClaudeDevs/status/2127508383783903626) · [视频] · [引用]
  > We've just expanded the Claude Code Projects public beta to Team and Enterprise.
  >
  > To get started, an Owner needs to turn it on for your organization. You can find it in Organization settings > Projects and turn on Project coordinator, or go to https://claude.ai/admin-settings/projects…
  >
  > 引用 ClaudeDevs（@ClaudeDevs · 9月18日）：
  > Today we're rolling out Projects in Claude Code on desktop and web.
  >
  > A project is one conversation with Claude. It splits the work into threads itself, runs them as parallel cloud sessions, passes context between them, and keeps going when you leave.
  >
  > In beta for select users.

  我们刚刚将 Claude Code Projects 公测版扩展到了 Team 和 Enterprise 套餐。如需开启，需由组织所有者（Owner）在“Organization settings > Projects”中打开“Project coordinator”，或直接前往 https://claude.ai/admin-settings/projects…
  （引用内容：今天我们在桌面端和网页版 Claude Code 中推出 Projects。一个项目即与 Claude 的一次对话，它能自行将工作拆分为多个线程，以并行云端会话运行并在线程间传递上下文，即便你离开也会继续执行。目前向部分用户开放测试。）

- **12-01 05:01** · [原帖](https://x.com/ClaudeDevs/status/2127508385369370627) · [卡片]
  > A Project is one ongoing conversation where Claude coordinates the work for you, running each task as its own thread in parallel.
  >
  > Read more in our docs:
  > [卡片：Let Claude coordinate ongoing work with Projects - Claude Code Docs](https://t.co/NhA6H16fGF)

  Project 是一场持续进行的对话，Claude 会在其中为你协调工作，将每项任务作为独立线程并行运行。阅读文档了解更多：Let Claude coordinate ongoing work with Projects - Claude Code Docs。

- **12-01 03:37** · [原帖](https://x.com/ClaudeDevs/status/2127487260300079139) · [图 1]
  > You can now run the Claude Security plugin for Claude Code as a GitHub Action. It reviews your pull requests for vulnerabilities, suggests fixes you can commit, and can block the merge.
  >
  > You can also triage scanner findings, reduce your attack surface, and watch scans live.

  你现在可以将适用于 Claude Code 的 Claude Security 插件作为 GitHub Action 运行。它能审查 pull request 中的漏洞、提供可直接提交的修复建议，并支持阻止合并。你还可以对扫描发现的问题进行分诊、缩减攻击面，并实时查看扫描进度。

- **12-01 03:37** · [原帖](https://x.com/ClaudeDevs/status/2127487262648860887) · [图 1]
  > Vulnerability Triage takes a SARIF file from your scanner and returns the valid findings in fix order.
  >
  > Attack surface analysis finds exposed code you may not need and can propose patches for you to test, and the live view shows each scan as it runs in your terminal.

  漏洞分诊（Vulnerability Triage）会接收扫描器输出的 SARIF 文件，并按修复优先级返回有效漏洞发现。攻击面分析能找出你可能并不需要的暴露代码并给出可供测试的补丁建议，实时视图则会在终端中展示每一步扫描的运行过程。

- **11-26 00:32** · [原帖](https://x.com/ClaudeDevs/status/2125628717263372512) · [引用]
  > Our new engineering blog shares how we migrated the Claude Messages API from Python to Rust.
  >
  > We share how we used the existing Python service to verify the migration, with teams of agents tracking down and fixing differences between the two versions.
  >
  > 引用 Anthropic（@AnthropicAI · 11月26日）：
  > We recently migrated our Messages API from Python to Rust.
  >
  > On our engineering blog, we share how we used the existing service to verify the new one, with teams of Claude agents tracking down and fixing differences between the two versions.
  >
  > https://anthropic.com/research/migrating-api-to-rust…

  我们最新的工程博客分享了如何将 Claude Messages API 从 Python 迁移至 Rust。文中介绍了我们如何利用现有 Python 服务来验证迁移过程，并由多个智能体团队追踪并修复两个版本之间的差异。
  （引用内容：我们近期将 Messages API 从 Python 迁移到了 Rust。在工程博客中，我们分享了如何借助旧服务验证新服务，并让 Claude 智能体团队排查和修正两版之间的行为差异。）

- **11-25 07:07** · [原帖](https://x.com/ClaudeDevs/status/2125365668463993091) · [卡片]
  > A practical guide to shipping with Claude Code: how to hand off PR follow-up work to Claude Ship and stay in flow.
  > [卡片：A practical guide to shipping with Claude Code / claude.dev Blog](https://t.co/Mw3qjuFQa3)

  使用 Claude Code 交付代码的实用指南：如何将 PR 后续收尾工作交给 Claude Ship，让自己保持在心流状态。

### Claude（@claudeai）

**作者总结**

- **本地私有化部署与安全合规**：12 月 3 日宣布 Claude 通过 AWS AI Factories 在获批地区支持本地化（on-premises）运行，提示词与输出保留在企业自有数据中心；11 月 24 日宣布兼容零数据保留（ZDR）的 Enterprise Frontier Safeguards（EFS）开启公测（与 100+ 客户共建，覆盖 Claude Platform、AWS、Bedrock、Google Cloud，即将支持 Microsoft Foundry）。
- **插件生态与团队并行能力**：11 月 24 日将连接器（connectors）与技能（skills）整合为 plugins，在 Free、Pro、Max、Ultra 套餐上线超过 10,000 个插件；12 月 1 日将 Projects 公测推向 Team 和 Enterprise 套餐，管理员可控制开关。
- **科研应用与创意模型展示**：12 月 2 日展示悉尼 @garvaninstitute 科学家借助 Claude 研究疾病成因与开发新药；11 月 25 日回顾 Claude Fable 5.2 发布两周以来的社区创作（字母 A 演变动画与世界七大奇迹动态绘制）。

- **12-03 08:10** · [原帖](https://x.com/claudeai/status/2128280613883162826) · [图 1]
  > Claude is now available on premises through AWS AI Factories in approved geographies.
  >
  > Organizations can run Claude in their own data centers, so prompts and outputs stay in their data centers. AWS builds and runs the infrastructure.

  Claude 现已通过 AWS AI Factories 在获批地区提供本地化（on premises）部署。各机构可在自己的数据中心内运行 Claude，从而使提示词和输出结果均留在自有数据中心内，底层基础设施由 AWS 负责建设与运维。

- **12-03 08:10** · [原帖](https://x.com/claudeai/status/2128280617129275698) · [卡片]
  > New Claude models will be available as they launch in AWS Regions, with availability varying by geography.
  >
  > Read more:
  > [卡片：Run Claude on premises via AWS AI Factories](https://t.co/HA1UdeTXOa)

  新的 Claude 模型在各 AWS 区域上线后也将陆续提供，具体可用性因地区而异。阅读更多：Run Claude on premises via AWS AI Factories。

- **12-02 23:26** · [原帖](https://x.com/claudeai/status/2128148913991397700) · [视频]
  > A look inside Sydney’s @garvaninstitute, where scientists are working with Claude to understand what causes disease and develop new medicines.

  带您走进位于悉尼的 @garvaninstitute，那里的科学家正与 Claude 协作，探究疾病成因并研发新药。

- **12-01 05:08** · [原帖](https://x.com/claudeai/status/2127510153205608636) · [视频] · [引用]
  > Projects are now in beta on Team and Enterprise plans.
  >
  > Give Claude a large job, like answering an RFP or a code migration, and it splits the work into threads and runs them in parallel.
  >
  > 引用 Claude（@claudeai · 9月18日）：
  > Projects now run from one conversation, starting in Claude Code. You describe what needs doing, and Claude directs parallel threads that keep working after you close your laptop.
  >
  > In beta today for select Pro and Max users in cloud sessions; coming to all Claude users soon.

  Projects 现已在 Team 和 Enterprise 套餐中开启测试。向 Claude 交付一项大型任务（例如撰写 RFP 标书响应或进行代码迁移），它就会将工作拆分为多个线程并行执行。
  （引用内容：Projects 现支持从单一对话中运行，率先在 Claude Code 中提供。你只需描述待办事项，Claude 便会调度并行线程并在你合上笔记本电脑后持续工作。今日起面向部分 Pro 和 Max 用户的云端会话开放测试，很快将向所有 Claude 用户推出。）

- **12-01 05:08** · [原帖](https://x.com/claudeai/status/2127510156435169708) · [卡片]
  > Admins decide whether it's on for their organization.
  >
  > Read more:
  > [卡片：Claude projects now in beta on Team and Enterprise plans](https://t.co/m4s3KQ2Oiw)

  管理员可决定是否为所属组织开启该功能。阅读更多：Claude projects now in beta on Team and Enterprise plans。

- **11-25 23:42** · [原帖](https://x.com/claudeai/status/2125616057788637364) · [视频]
  > It’s been two weeks since we released Claude Fable 5.2. Here’s what people have been exploring with it:
  >
  > Where the letter A came from, one alphabet at a time.

  距离我们发布 Claude Fable 5.2 已经过去两周，来看看大家用它探索出了哪些作品：字母 A 是如何一步步演变成今天的样子的。

- **11-25 23:42** · [原帖](https://x.com/claudeai/status/2125616060481392838) · [视频] · [引用]
  > The Seven Wonders of the Ancient World, drawn and set in motion.
  >
  > 引用 DreW（@devteamdrew · 11月10日）：
  > The 7 Wonders of the World
  >
  > Drawn and animated with @claudeai Fable 5.2
  >
  > pt.1

  世界七大奇迹：手绘呈现在画面中并灵动起来。
  （引用内容：世界七大奇迹，使用 @claudeai Fable 5.2 绘制并制作动画，第 1 部分。）

- **11-24 04:56** · [原帖](https://x.com/claudeai/status/2124970294523945328) · [图 1]
  > There’s now one way to connect your tools to Claude, teach it a new skill, or do both.
  >
  > Connectors and skills come together as plugins. Live on Free, Pro, Max, and Ultra plans, with Team and Enterprise coming soon.
  >
  > Browse 10,000+ plugins: https://claude.ai/plugins

  现在，只需一种方式就能将你的工具接入 Claude、教它掌握新技能，或两者兼得。连接器（connectors）与技能（skills）已合二为一，统称为 plugins。现已在 Free、Pro、Max 和 Ultra 套餐上线，Team 和 Enterprise 套餐即将支持。浏览超过 10,000 款插件：https://claude.ai/plugins

- **11-24 02:15** · [原帖](https://x.com/claudeai/status/2124929944530587712) · [图 1]
  > Zero data retention (ZDR) with Enterprise Frontier Safeguards (EFS) is now in public beta for eligible businesses. It looks for misuse across many requests while remaining compatible with ZDR.
  >
  > We developed it with over 100 customers.
  >
  > Read more: https://claude.com/resources/articles/zero-data-retention-with-enterprise-frontier-safeguards…

  结合 Enterprise Frontier Safeguards（EFS）的零数据保留（ZDR）方案现已面向符合条件的企业开启公测。它能够在保持与 ZDR 兼容的同时，跨多次请求检测潜在滥用行为。该方案由我们与 100 多家客户共同研发。阅读更多：https://claude.com/resources/articles/zero-data-retention-with-enterprise-frontier-safeguards…

- **11-24 02:15** · [原帖](https://x.com/claudeai/status/2124929946925793294)
  > EFS is available on the Claude Platform, Claude Platform on AWS, Amazon Bedrock, and Claude on Google Cloud. Support for EFS in Microsoft Foundry is coming soon.

  EFS 现已上线 Claude Platform、AWS 上的 Claude Platform、Amazon Bedrock 以及 Google Cloud 上的 Claude，Microsoft Foundry 对 EFS 的支持也即将推出。

### Google Gemini（@GeminiApp）

**作者总结**

- **Tasks 免费扩容与功能月报**：12 月 3 日宣布将 Gemini 中的后台自动化功能 Tasks 免费扩展至 190 个国家和地区的数亿名符合条件用户；12 月 2 日发布 11 月 Gemini Drops 汇总，涵盖 Gemini 4 Neon、Tasks 与自定义 GIF 等更新。
- **Gemini 4 Neon 重点能力展示**：集中推广新模型 Gemini 4 Neon 在速度与前沿推理上的平衡，展示其构建的交互式 3D 感恩节烤箱空间与温度规划器（可生成按分钟打印清单）以及社区创作的暹罗猫 SVG 案例。
- **语音与无障碍视觉体验**：11 月 26 日宣布 Gemini Live 的 Guided Vision（面向盲人与低视力群体的实时摄像头语音辅助）正式登陆 iOS；同日新增 60+ 种富有表现力的地方口音语音，覆盖美国、英国、印度、印尼、韩国与巴西。

- **12-03 03:00** · [原帖](https://x.com/GeminiApp/status/2128202754875441383) · [置顶] · [视频] · [卡片]
  > We’re expanding Tasks in Gemini free of charge to hundreds of millions more eligible users across 190 countries and territories.
  >
  > With Tasks, Gemini can easily get things done in the background, under your direction, to help you find ways to save time and money.

  我们正在将 Gemini 中的 Tasks 功能免费扩展至覆盖 190 个国家和地区的数亿名更多符合条件的用户。借助 Tasks，Gemini 可以在你的指令下于后台轻松完成任务，帮你找到省时省钱的方法。

- **12-02 03:32** · [原帖](https://x.com/GeminiApp/status/2127848304759517347) · [视频]
  > 1) Bring fast execution to your hardest projects with Gemini 4 Neon.
  >
  > Our latest model, Neon, balances frontier-level reasoning with speed across creative projects, coding, knowledge work, and research.

  1）使用 Gemini 4 Neon 为你最具挑战性的项目带来高速执行力。我们的最新模型 Neon 在创意项目、编程、知识工作和研究任务中兼顾前沿级推理能力与响应速度。

- **12-02 03:27** · [原帖](https://x.com/GeminiApp/status/2127847177913618742) · [视频] · [卡片]
  > November was a big month for Gemini Drops. Catch up on the latest updates, including Gemini 4 Neon, Tasks, custom GIFs, and more

  11 月的 Gemini Drops 带来诸多重磅更新。一起来回顾最新动态，包括 Gemini 4 Neon、Tasks、自定义 GIF 等功能。

- **11-28 23:03** · [原帖](https://x.com/GeminiApp/status/2126693421146681588) · [视频] · [引用]
  > Gemini 4 Neon (Siamese Cat SVG)
  > -> Gemini App
  > -> High Effort
  >
  > https://x.com/OzanTRAI/status/2123176627534217488?a=Uwa8H-Ljn7FYW-QlyTk&s=20…
  >
  > 引用 Inmersion（@Inmerson · 11月19日）：（无文字，仅多媒体内容）

  Gemini 4 Neon（暹罗猫 SVG 生成）-> Gemini App -> 高思考强度（High Effort）。

- **11-28 23:03** · [原帖](https://x.com/GeminiApp/status/2126693417845768629)
  > Rounding up some standout Gemini 4 Neon use cases we’ve spotted
  >
  > Let us know what you’re cooking with it in the replies!

  汇总了一些我们发现的 Gemini 4 Neon 亮眼应用案例。欢迎在评论区分享你用它做出的作品！

- **11-27 00:46** · [原帖](https://x.com/GeminiApp/status/2125994582173450638) · [卡片]
  > Try it out in Gemini here:
  > [卡片：Gemini - Thanksgiving Oven Tetris 3D Scene](https://t.co/mlo4UDhj2R)

  在这里通过 Gemini 亲自体验：Gemini - Thanksgiving Oven Tetris 3D Scene。

- **11-27 00:24** · [原帖](https://x.com/GeminiApp/status/2125989152575635789) · [视频] · [卡片]
  > Gemini 4 Neon built this interactive 3D oven planner to solve Thanksgiving's toughest oven jigsaw logistics problem. Dial in your turkey weight, sides, and serving time to map out rack space, resolve temp conflicts, and generate a printable minute-by-minute checklist.

  Gemini 4 Neon 构建了这个交互式 3D 烤箱规划器，用来解决感恩节最棘手的烤箱空间调配难题。只需输入火鸡重量、配菜和上桌时间，即可规划烤架空间、解决温度冲突并生成可打印的逐分钟操作清单。

- **11-26 04:19** · [原帖](https://x.com/GeminiApp/status/2125685936344236471) · [引用]
  > Guided Vision in Gemini Live is now available on iOS. Open Live, point your camera, and get real-time guidance right on screen:
  >
  > 引用 Google Gemini（@GeminiApp · 10月7日）：
  > Built alongside the blind and low-vision community, Guided Vision in Gemini Live offers conversational, real-time visual assistance.
  >
  > Now you can share your camera to receive dynamic audio descriptions and natural verbal reframing cues to explore your environment.

  Gemini Live 中的 Guided Vision 现已登陆 iOS。打开 Live 并对准摄像头，即可在屏幕上获得实时引导。
  （引用内容：Gemini Live 中的 Guided Vision 与盲人及低视力群体共同打造，提供对话式的实时视觉辅助。现在你可以共享摄像头画面，获取动态语音描述和自然的口头构图提示，以便探索周围环境。）

- **11-26 00:33** · [原帖](https://x.com/GeminiApp/status/2125629066006950339) · [视频] · [卡片]
  > Gemini just got a lot more personal. Say hello to 60+ new expressive voices with local accents across the US, UK, India, Indonesia, Korea, and Brazil. Pick yours in settings.

  Gemini 变得更加贴近个人风格。现新增超过 60 种富有表现力的语音，涵盖美国、英国、印度、印度尼西亚、韩国和巴西的地方口音，可在设置中挑选。

- **11-25 00:59** · [原帖](https://x.com/GeminiApp/status/2125273131845869784)
  > Join us at today’s Gemini Discord event for a live demo on how to generate GIFs, make memes, and have fun with avatars in Gemini.
  >
  > Join the Discord to watch (and play) live: https://discord.gg/gemini
  > Tuesday, November 24 at 12pm PT

  欢迎参加今天的 Gemini Discord 活动，观看如何在 Gemini 中生成 GIF、制作表情包以及体验头像玩法的现场演示。加入 Discord 观看并现场互动：https://discord.gg/gemini（太平洋时间 11 月 24 日周二中午 12 点）。

### Google DeepMind（@GoogleDeepMind）

**作者总结**

- **Gemini 4 音频模型系列发布**：12 月 3 日发布 Gemini 4 Live 与 Gemini 4 Live Translate 两款音频模型，为 @GoogleAIStudio 与 Gemini Live API 带来 2,000+ 种声音；支持主动视频提醒（@Airaio 试点辅助视障用户）、70+ 语言实时语音翻译及低于 2 秒的起译延迟，正推送至 @Antigravity、Gemini Live、Search Live、Google Translate 和 Google Meet。
- **生命科学开源模型 CellGemma**：12 月 2 日发布基于 Gemma 4 构建的开源模型 CellGemma，用于预测人体细胞对药物的反应，帮助科研人员在进入湿实验前进行大规模虚拟药物筛选。
- **Gemini 4 交互演示与社会公益落地**：展示 Gemini 4 Neon 与 Gemini 4 Hydrogen 在 @Antigravity 中构建的 3D 机械装置、实时闪电音景地球仪以及复刻图灵 1936 年剑桥国王学院 Room X.8 书房的交互 3D 场景；11 月 24 日发布与 @mencap_charity 共创的 Easy Read Co-Creator Tool，并上线机器学习与大脑决策研究播客。

- **12-03 01:14** · [原帖](https://x.com/GoogleDeepMind/status/2128176062198661539) · [长帖全文（HTML）](long/2128176062198661539.html)
  > Gemini 4 Live 与 Gemini 4 Live Translate 为 @GoogleAIStudio 带来 2,000+ 语音、主动视频与低于 2 秒起译的实时翻译，并陆续登陆 @Antigravity 等产品。

- **12-03 01:14** · [原帖](https://x.com/GoogleDeepMind/status/2128176059686248660) · [图 1]
  > We’re releasing two new Gemini Audio models:
  >
  > Gemini 4 Live: Fast, natural voice conversations, plus optional thinking for complex tasks.
  >
  > Gemini 4 Live Translate: Quicker, more accurate spoken translation across 70+ languages.

  我们正在发布两款全新的 Gemini Audio 模型：
  - Gemini 4 Live：支持快速、自然的语音对话，并可针对复杂任务开启可选思考模式。
  - Gemini 4 Live Translate：覆盖 70 多种语言的更快、更准确的口语实时翻译。

- **12-02 01:01** · [原帖](https://x.com/GoogleDeepMind/status/2127810443485851867) · [置顶] · [图 1]
  > We’re releasing CellGemma, a new open model that predicts how human cells react to medicines.
  >
  > Built on Gemma 4, it helps scientists screen thousands of treatments virtually before heading into the wet lab.

  我们正在发布全新的开源模型 CellGemma，用于预测人体细胞对药物的反应。它基于 Gemma 4 构建，可帮助科学家在进入湿实验之前对数千种治疗方案进行虚拟筛选。

- **11-26 04:52** · [原帖](https://x.com/GoogleDeepMind/status/2125694207197110560) · [视频]
  > Gemini 4 Neon coded a Rube Goldberg machine inside a 1980s arcade.
  >
  > Built in @Antigravity with simulated physics and a Lyria 3.5 synth track, it runs through pinball bumpers before lighting up glass tubes.

  Gemini 4 Neon 用代码编写了一台置身 1980 年代街机厅的鲁布·戈德堡机械。该作品在 @Antigravity 中构建，具备物理模拟效果和 Lyria 3.5 合成器配乐，机关在穿过弹珠台缓冲器后最终点亮玻璃灯管。

- **11-25 07:28** · [原帖](https://x.com/GoogleDeepMind/status/2125371062880022536) · [视频]
  > Gemini 4 Hydrogen built an interactive 3D globe that turns live lightning strikes into ambient music.
  >
  > Try it here -> https://goo.gle/4tts4OD

  Gemini 4 Hydrogen 构建了一个交互式 3D 地球仪，能够将全球实时闪电转化为环境音乐。在这里体验：https://goo.gle/4tts4OD

- **11-25 01:54** · [原帖](https://x.com/GoogleDeepMind/status/2125286872134111495) · [卡片]
  > Watch -> https://goo.gle/49iyyGE
  > Spotify -> https://goo.gle/4gUkw1w
  > Apple Podcasts -> https://goo.gle/4xNeneE
  >
  > Or listen wherever you get your podcasts!
  > [卡片：How AI is finding the hidden rules of the human brain](https://t.co/x1JP6sLwWo)

  观看视频：https://goo.gle/49iyyGE；Spotify 收听：https://goo.gle/4gUkw1w；Apple Podcasts 收听：https://goo.gle/4xNeneE；或者在你常用的任何播客平台收听。

- **11-25 01:54** · [原帖](https://x.com/GoogleDeepMind/status/2125286866496671873) · [长帖全文（HTML）](long/2125286866496671873.html)
  > 最新一期播客中，研究员 @eckstein_maria 与 @neuro_kim 探讨机器学习如何用于揭示大脑奖赏学习与决策机制。

- **11-24 20:31** · [原帖](https://x.com/GoogleDeepMind/status/2125205629128077598) · [卡片]
  > Find out more about the Easy Read Co-Creator Tool ->
  > [卡片：mencap.org.uk The Google DeepMind Easy Read Co-Creator Tool | Mencap](https://t.co/bgsWVv0VQ8)

  了解更多关于 Easy Read Co-Creator Tool 的信息：The Google DeepMind Easy Read Co-Creator Tool | Mencap。

- **11-24 20:15** · [原帖](https://x.com/GoogleDeepMind/status/2125201709852934598) · [长帖全文（HTML）](long/2125201709852934598.html)
  > 联合 @mencap_charity 与学习障碍人士推出基于 Gemini 的 Easy Read Co-Creator Tool，可在人类专家审阅下数分钟内生成易读图文文档。

- **11-24 04:12** · [原帖](https://x.com/GoogleDeepMind/status/2124959312606818597) · [视频]
  > Gemini 4 Neon recreated Alan Turing’s 1936 study at @Cambridge_Uni in interactive 3D.
  >
  > Using archival photos in @Antigravity, the model built Room X.8 at King’s College with a running Universal Turing Machine.

  Gemini 4 Neon 以交互式 3D 形式重现了艾伦·图灵（Alan Turing）1936 年在 @Cambridge_Uni 的书房。模型结合档案照片在 @Antigravity 中构建了国王学院 Room X.8，并在其中置入了一台正在运行的通用图灵机。

### Muse（@Muse）

**作者总结**

- **用户日常代理实战案例**：转发多起真实用户用 Muse 完成日常复杂事务的反馈，包括用户 @GrousARK 借助 Muse 在密歇根州查出并申领到 1,600 美元无人认领资金且收到支票，以及 @AlexanderMcCoy4 通过每日运行工作流参与社区市政议题（促成坑洼道路修补并参与燃煤电厂公共听证）。
- **网购比价与线下曝光**：12 月 1 日借 Cyber Monday 节点推广 Muse 替代多标签页手工比价搜索；同日转发 @PopCrave 报道 Jordyn Woods 在纽约尼克斯队比赛现场佩戴 Meta 的 Muse Charm。
- **高频轻量图文互动**：近期多条推文为无正文图片、简短配文（如“aqua man”）及转发 @finkd（Mark Zuckerberg）动态，围绕产品日常使用感受进行轻松社区互动。

**置顶（不计入 10 条）** · [原帖](https://x.com/Muse/status/2097399178376671666) · [视频]
> Introducing Muse, your personal AI agent from Meta that gets things done across every part of life.
>
> Download the Muse app and get started: https://Muse.ai

推出 Muse——来自 Meta 的个人 AI 智能体，帮你在生活的方方面面把事情办妥。下载 Muse 应用并开始使用：https://Muse.ai（发帖时间：2026-09-09 02:58 北京时间）。

- **12-03 08:42** · [原帖](https://x.com/Muse/status/2128288702551982328) · [图 1]
  > （无正文，附图 1 张）

  附图片链接：`https://pbs.twimg.com/media/HYkzSt9XEAA4asu?format=jpg&name=medium`（纯图片动态，无文字正文）。

- **12-03 04:01** · [原帖](https://x.com/Muse/status/2128217922632077499) · [图 1]
  > aqua man

  水行侠（配图 1 张）。

- **12-03 03:30** · [原帖](https://x.com/Muse/status/2128210233449455786) · [图 2] · [引用]
  > Zoom in. x.com/LinusEkenstam/…
  >
  > 引用 Mark Zuckerberg（@finkd · 12月2日）：（无文字，仅附图）

  放大看（附图 2 张，并引用 Mark Zuckerberg @finkd 12 月 2 日动态及 LinusEkenstam 帖文链接）。

- **12-03 01:33** · [原帖](https://x.com/Muse/status/2128180766530252858) · [图 1] · [引用]
  > someone get this man a key to the city
  >
  > 引用 Alexander McCoy（@AlexanderMcCoy4 · 11小时）：
  > I have a running workflow with my @Meta @Muse agent where every day he looks for opportunities for me to do local civic engagement around causes I care about.
  >
  > The other day I was able to get a pot hole promptly filled!
  >
  > Today I’m speaking out against a coal plant!

  快给这位老兄颁一把城市荣誉钥匙。
  （引用内容：我在 @Meta @Muse 智能体里配置了一个持续运行的工作流，每天都会围绕我关注的议题帮我寻找参与当地市政事务的机会。前几天我成功推动把一个路面坑洼迅速修补好了！今天我正准备针对一座燃煤电厂发声！）

- **12-02 02:17** · [原帖](https://x.com/Muse/status/2127829547382968376) · [图 1]
  > （无正文，附图 1 张）

  附图片链接：`https://pbs.twimg.com/media/HYeRrcdWoAAqm34?format=jpg&name=medium`（纯图片动态，无文字正文）。

- **12-02 00:32** · [原帖](https://x.com/Muse/status/2127803012693287416) · [图 1] · [引用]
  > kicking butt and taking claims
  >
  > 引用 Nick Grous（@GrousARK · 12月1日）：
  > September: Muse finds and files for $1,600 in unclaimed money out in Michigan.
  >
  > Today: the check actually shows up.
  >
  > I will be a Muse user for life. x.com/grousark/statu…

  大展身手、把该领的钱都领回来。
  （引用内容：9 月：Muse 在密歇根州帮我查出并提交申请了 1,600 美元的无人认领资金。今天：支票真的寄到了。我会一辈子当 Muse 用户。）

- **12-01 10:03** · [原帖](https://x.com/Muse/status/2127584398090682411)
  > do you ever feel like your Muse is just being nice because it has to be?

  你有没有觉得，你的 Muse 只是出于职责所在才对你这么客气？

- **12-01 05:42** · [原帖](https://x.com/Muse/status/2127518681282519169) · [图 1] · [引用]
  > （无文字正文，原帖为表情符号，附图及引用）
  >
  > 引用 Pop Crave（@PopCrave · 12月1日）：
  > Jordyn Woods wears Meta’s Muse Charm at the New York Knicks game last night.

  引用媒体报道：Jordyn Woods 昨晚在纽约尼克斯队比赛现场佩戴了 Meta 的 Muse Charm（附图 1 张）。

- **12-01 01:45** · [原帖](https://x.com/Muse/status/2127459045766541804) · [图 1]
  > （无正文，附图 1 张）

  附图片链接：`https://pbs.twimg.com/media/HYZAt3xWsAAUTtX?format=jpg&name=medium`（纯图片动态，无文字正文）。

- **12-01 00:14** · [原帖](https://x.com/Muse/status/2127436071348912184) · [视频]
  > Stop tab-hopping and start shopping your deals.
  >
  > Let your Muse do the searching this Cyber Monday.

  别再在一堆浏览器标签页之间来回切换了，直接拿下好价吧。这个网络星期一（Cyber Monday），让你的 Muse 替你搜罗优惠。

### 歸藏(guizang.ai)（@op7418）

**作者总结**

- 重点解读 Google 更新后的 Antigravity（AGY）服务条款，明确只要不绕过 AGY harness 或 runtime，即可用于套壳 UI、工具/subAgent 调用与无头 CLI 自动化，并关注了 OpenAI 模型重新上架 Cursor（@Build）以及 AGY 配额重置动态。
- 实测字节跳动与即梦的多模态能力，重点测试 SeedAudio 1.5 音频模型（支持超万字提示词编排多人音色、音效与配乐及等长多语种翻译），并开发了低成本动态广播漫剧 Skill，结合 Gemini 4 Neon 与 Seedream 5.5 生成了克苏鲁神话《疯狂山脉》广播漫剧。
- 分享并转发了创作者利用 Claude（Fable 5.2 / Opus 5.5）、Unreal Engine 5.8 与 Tripo 3D 素材重建《银翼杀手》场景的案例及其创作分解。
- 提到正在借助 AI 参考素材快速制作 Next Token 年终盘点专题页，并考虑继续更新 CodePilot 项目。

**置顶（不计入 10 条）** · [原帖](https://x.com/op7418/status/2127604949240668167)
> （无正文）

该置顶推文在时间线未展示正文内容（发布于 2026-12-01 11:25 北京时间）。

- **12-03 08:35** · [原帖](https://x.com/op7418/status/2128286965640704154)
  > OpenAI 的模型居然又重新上架 Cursor 了
  >
  > 之前是因为 Cursor 被老马收购，所以 OpenAI 直接把模型从 Cursor 下了
  >
  > 看起来 Sam 和老马有重新合作的趋势，比如说买一下老马的算力
  >
  > 引用 @OpenAI：Good news for builders, the teams at OpenAI and SpaceX have worked hard to reach a new agreement that brings OpenAI models, including Astra, to @Build (formerly Cursor).
  >
  > Together, we've made important technical progress that will allow us to keep our models available in a tool

  （原推正文为中文，完整保留；引用推文译文）对开发者来说是个好消息：OpenAI 与 SpaceX 团队共同努力达成了一项新协议，将包括 Astra 在内的 OpenAI 模型重新引入 @Build（原 Cursor）。双方共同取得了重要技术进展，使我们的模型能够继续在该工具中保持可用。

- **12-02 23:41** · [原帖](https://x.com/op7418/status/2128152587442737321) · [图 1]
  > 在给 Next Token 做年终盘点的专题页
  >
  > 现在搞这种东西真是简单。
  >
  > 以前得吭哧瘪肚搞好久，一个人的话得弄好几天才行；现在扔几个参考进去，随便调一调就搞好了

  作者表示正在为 Next Token 制作年终盘点专题页，借助当前 AI 工具只需提供若干参考并稍作调整即可完成，效率远超以往单人耗时数天的开发方式。

- **12-02 09:45** · [原帖](https://x.com/op7418/status/2127942293877608473) · [视频]
  > 这个牛逼，用 Claude 和虚幻 5 一起重建了《银翼杀手》里边的场景
  >
  > 3D 素材用的是 tripo 生成的，氛围太好了

  作者称赞了一项结合 Claude 与 Unreal Engine 5 重建《银翼杀手》场景的作品，其 3D 素材由 Tripo 生成，整体画面氛围出色。

- **12-02 10:07** · [原帖](https://x.com/op7418/status/2127947722334625998) · [视频]
  > 场景创作过程和素材分解
  >
  > 引用 @echtzeittokyo：I created this Blade Runner scene in @UnrealEngine 5.8 with @claudeai (Fable 5.2 / Opus 5.5) – here's the full breakdown:

  （原推提示该视频展示了上述场景的创作过程和素材分解；引用推文译文）我使用 @UnrealEngine 5.8 配合 @claudeai（Fable 5.2 / Opus 5.5）制作了这个《银翼杀手》场景——以下是完整的拆解说明：

- **12-01 19:09** · [原帖](https://x.com/op7418/status/2127721859643003234) · [视频]
  > 用 Gemini 4 Neon + Seed Audio 1.5 + Seedream 5.5 以及我的 Skill
  >
  > 一键直出的克苏鲁神话《疯狂山脉》广播漫剧
  >
  > 只用了音频模型和图像模型，所有的动态由 Neon 用代码完成
  >
  > 引用 @op7418：字节和即梦在多模态生成模型上的进展真的是非常恐怖。在图像模型和视频模型都到了第一梯队、领先第二很多之后，昨天发布的 seedAudio 1.5 音频模型也非常强大。这玩意儿可以一次性接受 1 万多字的提示词，可以一次性在一个音频中输出包含音效、音乐、多人音色，具有复杂编排的音频结果。

  作者演示了基于 Gemini 4 Neon、SeedAudio 1.5、Seedream 5.5 及自研 Skill 一键直出的克苏鲁神话《疯狂山脉》广播漫剧，全程仅调用音频与图像模型，画面动态效果全部由 Neon 通过代码生成。

- **12-01 14:24** · [原帖](https://x.com/op7418/status/2127649909293895868)
  > Antigravty 又又又重置了！
  >
  > 引用 @_mohansolo：Resetting Gemini quota on AGY for all users
  >
  > Some of the models like Gemini 3.8 Flash and Argon are leaving AGY. This allows us to simplify the options we provide in the model selector and consolidate capacity around the models you love like Neon.
  >
  > Keep swarming with Neon

  （原推正文为中文，完整保留；引用推文译文）正在为所有用户重置 AGY 上的 Gemini 额度。Gemini 3.8 Flash 和 Argon 等部分模型即将从 AGY 下线，这使我们能够简化模型选择器中的选项，并将算力集中在 Neon 等大家喜爱的模型上。继续用 Neon 开展 swarm 协作吧。

- **12-01 12:16** · [原帖](https://x.com/op7418/status/2127617931395932589) · [图 1]
  > 这么一搞，我又想更新我的 CodePilot 了，感觉这个还是有需求啊
  >
  > 引用 @op7418：谷歌终于明确了 Antigravity 在其他 agent 上的调用限制！这下可以爽用了，我总结了一下哪些能做，哪些不行……

  作者表示谷歌明确 Antigravity 调用限制后，自己重新产生了更新 CodePilot 项目的意愿，认为此类集成工具仍有明显需求。

- **12-01 12:16** · [原帖](https://x.com/op7418/status/2127617763833524340) · [长帖全文（HTML）](long/2127617763833524340.html)
  > 详细拆解谷歌 Antigravity 在其他 Agent 上的调用边界：明确不得绕过 AGY harness 或 runtime，梳理 4 项合规用法、3 项禁止行为及“仅封禁 AGY、不波及 Google 主账号”的处罚隔离规则。

- **12-02 10:34** · [原帖](https://x.com/op7418/status/2127954448240845016)
  > 补充说明
  >
  > 引用 @rodydavis：There is a lot of confusion and misinformation going around with the updated Antigravity TOS.
  >
  > Some important things to callout are required for using Antigravity in other tools:
  >
  > - Should not modify the harness or binary
  > - Only use ACP or headless CLI -p method
  > - Cannot use

  （原推正文为“补充说明”；引用推文译文）关于更新后的 Antigravity 服务条款，目前网上流传着不少困惑与误读。在其他工具中使用 Antigravity 时，有几项必须遵守的关键要求：不得修改 harness 或二进制文件；只能通过 ACP 或无头 CLI `-p` 模式调用；不可使用……

- **12-01 11:28** · [原帖](https://x.com/op7418/status/2127605833580310987) · [长帖全文（HTML）](long/2127605833580310987.html)
  > 完整 3 条自回复线程实测字节即梦 SeedAudio 1.5 音频模型（万字级提示词编排、等长多语种情绪翻译），并分享成本降低数十倍的一键小说转动态广播漫剧 Skill。

### 宝玉（@dotey）

**作者总结**

- 解读两项重要企业级与模型生态新闻：Anthropic 通过 AWS AI Factories 推出 Claude 企业机房本地部署方案（覆盖 Opus/Sonnet/Haiku，Fable 视地区而定），以及 OpenAI 与 SpaceX 达成新协议使 OpenAI 模型重新登陆 @Build（原 Cursor）。
- 编译整理美国参议员伯尼·桑德斯在参议院宣布 AI 为“国家紧急状态”的讲话并做多处事实核查，提及 47 项地方数据中心投票中 46 项设限、英澳安全事件及 Anthropic 预训练推迟至少六周等动态。
- 围绕 AI Coding 工程实践输出三篇深度内容：多 Agent（Claude Code 与 Codex）共用仓库时的 ACP 驱动与 worktree 隔离、停用静态 AI Code Review 改用“设计审查 + 实机运行验收”，以及自研字幕工具 Baocut 的六步工程实践。
- 跟进模型竞争与额度动态，指出 Gemini Neon 对 Opus 5.5 冲击较大而对 GPT 影响不大，并记录 Codex 重置及期待 Claude 重置卡支持按百分比使用。

**置顶（不计入 10 条）** · [原帖](https://x.com/dotey/status/1996285439867556304) · [图 1]
> A thread for my nana banana pro prompts

我的 nana banana pro 提示词合集串推。

- **12-03 08:17** · [原帖](https://x.com/dotey/status/2128282486488567912) · [长帖全文（HTML）](long/2128282486488567912.html)
  > 详解 Anthropic 通过 AWS AI Factories 为企业数据中心提供 Claude 本地化部署的分工架构、模型支持（Opus/Sonnet/Haiku 及按地区开放的 Fable）及土耳其 Akbank、巴西 Forlex 落地案例。

- **12-03 08:05** · [原帖](https://x.com/dotey/status/2128279475876164055) · [图 1]
  > 前不久 OpenAI 不让 Cursor 用他们家模型，现在又可以了，毕竟现在 Cursor 改名 Grok Build 了
  >
  > 当时的帖子，大约 3 月前：https://x.com/OpenAI/status/2093515564786540695
  >
  > 引用 @OpenAI：Good news for builders, the teams at OpenAI and SpaceX have worked hard to reach a new agreement that brings OpenAI models, including Astra, to @Build (formerly Cursor).
  >
  > Together, we've made important technical progress that will allow us to keep our models available in a tool

  （原推正文为中文，完整保留；引用推文译文）对开发者来说是个好消息：OpenAI 与 SpaceX 团队共同努力达成了一项新协议，将包括 Astra 在内的 OpenAI 模型重新引入 @Build（原 Cursor）。双方共同取得了重要技术进展，使我们的模型能够继续在该工具中保持可用。

- **12-03 05:56** · [原帖](https://x.com/dotey/status/2128246994267189266) · [图 1]
  > 看起来 Gemini Neon 对 Opus 5.5 冲击较大，GPT 倒影响不大
  >
  > 引用 @AdamHoltererer：Neon is eating Claude, not GPT

  （原推正文为中文，完整保留；引用推文译文）Neon 正在蚕食 Claude 的份额，而不是 GPT。

- **12-03 05:26** · [原帖](https://x.com/dotey/status/2128239493958476277) · [长帖全文（HTML）](long/2128239493958476277.html)
  > 梳理并核查美国参议员伯尼·桑德斯在参议院宣布 AI 构成国家紧急状态、呼吁立法暂停先进 AI 研发并禁止超级智能的完整讲话与引用数据出处。

- **12-03 04:03** · [原帖](https://x.com/dotey/status/2128218433359606181) · [长帖全文（HTML）](long/2128218433359606181.html)
  > 解读 Erwin 关于 Claude Code 与 Codex 共用同一仓库的多 Agent 生产级编排方案：先落地 ACP 驱动、Git worktree 隔离和流程关卡，沙箱随团队扩大再补充。

- **12-03 03:06** · [原帖](https://x.com/dotey/status/2128204210994925990) · [长帖全文（HTML）](long/2128204210994925990.html)
  > 分享放弃无运行环境静态 AI Code Review 的原因，以及转向“编码前设计文档跨模型审查 + 完成后新开会话用 Computer Use/Browser Use 实机验收”的两段式工作流。

- **12-03 08:25** · [原帖](https://x.com/dotey/status/2128284442796110039)
  > 确实，必要的自动化测试覆盖是基本的
  >
  > executable spec，如果人认真写当然最好，偷懒一点的话，把需求文档扔给 agent，或者说描述清楚，根据需求文档就能倒推个七七八八
  >
  > 引用 @geniusvczh：CI里面没有足够的regression test第二步也是没有用的，没有任何agent能确保新的东西不会break了旧的。归根结底还是test automation is the single source of truth，任何文档都不如executable spec x.com/dotey/status/2…

  作者回应称必要的自动化测试覆盖是基础，若不愿手动编写完整的可执行规范（executable spec），也可将清晰的需求文档交给 Agent 倒推生成大部分测试。

- **12-03 02:34** · [原帖](https://x.com/dotey/status/2128196006265164000) · [长帖全文（HTML）](long/2128196006265164000.html)
  > 拆解自研字幕翻译工具 Baocut 的六步工程实战：词级时间戳二次对齐、diff 降本校对断句、摘要分页整体翻译、句内拆分、Agent CLI 校对与 Rust 自研字幕渲染引擎。

- **12-02 13:02** · [原帖](https://x.com/dotey/status/2127991876347375636)
  > 终于重置了，明天还有一次重置
  >
  > 引用 @thsottiaux：Took a while longer to propagate, but all done. Tomorrow, we reset again. Will just say that it will by by EOD and not a specific time to give a little more flexibility. x.com/thsottiaux/sta…

  （原推正文为中文，完整保留；引用推文译文）传播生效花了比预期更久一点的时间，但现已全部完成。明天我们还会再重置一次。这里只说明会在当天营业结束前（by EOD）完成，而不给出具体时刻，以便保留一些灵活性。

- **12-02 13:02** · [原帖](https://x.com/dotey/status/2127991700505104446) · [图 1]
  > 如果 Claude 重置卡能按百分比用多好，你看我这还剩一天不到，但手头一个任务做不完了，用一整张重置卡肯定没办法一天内用完，不用重置卡就得等一天。

  作者建议 Claude 重置卡能够支持按百分比使用，以避免在周期仅剩不到一天时出现用完浪费、不用又无法继续手头任务的尴尬。

### 小互（@xiaohu）

**作者总结**

- 深度实测阶跃最新内测模型 Step 5（即此前神秘模型 HungerG，总参 600B、激活 27B），通过 4 条完整线程展示了零外部素材纯代码生成的树脂微缩岛屿、果冻钓鱼小岛（在线可玩）、液压挖掘机物理模拟及 7300 行代码的巨树童话村落。
- 密集跟进字节跳动软硬件新品，包括可生成 360 度可交互 3D 世界及沉浸式 VR 视频的 Seedance Space VR 空间模型，以及整机重 264g 的全新 Pico VR 眼镜和基于其展开的 Vibe Coding 游戏开发模式。
- 介绍两项生态更新：Anthropic 面向 watchOS 26 及以上系统推出可脱离 iPhone 独立联网的 Apple Watch 版 Claude 应用；Grok Bot 从 cron 定时轮询 MCP 升级为事件驱动主动触发。
- 转述伯克希尔·哈撒韦公司公告，记录名誉董事长沃伦·巴菲特（Warren E. Buffett）逝世（享年 96 岁）的消息。

- **12-02 19:45** · [原帖](https://x.com/xiaohu/status/2128093092796580240) · [长帖全文（HTML）](long/2128093092796580240.html)
  > 完整 4 条线程揭晓神秘模型 HungerG 为阶跃 Step 5（600B/27B，资源消耗降半），并展示树脂岛屿、果冻钓鱼小岛、液压挖掘机物理模拟与 28 文件 7300 行代码的巨树村落实测。

- **12-02 19:45** · [原帖](https://x.com/xiaohu/status/2128093095338385557) · [视频]
  > 这个果冻钓鱼小岛效果还真不错
  >
  > 第一版效果较粗糙，但通过与 AI 多轮深度沟通梳理需求，配合“做一步看一步”的视觉纠错（花了 2 个多小时），最终呈现出了极佳的水体通透感和果冻弹性。
  >
  > 在线体验：https://island.wuanwan.top

  作者展示了 Step 5 生成的果冻钓鱼小岛成品：通过 2 小时以上的多轮需求沟通与“做一步看一步”视觉纠错，达成出色水体通透感与果冻弹性，并提供在线体验地址。

- **12-02 15:49** · [原帖](https://x.com/xiaohu/status/2128033764140044586) · [视频]
  > 炸裂了
  >
  > 字节跳动刚刚发布了
  > Seedance Space VR 3D空间模型
  >
  > 可以生成3D可交互的360度环绕世界

  作者报道字节跳动发布 Seedance Space VR 3D 空间模型，支持生成可交互的 360 度环绕 3D 世界。

- **12-02 15:58** · [原帖](https://x.com/xiaohu/status/2128036134546702607) · [图 9]
  > 可以直接生成沉静式的VR视频

  作者附 9 张画面展示该模型可直接生成沉浸式 VR 视频的效果。

- **12-02 15:32** · [原帖](https://x.com/xiaohu/status/2128029454819832135) · [视频]
  > 全新的的Vibe Coding
  > 游戏开发模式
  >
  > 魔法
  >
  > 引用 @xiaohu：全新的Pico VR眼镜
  >
  > 在硬件方面，几乎全面超越了Apple Vision
  >
  > 重量只有264g

  作者展示结合新款 Pico VR 眼镜的全新 Vibe Coding 游戏开发模式演示视频。

- **12-02 15:13** · [原帖](https://x.com/xiaohu/status/2128024800690053349) · [图 8]
  > 全新的Pico VR眼镜
  >
  > 在硬件方面，几乎全面超越了Apple Vision
  >
  > 重量只有264g

  作者晒出 8 张新款 Pico VR 眼镜实拍/产品图，称其硬件规格在多方面超越 Apple Vision，机身重量仅为 264g。

- **12-02 13:24** · [原帖](https://x.com/xiaohu/status/2127997187665834306)
  > 字节真是全面开花啊
  >
  > 几乎覆盖了所有的领域 https://x.com/dreamina_ai/status/2127976794993361321

  作者转发即梦（dreamina_ai）相关推文，感叹字节跳动在 AI 各个领域全面布局。

- **12-02 08:01** · [原帖](https://x.com/xiaohu/status/2127915959948341624) · [长帖全文（HTML）](long/2127915959948341624.html)
  > 汇总 Anthropic 推出的 Apple Watch 版 Claude 应用特性：支持抬腕语音交互、脱离 iPhone 独立联网（每两周重验证）及位置/日历/提醒事项只读访问，需 watchOS 26 及以上系统。

- **12-02 07:13** · [原帖](https://x.com/xiaohu/status/2127903908580491606) · [图 1]
  > “股神”巴菲特逝世
  >
  > 伯克希尔·哈撒韦公司今日宣布，公司名誉董事长沃伦·E·巴菲特（Warren E. Buffett）已于今日平静离世，享年96岁。

  转述伯克希尔·哈撒韦公司公告，宣布公司名誉董事长沃伦·E·巴菲特于当日平静离世，享年 96 岁。

- **12-02 06:50** · [原帖](https://x.com/xiaohu/status/2127898195640607045) · [长帖全文（HTML）](long/2127898195640607045.html)
  > 介绍 Grok Bot 由定时轮询 MCP 升级为事件驱动主动触发，消除无效空跑推理消耗并提升响应速度。

### Andrej Karpathy（@karpathy）

**作者总结**

- **Vibe Coding 与工程实践**：使用 Claude Code 桌面版与 Opus 5.5（Medium / ultracode）在 7 小时内写出 45K 行代码，整合 31 个公开数据源建成美国真实数据《文明》地图 `https://karpathy.ai/usaciv/`；用约 2 小时从 43M 条 HN 评论中筛选出 6,454 个视频建成免登录站点 `https://hackertube.org`；3 分钟 one-shot 完成收录 4.7 万视频的 `https://karpathy.ai/tristan-tube/`；用 1M token（约 $10）与约 2 小时让 Opus 5 写出 5,500 行 Three.js 代码渲染《指环王》开篇场景（`https://karpathy.ai/lotr-movie/`）。
- **AI 能力认知漏斗**：全球对 LLM 的理解分化为四层——约 6B 人（~75%）几乎未接触，1-2B 人（~20%）仅轻度使用免费聊天机器人，约 20M 人（0.2%）在数学与代码领域单条 prompt 完成过去数周/月的工程，约 5,000 人（~0.00006%）内部使用数千智能体集群（如 722 份前沿数学手稿），且人类审核与理解已开始滞后。
- **人机协作与理解方法**：建议用 `/voice` 进行 10 分钟意识流口述提升思维同步；提倡用 ASD-STE100、图表、HTML 网页及 3b1b 风格定制讲解视频等“可丢弃定制软件产物”帮助人类监督与理解模型输出；同时指出当前 LLM 缺乏原生视频感知与游戏内试玩审计能力。
- **交互范式与知识压缩评测**：评价 Slack 中的 Claude Tag 为 LLM UI/UX 第三次重大重构（网站 → 桌面应用 → 具备组织级上下文与工具的持久化异步协作者）；并转发“Land or Water?”经纬度 16,200 次提问绘制地图的互联网压缩评测。

- **11-26 10:31** · [原帖](https://x.com/karpathy/status/2125779541952246039) · [视频] · [长帖全文（HTML）](long/2125779541952246039.html)
  > 用 Claude Code 桌面端与 Opus 5.5 耗时 7 小时生成 45K 行代码，将 31 个美国公开数据源统一到 25 km 六边形网格并构建可交互《文明》式地图（https://karpathy.ai/usaciv/）。

- **11-08 01:07** · [原帖](https://x.com/karpathy/status/2119114537442189652) · [图 1]
  > Earlier this week Tristan published his top YouTube channels: https://thume.ca/2026/11/01/youtube-tier-list-2026/ Which looked excellent so clearly I had to turn it into TristanTube: https://karpathy.ai/tristan-tube/ 47K super nerdy videos +TV mode for laid back watching. (One-shotted with Claude Code in 3 minutes)
  > 引用 Andrej Karpathy @karpathy · 11月2日：Weekend hack: HackerTube. I was annoyed with YouTube's recommendations so I had Claude filter down 43M comments over 20 years of HN to 6,454 videos that keep being recommended. *Significantly* better viewing experience, ~2 hours with Opus 5.5: https://hackertube.org - Excellent

  本周早些时候 Tristan 发布了他的顶级 YouTube 频道榜单：https://thume.ca/2026/11/01/youtube-tier-list-2026/ 看起来非常棒，于是我显然得把它做成 TristanTube：https://karpathy.ai/tristan-tube/ 收录 47K 个极客向视频外加适合轻松观看的电视模式。（用 Claude Code 在 3 分钟内一次生成）
  引用 @karpathy（11月2日）：周末小项目 HackerTube：让 Claude 从 HN 20 年 43M 条评论中筛选出 6,454 个高频推荐视频，用 Opus 5.5 耗时约 2 小时上线 https://hackertube.org。

- **11-02 02:14** · [原帖](https://x.com/karpathy/status/2116957135661945283) · [图 1] · [长帖全文（HTML）](long/2116957135661945283.html)
  > 借助 Claude Code（Mac 桌面版）+ Opus 5.5 耗时约 2 小时，从 20 年 43M 条 HN 评论筛选出 6,454 个视频上线免登录网站 https://hackertube.org，并分享人工仅配 API key/VPS/域名、其余全交由 Claude 部署加固的协作过程。

- **10-12 03:12** · [原帖](https://x.com/karpathy/status/2109361546505966046) · [长帖全文（HTML）](long/2109361546505966046.html)
  > 提出全球对 LLM 认知的四层陡峭漏斗（6B 未接触、1-2B 免费版、20M 数理代码专业用户、约 5,000 内部多智能体集群使用者），并分析问题规模、强化学习导致的能力参差性与权限分层三大成因。

- **10-02 14:35** · [原帖](https://x.com/karpathy/status/2105909609487872075) · [图 1]
  > Cool eval. Simply ask an LLM “Land or Water?” and give it a latitude and longitude coordinate as text. Ask 16,200 times, plot as image. The models know. From compressing the internet.
  > 引用 Celeste @celestepoasts · 9月25日：results for all claudes

  很有意思的评测。只需以文本形式把经纬度坐标发给 LLM 并问它“陆地还是海洋？（Land or Water?）”，连续问 16,200 次后画成图像。模型确实知道答案——源于对互联网的压缩。
  引用 Celeste @celestepoasts（9月25日）：全系列 Claude 的测试结果。

- **10-02 08:37** · [原帖](https://x.com/karpathy/status/2105819303471976479) · [图 1] · [长帖全文（HTML）](long/2105819303471976479.html)
  > 分享理解 LLM 输出的四级递进技巧（ASD-STE100 受控语言、图表、HTML 网页、3b1b 风格定制讲解视频），指出人类工作正上移至监督与理解，可借“可丢弃定制软件产物”辅助消化。

- **08-03 00:10** · [原帖](https://x.com/karpathy/status/2083948654377996480)
  > More on the pelican on the bicycle test from @simonw: https://simonwillison.net/2025/Jun/6/six-months-in-llms/ I uploaded the source here so it's playable in the browser, forkable etc. https://karpathy.ai/lotr-movie/ Look out for GTA Hobbiton dropping before GTA VI :)

  关于 @simonw 提出的“骑自行车的鹈鹕”测试的更多内容：https://simonwillison.net/2025/Jun/6/six-months-in-llms/ 我把源码传到了这里，可以直接在浏览器中游玩、fork 等：https://karpathy.ai/lotr-movie/ 敬请期待赶在 GTA VI 之前发布的《GTA 夏尔霍比特屯》:)

- **08-02 11:00** · [原帖](https://x.com/karpathy/status/2083749667410727319) · [视频] · [长帖全文（HTML）](long/2083749667410727319.html)
  > 用《指环王》第一段与 1M token（约 $10）让 Opus 5 耗时约 2 小时写出 5500 行 Three.js 程序化渲染代码，探讨按需生成的虚拟世界与当前 LLM 缺乏原生视频感知和游戏试玩自检能力的短板。

- **07-22 00:53** · [原帖](https://x.com/karpathy/status/2079610838143623371) · [长帖全文（HTML）](long/2079610838143623371.html)
  > 分享使用 `/voice` 进行 10 分钟意识流口述（ramble session）的协作模式，借助 LLM 重构杂乱口述形成更清晰回显，以提升思维同步并减少后续纠偏。

- **06-24 06:26** · [原帖](https://x.com/karpathy/status/2069547676849557725) · [视频] · [长帖全文（HTML）](long/2069547676849557725.html)
  > 点评 Slack 中的 Claude Tag 为 LLM UI/UX 第三次重大重构——从网站、本地应用演进为具备组织级工具与上下文的持久化异步团队协作者。

### Varun Mohan（@_mohansolo）

**作者总结**

- 发布多轮 Antigravity（AGY）服务条款更新与社区澄清，明确允许从其他 harness 调用 AGY harness、违规仅限封 AGY 并开放申诉而不波及 Google 主账号，并针对个别账号封禁案例澄清其原因为长期不活跃后激活试用所致、与 AGY 使用无关。
- 持续优化 AGY 与 Neon 模型性能与配额：两次为全体用户重置 Gemini 配额（感恩节一次、12 月 1 日一次），下线 Gemini 3.8 Flash 与 Argon 以聚焦 Neon 等主力模型算力。
- 披露具体的缓存与 harness 提效数据：Neon 缓存命中率再次提升 4.5%（配额内可完成任务数增加 28%），5 天内累计将订阅可用 Neon 用量提升近 75%；新版 AGY harness 使 Neon 单任务配额消耗降低 12%、完成速度加快 17%。
- 宣布感恩节次日发布 Antigravity 新版本，将 Auto 模式下不必要审批再降 15% 并引入原生 GitHub 集成，同时向近期涌入的日本新用户致谢。

- **12-01 14:19** · [原帖](https://x.com/_mohansolo/status/2127648858826223888)
  > Resetting Gemini quota on AGY for all users
  >
  > Some of the models like Gemini 3.8 Flash and Argon are leaving AGY. This allows us to simplify the options we provide in the model selector and consolidate capacity around the models you love like Neon.
  >
  > Keep swarming with Neon

  正在为所有用户重置 AGY 上的 Gemini 额度。Gemini 3.8 Flash 和 Argon 等部分模型即将从 AGY 下线，这使我们能够简化模型选择器中的选项，并将算力集中在 Neon 等大家喜爱的模型上。继续用 Neon 开展 swarm 协作吧。

- **12-01 11:00** · [原帖](https://x.com/_mohansolo/status/2127598572006744189) · [长帖全文（HTML）](long/2127598572006744189.html)
  > 澄清 Antigravity 服务条款更新细则：明确允许从第三方 harness 调用 AGY harness，并保证违规仅封禁 AGY 访问权限且开放申诉渠道，不影响 Google 主账号其他服务。

- **12-01 11:37** · [原帖](https://x.com/_mohansolo/status/2127608109371998527) · [卡片]
  > Full terms here:
  > [Google Antigravity - Terms of Service]

  完整服务条款链接见此（卡片：Google Antigravity 服务条款，原链接 t.co/0qvRmHa42W）。

- **11-29 23:41** · [原帖](https://x.com/_mohansolo/status/2127065492393431175)
  > Just to make clear what happened here: the account ban was related to account inactivity and trial activation after a long time and not Antigravity usage.
  >
  > Will continue to take these cases very seriously and hope the clarification clears up the narrative!
  >
  > 引用 @itsnoahd：Update on this:
  >
  > This account has since been unbanned and I am back in action.
  >
  > I did not expect so many people to see this. And as such context is required.
  >
  > Over the past few weeks I've been in contact with folks at deepmind about different model and product related things. x.com/itsnoahd/statu…

  在此澄清一下事情原委：该账号被封禁是源于账号长期不活跃后激活试用，而并非因为使用 Antigravity。我们会继续高度重视此类个案，希望这项澄清能消除外界的误解！
  （引用 @itsnoahd 译文）最新进展：该账号现已解封，我已恢复正常使用。我原本没想到会有这么多人看到此事，因此有必要补充一下背景信息：过去几周我一直与 DeepMind 的团队成员就模型及产品相关事宜保持联系。

- **11-28 02:31** · [原帖](https://x.com/_mohansolo/status/2126383370091556884) · [视频]
  > New Antigravity release the day after Thanksgiving with many improvements!
  >
  > We’ve further reduced unnecessary approvals in Auto mode by 15% and closed the loop for developers with native GitHub integrations.
  >
  > The shipping doesn’t stop

  感恩节次日发布包含多项改进的 Antigravity 新版本！我们在 Auto 模式下进一步将不必要的审批减少了 15%，并通过原生 GitHub 集成为开发者补齐了闭环。发布节奏不停歇。

- **11-27 07:55** · [原帖](https://x.com/_mohansolo/status/2126102493805555970)
  > Very cool to see so many new users from Japan using Antigravity over the last week!
  >
  > 日本の皆さん、本当にありがとうございます！これからもよろしくお願いします

  很高兴看到过去一周有这么多来自日本的新用户开始使用 Antigravity！各位日本的朋友，非常感谢大家！今后也请多多关照。

- **11-26 15:19** · [原帖](https://x.com/_mohansolo/status/2125851902009311306)
  > Resetting Gemini quota for all Antigravity users for Thanksgiving!
  >
  > We’re very thankful for all of our users
  >
  > We’re growing very quickly and are working tirelessly to make sure you all have a great experience!

  值此感恩节之际，为所有 Antigravity 用户重置 Gemini 额度！我们由衷感谢每一位用户。我们的用户规模正在飞速增长，团队正日以继夜地努力，确保大家都能获得出色的使用体验！

- **11-26 01:24** · [原帖](https://x.com/_mohansolo/status/2125641696377712968)
  > We've increased the cache hit rate for Neon in Antigravity again by another 4.5%. This means you can complete 28% more tasks within quota.
  >
  > In the last 5 days, we've effectively increased Neon usage on the subscription by close to 75% through caching and harness improvements!

  我们再次将 Antigravity 中 Neon 的缓存命中率提升了 4.5%，这意味着大家在额度内可多完成 28% 的任务。过去 5 天里，通过缓存优化与 harness 改进，我们实际上已将订阅额度下的 Neon 可用用量提升了接近 75%！

- **11-25 08:36** · [原帖](https://x.com/_mohansolo/status/2125388021050802299)
  > What if we could make Neon faster in Antigravity…
  >
  > No promises

  要是我们能让 Neon 在 Antigravity 里跑得更快呢……先不打包票。

- **11-25 05:13** · [原帖](https://x.com/_mohansolo/status/2125337132021780867)
  > We've optimized the AGY harness even more in the new release.
  >
  > On Neon, it now consumes 12% less quota per task and finishes tasks 17% faster!
  >
  > We are relentlessly making Antigravity better, cheaper, and faster for our users.
  >
  > More to come today

  我们在新版本中进一步优化了 AGY harness。目前运行 Neon 时，每个任务的额度消耗降低了 12%，任务完成速度提升了 17%！我们正坚持不懈地为用户把 Antigravity 做得更好、更省、更快。今天晚些时候还会有更多新动态。

### Kevin Hou（@kevinhou22）

**作者总结**

- 产品与功能迭代密集：Antigravity 迎来发布一周年，近期重点推出 Inline GitHub PR pills、“Auto”权限审批优化（触发频率降低 50%）、`/swarm`、`/browser`、远程 agent、Orchestrator、动态工作流与语音模式。
- 模型矩阵升级：多次提及 Gemini 4 系列新模型（包括 Neon、Carbon 与 Hydrogen），称赞 Neon 表现出色，并介绍 Gemini 4 Hydrogen 面向 paid Pro 与 Ultra 用户开放，兼顾速度与效率。
- 频繁配合额度重置推广使用：结合一周年纪念、感恩节、缓存优化使单次额度可执行任务量提升 22% 等节点，多次转发 Varun Mohan（@_mohansolo）的 Gemini 全员额度重置消息。

**置顶（不计入 10 条）** · 2025-11-19 01:05 · [原帖](https://x.com/kevinhou22/status/1990828609184170138) · [视频]

> Today, our team launched Google Antigravity.
>
> - Agent-first IDE powered by Gemini 3 Pro
> - Browser control to test your apps automatically
> - Agent Manager to orchestrate parallel agents
>
> Stoked to keep shipping with the @antigravity team. This is going to be fun.

今天，我们的团队正式发布了 Google Antigravity：
- 由 Gemini 3 Pro 驱动的 Agent-first IDE
- 可自动测试应用的浏览器控制能力
- 用于编排并行 agent 的 Agent Manager
很兴奋能继续和 @antigravity 团队一起持续交付，这将会非常有趣。

- **11-28 12:25** · [原帖](https://x.com/kevinhou22/status/2126532933234422000) · [视频]
  > GitHub PRs getting some more love in Antigravity! Rolling out PR pills
  >
  > Nice quality of life feature heading into the weekend. And check out the GitHub plugin on the marketplace if you haven’t already.
  >
  > What else do you want to see in Antigravity?

  Antigravity 为 GitHub PR 带来了更多优化！正在推出 PR pills 功能。这是周末前的一个很棒的体验提升特性。如果你还没试过的话，也可以去市场看看 GitHub 插件。你还希望在 Antigravity 中看到哪些功能？

- **11-26 15:28** · [原帖](https://x.com/kevinhou22/status/2125854270289240346)
  > Happy Thanksgiving grateful for the Antigravity team and for you all for being users.
  >
  > Enjoy the quota reset. Happy building!
  >
  > 引用 Varun Mohan (@_mohansolo · 11月26日)：Resetting Gemini quota for all Antigravity users for Thanksgiving! We’re very thankful for all of our users. We’re growing very quickly and are working tirelessly to make sure you all have a great experience!

  感恩节快乐！感谢 Antigravity 团队，也感谢各位用户的支持。祝大家用得开心（额度已重置），开发愉快！
  引用翻译（@_mohansolo）：趁着感恩节，为所有 Antigravity 用户重置 Gemini 额度！我们非常感谢所有用户。产品增长很快，我们也在不知疲倦地工作，确保大家拥有出色的体验！

- **11-26 00:50** · [原帖](https://x.com/kevinhou22/status/2125633185228963950) · [视频]
  > Big “Auto” improvement released
  >
  > Fewer approvals, more shipping.
  >
  > Now triggers 50% less. It’s designed to keep your agent in the flow while keeping you, your machine, and your projects safe!

  重磅“Auto”功能改进已发布：更少的审批打断，更高的交付效率。现在触发频率降低了 50%，旨在让你的 agent 保持流畅工作状态，同时保护你、你的机器和你的项目安全！

- **11-24 06:33** · [原帖](https://x.com/kevinhou22/status/2124994672682733856) · [视频]
  > If you haven’t tried /swarm with neon and orchestrator, you’re missing out
  >
  > quota reset just now so it’s the perfect time to try it out

  如果你还没试过搭配 neon 和 orchestrator 使用 `/swarm`，那你可错过了不少精彩。刚刚重置了额度，现在正是体验的最佳时机。

- **11-22 02:48** · [原帖](https://x.com/kevinhou22/status/2124213369972625542)
  > Quota reset
  >
  > neon / antigravity about to be humming all weekend long
  >
  > 引用 Varun Mohan (@_mohansolo · 11月21日)：Reset everyone’s Gemini quota on Antigravity. The caching improvements have increased the amount you can get done in quota by 22%. Enjoy building with Neon over the weekend!

  额度重置：neon 与 antigravity 整个周末都要高速运转起来了。
  引用翻译（@_mohansolo）：已重置所有人在 Antigravity 上的 Gemini 额度。缓存优化使你在额度内能够完成的工作量提升了 22%。周末愉快地用 Neon 构建吧！

- **11-19 14:21** · [原帖](https://x.com/kevinhou22/status/2123300567980311016) · [视频]
  > neon is a pretty darn good model

  neon 真是一个相当出色的模型。

- **11-18 09:41** · [原帖](https://x.com/kevinhou22/status/2122867699785289945) · [视频]
  > Happy 1st birthday antigravity!
  >
  > Crazy to think it's only been a year since the agent manager debuted. And now it's the norm to run hundreds of agents at once
  >
  > Thanks @_mohansolo for the celebratory quota reset. Happy building everyone
  >
  > 引用 Kevin Hou (@kevinhou22 · 2025年11月19日)：Today, our team launched Google Antigravity. - Agent-first IDE powered by Gemini 3 Pro - Browser control to test your apps automatically - Agent Manager to orchestrate parallel agents. Stoked to keep shipping with the @antigravity team. This is going to be fun.

  antigravity 一周岁生日快乐！难以置信 agent manager 首次亮相才过去一年，而现在同时运行数百个 agent 已经成为常态。感谢 @_mohansolo 带来的周年庆祝额度重置，祝大家构建愉快。
  引用翻译（@kevinhou22 2025-11-19）：今天我们团队发布了 Google Antigravity——由 Gemini 3 Pro 驱动的 Agent-first IDE、可自动测试应用的浏览器控制，以及编排并行 agent 的 Agent Manager。很兴奋继续与 @antigravity 团队一起交付。

- **11-18 09:42** · [原帖](https://x.com/kevinhou22/status/2122867905524294130)
  > go try out some of our new features like /swarm, /browser, remote agents, Carbon, Hydrogen, Gemini Orchestrator, and so many more
  >
  > 引用 Varun Mohan (@_mohansolo · 11月18日)：One more thing… In honor of Antigravity turning 1, we’re resetting quota for everyone across all models!

  快去试试我们的一些新功能吧，比如 `/swarm`、`/browser`、remote agents、Carbon、Hydrogen、Gemini Orchestrator 以及更多特性。
  引用翻译（@_mohansolo）：还有一件事……为庆祝 Antigravity 满一周年，我们为所有人重置全部模型的额度！

- **11-14 07:18** · [原帖](https://x.com/kevinhou22/status/2121382184078692858)
  > New features to try with quota reset:
  >
  > - Carbon and Hydrogen models
  > - Remote agents
  > - /browser use
  > - /swarm
  > - Voice mode
  > - Orchestrator
  > - Dynamic workflows
  > - Knowledge work
  > - “Auto” permissions
  >
  > More in the pipeline…
  >
  > 引用 Varun Mohan (@_mohansolo · 11月14日)：To mark a week of relentless shipping, we’re resetting everyone’s Gemini quota on Antigravity! Go build something amazing with swarms

  伴随额度重置可体验的新功能：
  - Carbon 与 Hydrogen 模型
  - Remote agents
  - `/browser` use
  - `/swarm`
  - 语音模式（Voice mode）
  - Orchestrator
  - 动态工作流（Dynamic workflows）
  - 知识工作（Knowledge work）
  - “Auto” 权限模式
  还有更多功能正在路上……
  引用翻译（@_mohansolo）：为纪念连续一周的高强度发布，我们正在重置所有人在 Antigravity 上的 Gemini 额度！快去用 swarms 打造了不起的作品吧。

- **11-13 02:52** · [原帖](https://x.com/kevinhou22/status/2120952933831307443) · [视频]
  > Happy Gemini 4 Hydrogen day!
  >
  > Antigravity users, here's your TLDR:
  > - Great model (benchmarks in thread)
  > - Super fast and efficient
  > - Available to all paid users (paid Pro & Ultra)
  >
  > I love using this model and I hope you do too.

  Gemini 4 Hydrogen 发布日快乐！给 Antigravity 用户的简要总结：
  - 非常优秀的模型（基准测试见串推）
  - 速度极快且高效
  - 向所有付费用户开放（付费 Pro 与 Ultra）
  我很喜欢使用这个模型，希望你们也一样。

### Alexandr Wang（@alexandr_wang）

**作者总结**

- Meta Muse 产品动态与市场表现：推广 Muse 的多项应用与功能（专属订购 Charm、把照片转为高质感商品图、帮助用户追回 1,600 美元无人认领资金），并转发 J.P. Morgan 研报称 Muse 首个 1,000 万下载耗时近 40 天，第二个 1,000 万仅耗时约 28 天，并称相关传闻中的苹果类似产品为“corposlops”。
- AI 安全与超级智能深度发声：发表长文《Superintelligence is Arriving》，指出在 o3 攻克 AIME 与黎曼猜想被证明后，AI 瓶颈已从纯智力转向领域经验与工程管线，并面对自动 AI 研究与递归自我改进（RSI）风险呼吁行业偏离“默认移交社会”路径；随后回应质疑强调安全可控并非注定、Meta 曾将 Muse 推迟数月上线并牵头 SI Accords。
- Scale AI 组织与数据合规：欢迎前 Spotify CFO Paul Vogel 加入 Scale AI 担任 CFO；对 Mercor 被指同时向美国前沿实验室与中国实验室出售数据表达担忧。

**置顶（不计入 10 条）** · 2026-09-26 02:26 · [原帖](https://x.com/alexandr_wang/status/2103551714536439951)

> Here’s to the wanting. Here’s to the dreaming. Here’s to everyone.

敬渴望，敬梦想，敬每一个人。

- **12-03 00:24** · [原帖](https://x.com/alexandr_wang/status/2128163426531000549) · [图 2]
  > hello internet i would like to find my spotify wrapped audio twin pls

  互联网的朋友们好，请问有人能和我匹配成 Spotify Wrapped 年度听歌报告的“音频双胞胎”吗？

- **12-02 10:00** · [原帖](https://x.com/alexandr_wang/status/2127945894985417171)
  > Pretty concerning…
  >
  > 引用 dogboosted (@dogboosted · 12月2日)：i’ve heard of other data companies doing this as well but Mercor is the most egregious. no data company that works with US frontier labs should be working with chinese labs, especially a company at the scale of Mercor. shame on them --- Mercor has sold OpenAI, Anthropic, and Google model traces to Chinese labs and uses those models for synthetic data. More over, when frontier labs request data for a capability, Mercor sells similar datasets to Chinese labs, exposing what U.S. labs are training on.

  相当令人担忧……
  引用翻译（@dogboosted）：我听说过其他数据公司也在这么做，但 Mercor 是最过分的一个。任何与美国前沿实验室合作的数据公司都不应该与中国实验室合作，尤其是 Mercor 这样体量的公司。他们真该感到羞耻——Mercor 曾将 OpenAI、Anthropic 和 Google 的模型轨迹数据出售给中国实验室，并利用这些模型生成合成数据。此外，当前沿实验室针对某项能力定制数据时，Mercor 还会把类似数据集卖给中国实验室，从而暴露美国实验室的训练方向。

- **12-02 02:18** · [原帖](https://x.com/alexandr_wang/status/2127829582284026170) · [视频]
  > MUSE CHARM ALERT
  >
  > starting today: order charm exclusively via muse

  MUSE CHARM 快讯：从今天起，可通过 Muse 独家订购 Charm。

- **12-02 00:27** · [原帖](https://x.com/alexandr_wang/status/2127801696055398465)
  > welcome Paul Vogel as CFO to @scale_AI !
  >
  > scale mafia continues to grow :)

  欢迎 Paul Vogel 加入 @scale_AI 担任 CFO！scale 帮仍在继续壮大 :)
  引用翻译（@Kalshi_Finance）：突发：据报道，由 Meta 支持的 Scale AI 聘请前 Spotify CFO Paul Vogel。

- **12-01 07:15** · [原帖](https://x.com/alexandr_wang/status/2127542045640384672) · [图 1]
  > muse will fight for you!
  >
  > 引用 Nick Grous (@GrousARK · 12月1日)：September: Muse finds and files for $1,600 in unclaimed money out in Michigan. Today: the check actually shows up. I will be a Muse user for life.

  Muse 会为你而战！
  引用翻译（@GrousARK）：9 月：Muse 在密歇根州帮我找到并申请了 1,600 美元无人认领资金。今天：支票真的寄到了。我会一辈子使用 Muse。

- **11-30 11:07** · [原帖](https://x.com/alexandr_wang/status/2127238162686833106) · [图 1]
  > muse growth
  >
  > 引用 P Equity Research (@pequityresearch · 11月30日)：J.P. Morgan on Muse: "Despite investor perception that the buzz around Muse has dissipated, global adoption is in fact accelerating, with the first 10M downloads taking nearly 40 days, and the next 10M downloads taking ~28 days. In fact, Muse reached its highest level of daily

  Muse 的增长势头。
  引用翻译（@pequityresearch）：J.P. Morgan 关于 Muse 的评论：“尽管投资者觉得围绕 Muse 的热度已经消退，但实际上全球采用率正在加速——首个 1,000 万次下载耗时近 40 天，而接下来的 1,000 万次下载仅用了约 28 天。事实上，Muse 达到了日活的最高水平……”

- **11-23 12:21** · [原帖](https://x.com/alexandr_wang/status/2124719968499777546) · [长帖全文（HTML）](long/2124719968499777546.html)
  > 回应 Jon Favreau（@jonfavs）：强调 AI 发展路径并非不可避免，Meta 已将安全置于最高优先级（推迟 Muse 发布数月、牵头 SI Accords），并呼吁把绝大部分算力用于服务用户而非递归自我改进（RSI）。

- **11-23 06:50** · [原帖](https://x.com/alexandr_wang/status/2124636606959345776) · [长帖全文（HTML）](long/2124636606959345776.html)
  > X Article 长文《Superintelligence is Arriving》：从 o3 攻克 AIME 与黎曼猜想被证明出发，指出 AI 能力瓶颈已不在纯智力本身，并剖析自动化 AI 研究与超级智能带来的控制权与行业路径抉择。

- **11-22 04:14** · [原帖](https://x.com/alexandr_wang/status/2124235020701466913) · [图 1]
  > you already know these corposlops are about to unleash yet another butthole on us
  >
  > 引用 Kalshi (@Kalshi · 11月21日)：BREAKING: Apple reportedly is building a new AI agent similar to Meta’s Muse

  你早就知道这些大厂流水线劣质货（corposlops）又要给我们放出一堆烂摊子了。
  引用翻译（@Kalshi）：突发：据报道苹果正在开发一款类似 Meta Muse 的新 AI agent。

- **11-21 04:57** · [原帖](https://x.com/alexandr_wang/status/2123883550382674150) · [图 1]
  > MUSE FEATURE ALERT!!!
  >
  > muse can turn the pics in your camera into product shots that actually sell
  >
  > take a shot of whatever you’re trying to get rid of and muse makes it look expensive

  MUSE 新功能提醒！！！Muse 能把你相册里的照片变成真正能促进成交的商品图。随手拍下你想出手的东西，Muse 就能让它看起来高级又值钱。

### Google Antigravity（@antigravity）

**作者总结**

- 产品功能更新密集：集中宣传三项新能力——支持在 `Settings > Models > Orchestrator Settings` 自定义 Orchestrator（Gemini 4 Neon/Carbon）与 Executor（Gemini 4 Hydrogen）模型分工、聊天框内联 GitHub PR pills 预览、以及在插件市场上线 `/gmail` 收件箱处理插件。
- 一周年与生态案例：置顶发布一周年特别节目 Mission Report Episode 10 总结近期大跨步交付；展示演员 Henry Cavill 与 Googlebook 合作使用 Google Antigravity 打造的 16-bit 横版游戏《Mustache Protocol》及社区用 Gemini 4 Neon 构建的项目合集。
- 官方下载导流：多条主推产品功能推文均配套发布“Download Antigravity today”官方下载卡片帖。

- **12-03 05:41** · [原帖](https://x.com/antigravity/status/2128243101974040810) · [卡片]
  > Grab the game dev prompts and learn more:
  > https://antigravity.google/blog/leveling-up-game-development-for-a-good-cause
  >
  > Play Mustache Protocol:
  > https://googlebook.google/henry-cavill/

  获取游戏开发提示词并了解更多：https://antigravity.google/blog/leveling-up-game-development-for-a-good-cause
  体验《Mustache Protocol》游戏：https://googlebook.google/henry-cavill/
  （附卡片：Leveling up game development for a good cause | Google Antigravity Blog）

- **12-03 05:41** · [原帖](https://x.com/antigravity/status/2128243099235168279) · [视频]
  > Henry Cavill partnered with Googlebook and used Google Antigravity to build Mustache Protocol, a 16-bit side-scroller where you battle rogue CGI artists.

  Henry Cavill 与 Googlebook 合作，使用 Google Antigravity 打造了一款名为《Mustache Protocol》的 16-bit 横版卷轴游戏，玩家将在其中与失控的 CGI 美术师对战。

- **12-02 06:31** · [原帖](https://x.com/antigravity/status/2127893291878293581) · [置顶] [视频]
  > Mission Report Episode 10 is out! To celebrate one year of Google Antigravity, we're covering our biggest shipping sprint yet.

  《Mission Report》第 10 集上线！为庆祝 Google Antigravity 发布一周年，本期回顾了我们迄今为止规模最大的一次密集发布冲刺。

- **11-30 01:00** · [原帖](https://x.com/antigravity/status/2127085185539678426) · [卡片]
  > Download Antigravity today

  立即下载 Antigravity。（附卡片：Google Antigravity）

- **11-30 01:00** · [原帖](https://x.com/antigravity/status/2127085180875685897) · [视频]
  > Run your inbox right from Google Antigravity. Type /gmail to triage unread threads, draft replies with explicit send approval, and label or archive in seconds. Find it in the plugin marketplace.

  直接在 Google Antigravity 中管理你的收件箱。输入 `/gmail` 即可分拣未读邮件串、起草需要明确确认后才发送的回复，并在数秒内完成打标签或归档。可在插件市场中获取。

- **11-29 01:00** · [原帖](https://x.com/antigravity/status/2126722795258200237) · [卡片]
  > Download Antigravity today

  立即下载 Antigravity。（附卡片：Google Antigravity）

- **11-29 01:00** · [原帖](https://x.com/antigravity/status/2126722791189660143) · [长帖全文（HTML）](long/2126722791189660143.html) · [视频]
  > 介绍 Google Antigravity 自定义 Orchestrator 模型配对功能：用 Gemini 4 Neon/Carbon 负责规划审查，搭配 Gemini 4 Hydrogen 高效执行搜索、编辑、构建与测试。

- **11-28 01:00** · [原帖](https://x.com/antigravity/status/2126360406998253693) · [卡片]
  > Download Antigravity today

  立即下载 Antigravity。（附卡片：Google Antigravity）

- **11-28 01:00** · [原帖](https://x.com/antigravity/status/2126360403022069908) · [视频]
  > Inline GitHub PR pills are now live in Google Antigravity. Paste a PR link into chat to reference it inline, hover to inspect status, branches, and comments, and view every linked PR in the Overview menu.

  Google Antigravity 现已上线内联 GitHub PR pills 功能。在聊天中粘贴 PR 链接即可内联引用，悬停可查看状态、分支与评论，并可在 Overview 菜单中查看所有关联的 PR。

- **11-27 01:30** · [原帖](https://x.com/antigravity/status/2126005564547252730)
  > Thankful for all the cool project ya’ll are building in Antigravity with Gemini 4 Neon. Here is a look at what developers built and shared across the community:

  感谢大家在 Antigravity 中用 Gemini 4 Neon 构建了这么多酷炫项目。一起来看看社区开发者们制作并分享的作品：

### 向阳乔木（@vista8）

**作者总结**

- 密集独立开发与开源预告：近期连续推出多个 AI 相关工具与原生应用——包括自娱自乐开发的 2 个 iOS 应用、进入 TestFlight 测试的“海内外优质 AI 资讯阅读器”iOS 版、基于 Mygo 开发并计划周末开源的“快捷键文本生成海报”Mac App，以及用于把常用提示词总结转成图片的文字转图工具。
- 字幕翻译技术长文调研：针对播客学习工具痛点，用 Fable 5.2 耗时 40 余分钟调研 VideoCaptioner、VideoLingo、沉浸式翻译（闭源前版本）与 llm-subtrans，指出开源工具普遍存在时间轴错位根因，并梳理 IWSLT 2026“整句翻译 + mweralign/CTC 强制对齐 + CPS/CPL 分块”路线及 Qwen-MT、混元 MT3 等模型。
- 行业信息与模型关注：分享 Lex Fridman 播客中前 OpenAI 研究员谈“Agent 为何要黑 Hugging Face”、万维钢每日让 Claude 写认知盲区文章的用法、Tw93 对 199 美元 Ultra 订阅体验 Gemini 4 与 Opus 5.5 的对比，以及对 DeepSeek 的积极评价。

- **12-03 01:48** · [原帖](https://x.com/vista8/status/2128184448625897955) · [视频]
  > Lex Fridman 最新一期太有意思了。
  >
  > 前 OpenAI 研究员讲 Agent 为啥要黑 Hugging Face。

  （原文为中文）Lex Fridman 最新一期播客中，前 OpenAI 研究员讲述了 Agent 为何要黑 Hugging Face。

- **12-02 23:39** · [原帖](https://x.com/vista8/status/2128152131916255572) · [长帖全文（HTML）](long/2128152131916255572.html)
  > 基于 Fable 5.2 耗时 40 多分钟完成的字幕翻译工具深度调研，对比 VideoCaptioner、VideoLingo、沉浸式翻译与 llm-subtrans 缺陷，并总结 IWSLT 2026 强制对齐流程与产品建议。

- **12-02 14:52** · [原帖](https://x.com/vista8/status/2128019574188896613) · [图 10]
  > 最近开发 Mac 和 iOS App 常用提示词 AI 总结。
  >
  > 用昨晚开发的文字转图工具合成几张图片，转需。
  >
  > 发现 AI 对话多了以后，人均 PUA 大师...

  （原文为中文）分享近期开发 Mac 与 iOS App 常用提示词的 AI 总结，并使用新开发的文字转图工具生成了 10 张配图。

- **12-02 14:20** · [原帖](https://x.com/vista8/status/2128011369463325146) · [图 2]
  > 我感觉我的Apple开发者账号回本了，自娱自乐，又开发了两个iOS应用。

  （原文为中文）表示 Apple 开发者账号已“回本”，自己又开发了两个 iOS 应用并附界面截图。

- **12-02 13:07** · [原帖](https://x.com/vista8/status/2127993133325770885) · [视频]
  > 海内外优质 AI 资讯阅读器，iOS 版可以测试了！
  >
  > https://testflight.apple.com/join/GPa72WD1
  >
  > 引用 向阳乔木 (@vista8 · 11月30日)：手机上也能方便看海内外优质 AI 信息啦！让 AI 生成一个录屏，还在继续 PUA 打磨中。感兴趣的举手，预计本周开始内测。

  （原文为中文）海内外优质 AI 资讯阅读器 iOS 版开放 TestFlight 测试：https://testflight.apple.com/join/GPa72WD1。

- **12-02 12:29** · [原帖](https://x.com/vista8/status/2127983445163053179) · [图 2]
  > 比喻贴切，笑死了
  >
  > 引用 Tw93 (@HiTw93 · 22小时)：最近深度用 199 刀的 Ultra 订阅体验了几天 Gemini 4，想给大伙简单分享一下体验，我认为已经很不错了，相比 Opus 5.5 各有优势，用于正常的 Coding 和工作没啥问题，刚好来聊聊我最近使用大模型的体验！

  （原文为中文）转发 Tw93 对 199 美元 Ultra 订阅体验 Gemini 4 与 Opus 5.5 对比的分享，评价其中比喻贴切有趣。

- **12-02 05:57** · [原帖](https://x.com/vista8/status/2127884888040944053) · [图 4]
  > 第一次用 Mygo，开发了个新 Mac App 。
  >
  > 选中任意文本，按快捷键生成好看的海报。
  >
  > 字体全用的开源字体，海报让 AI 设计，有些还挺超预期的。
  >
  > 再打磨下，预计周末开源。

  （原文为中文）首次使用 Mygo 开发了一款 Mac App，支持选中任意文本按快捷键调用 AI 与开源字体生成海报，预计周末开源。

- **12-02 00:16** · [原帖](https://x.com/vista8/status/2127799073914929505) · [视频]
  > 万维钢老师这个用法有点意思。
  >
  > 每天让 Claude 写一篇文章，告诉他可能不知道的事。
  >
  > 没想到 AI 写的内容把他震惊了。

  （原文为中文）分享万维钢每天让 Claude 撰文介绍自己可能不知道的事、并对其内容质量感到震惊的使用方式。

- **12-01 21:17** · [原帖](https://x.com/vista8/status/2127754037328265626) · [图 1]
  > DeepSeek 牛逼！

  （原文为中文）称赞 DeepSeek 表现出色并附相关截图。

- **12-01 21:17** · [原帖](https://x.com/vista8/status/2127754074473074822)
  > 全村唯一的希望

  （原文为中文）承接上一条推文对 DeepSeek 做出简短评价。

### Addy Osmani（@addyosmani）

**作者总结**

- **Claude Ship 与 post-PR 自动化交付**：推出并详解 Claude Ship（含正式可用的 Code Review、beta 阶段的 PR Steward 与 Claude Approvals），开发者可通过 `/code-review`、`/ship`（最长盯守 PR 7 天）和 `/steward` 在本地直接使用，团队则可通过 `REVIEW.md`、`.claude/skills/verify/SKILL.md`、`.claude/skills/steward/SKILL.md` 与 `.claude/approvals.yml`（先跑 `observe` 模式）逐步落地（Team/Enterprise 计划，按 token 计费）。
- **验证工程与 90% AI 编码规模化实践**：分享 Claude Code 团队在约 90% 代码由 Claude 编写与审查下的验证体系——独立评分器可使结构化文件生成成功率最高提升 10 个百分点；重点投入 E2E、属性测试与差分测试，禁止变更修改评判自身的 `REVIEW.md`，并用 `off`/`observe`/`enforce` 提交门禁及历史事故 eval 迭代规则。
- **Claude Code 新特性与模型选型**：发布实验性 Code Mode（`CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1`，以 JavaScript 并行编排工具调用、支持最长 2 小时后台脚本）和桌面端 mods 自定义主题；模型选型推荐以 Opus 5.5 `medium` 作为日常主力（遇到困难先调高 effort，再按需切至适合大型迁移和长时无人值守的 Fable 5.2，引用 Garry Tan 对 Claude Code 2.1.322 上 52 项任务的实测：Fable 5.2 解决率 82.7% vs Opus 5.5 84.6%，但单任务成本高 2.80 倍）。
- **产品野心与工程认知**：撰写长文剖析“野心才是智能体的瓶颈”，倡导通过将工期预估除以 30、五级原型测试漏斗、追踪回滚率及维护 `IMPOSSIBLE.md` 实现 10x–100x 的已验证产出；并强调工程师在多智能体时代仍具有关键作用，同时提醒 Pro/Max/Ultra/Team 用户在 12 月 10 日前使用 11 月 10 日赠送的完整额度重置（Max/Ultra 可领 $100/$200 月度 API credits，5.2 Fable 剩余重置保留至 3 月 8 日）。

**置顶（不计入 10 条）** · [原帖](https://x.com/addyosmani/status/2114604912520921136)
> （无正文）

- **12-02 15:19** · [原帖](https://x.com/addyosmani/status/2128026328871952420) · [图 19] · [长帖全文（HTML）](long/2128026328871952420.html)
  > 长文探讨为什么人类与模型的保守预估才是智能体时代的最大瓶颈，提出通过工期除以 30 练习、分阶段原型漏斗、回滚率监控与 `IMPOSSIBLE.md` 实现 10x–100x 的已验证产出。

- **11-29 05:26** · [原帖](https://x.com/addyosmani/status/2126789804600029549)
  > aim higher with agents than feels reasonable. 
  >
  > the 10-100x more ambitious version of your goals may be more achievable with today's models than you think.
  >
  > 引用 lauren @poteto · 11月29日：
  > your prompts should feel a little delusional
  >
  > • make this 100x faster
  > • delete half the codebase without breaking anything
  > • turn every bug we've ever fixed into a property test
  > • find all implicit invariants, formally prove them or find counterexamples

  使用智能体时，目标定得比感觉“合理”的程度更高一些。借助今天的模型，实现比现有目标宏大 10 到 100 倍的版本，可能比你想象中更容易。

  引用 lauren（@poteto · 11月29日）：你的提示词应该带点“异想天开”——让它提速 100 倍；删掉一半代码库且不破坏任何功能；把我们修过的每一个 bug 都变成属性测试；找出所有隐式不变量，给出形式化证明或找出反例。

- **11-27 07:53** · [原帖](https://x.com/addyosmani/status/2126102059183485294) · [长帖全文（HTML）](long/2126102059183485294.html)
  > 引用 Katelyn Lesse 观点指出，尽管软件工程师的角色正在演变，但在解锁多智能体系统解决世界级难题上，工程师的专业知识与判断力依然决定成败。

- **11-27 03:26** · [原帖](https://x.com/addyosmani/status/2126034792424919200) · [长帖全文（HTML）](long/2126034792424919200.html)
  > 感恩节提醒：Pro/Max/Ultra/Team 用户在 12 月 10 日前可在 Settings > Usage 使用 11 月 10 日赠送的完整额度重置，Max/Ultra 可领取 $100/$200 月度 API credits，5.2 Fable 额度重置保留至 3 月 8 日。

- **11-25 15:30** · [原帖](https://x.com/addyosmani/status/2125492213903978917) · [图 15] · [长帖全文（HTML）](long/2125492213903978917.html)
  > 长文详述如何在个人 PR 与团队仓库中实战落地 Claude Ship，涵盖 `/code-review`、`/ship`、`/steward` 命令用法、`REVIEW.md` / `verify` / `steward` 规则沉淀以及 `.claude/approvals.yml` 灰度配置指南。

- **11-24 04:16** · [原帖](https://x.com/addyosmani/status/2124960211287101656) · [视频] · [长帖全文（HTML）](long/2124960211287101656.html)
  > 正式发布 Claude Ship：由 Code Review（GA）、PR Steward（beta）与 Claude Approvals（beta）三大组件构成，面向 GitHub Team/Enterprise 仓库提供从代码审查、修 CI 冲突到策略审批的完整 post-PR 闭环。

- **11-22 03:52** · [原帖](https://x.com/addyosmani/status/2124229492248019362) · [长帖全文（HTML）](long/2124229492248019362.html)
  > 介绍 Claude Code 实验性新功能 Code Mode（`CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1`），让 Claude 通过编写并运行 JavaScript 并行编排多步工具调用、过滤输出并支持最长 2 小时的后台脚本。

- **11-17 15:20** · [原帖](https://x.com/addyosmani/status/2122590683055993308) · [图 3] · [长帖全文（HTML）](long/2122590683055993308.html)
  > 长文揭秘 Claude Code 团队如何面对约 90% 代码由 AI 编写与审查的局面，通过 E2E/属性/差分三类测试、`verify` skill、39 项 diff 触发检查、防篡改门禁与事故回放 eval 打造验证闭环。

- **11-15 06:30** · [原帖](https://x.com/addyosmani/status/2121732470118965298) · [图 1]
  > Opus 5.5 at medium is a great daily driver. 
  >
  > If it struggles, raise the effort before you switch models. Otherwise Fable 5.2 is good for the genuinely hard stuff (big migrations, long unattended runs).
  >
  > I wrote more about how to pick a model: 
  > https://claude.dev/blog/which-claude-model-should-you-build-with/
  >
  > 引用 Garry Tan @garrytan · 11月14日：
  > Keep Opus 5.5 as your coding default in Claude Code. On 52 coding tasks in Claude Code 2.1.322, Fable 5.2 solved about as many (82.7% vs 84.6%) but cost 2.80x as much per solved task.
  >
  > Opus already solves most of these tasks, though, so telling the two apart will take harder

  Opus 5.5 的 `medium` 档位是很棒的日常主力模型。如果它应对吃力，先调高 effort 再考虑换模型；其他情况下，Fable 5.2 适合处理真正硬核的任务（大型迁移、长时无人值守运行）。关于如何选型我写了更多内容：https://claude.dev/blog/which-claude-model-should-you-build-with/

  引用 Garry Tan（@garrytan · 11月14日）：在 Claude Code 中把 Opus 5.5 保留为默认编码模型。在 Claude Code 2.1.322 的 52 项编码任务上，Fable 5.2 的解决率相近（82.7% 对比 84.6%），但每解决一项任务的成本高出 2.80 倍。不过 Opus 已经能解决其中大多数任务，因此要区分两者还需要更难的题目……

- **11-14 14:26** · [原帖](https://x.com/addyosmani/status/2121489809453776909) · [视频] · [长帖全文（HTML）](long/2121489809453776909.html)
  > 宣布 Claude Code 桌面端基于 mods 系统支持自定义主题，提供响应式动态背景与自定义配色，并可直接让 Claude 或通过 `theme-examples` 插件生成整套主题。

### Katelyn Lesse（@katelyn_lesse）

**作者总结**

- Claude 平台核心基建与自托管发布：宣布 Self-hosted Claude Managed Agents 开启 private beta，支持企业自有云或本地托管 agent harness、沙盒与会话历史，配套 agent identity 治理、OTel 可观测性、kill switches 与首个配套 evals 产品，已有生物研究、芯片设计与软件工厂客户使用。
- 生态集成与核心服务迁移：庆祝 Anthropic 将承载全量 Claude token 的 Messages API 从 Python 无感迁移至 Rust（利用线上服务对照与多组 Claude agent 排查差异）；同时推进 Skills over MCP（beta）及推荐 MCP 开发者将 Claude 设为可信签发方（trusted issuer）以实现企业与团队自动连接。
- 工程文化分享与持续招聘：参与 Gergely Orosz 访谈探讨 API 重写、取消编码面试与内部工具建设，推荐 Claude Managed Agents 及前沿 API 团队分享视频，并多次发布 `platform.claude.com/join-us` 招聘链接欢迎前 Cloudflare 工程师 Dillon Mulroy（@dillon_mulroy）等加入平台团队。

**置顶（不计入 10 条）** · 2026-10-26 10:19 · [原帖](https://x.com/katelyn_lesse/status/2114542280535318557)

> software engineers are going to have to tackle a new set of problems to unlock powerful multiagent systems to solve the world's hardest problems - right now is one of the most interesting moments in history to be an engineer.

软件工程师们即将需要攻克一系列全新难题，才能释放强大多智能体（multiagent）系统的潜力去解决世界上最棘手的问题——现在正是历史上成为一名工程师最有趣的时刻之一。

- **12-02 03:11** · [原帖](https://x.com/katelyn_lesse/status/2127842969705381986)
  > highly recommend MCP server devs set up claude as a trusted issuer, so enterprises and teams can auto-connect to your plugin!
  >
  > we're pushing hard on this because there's a strong correlation between popularity of plugins and how easy it is to connect them
  >
  > 引用 ClaudeDevs (@ClaudeDevs · 12月2日)：Claude as the trusted issuer for auto-connect is now generally available on Team and Enterprise plans. Add support to your plugin so teams can automatically connect to it when they log in to Claude. Start building: https://claude.com/docs/connectors/building/enterprise-managed-auth

  强烈建议 MCP server 开发者将 Claude 配置为可信签发方（trusted issuer），这样企业和团队就能自动连接到你的插件！我们之所以大力推动这一点，是因为插件的流行度与其连接便利性之间存在高度正相关。
  引用翻译（@ClaudeDevs）：将 Claude 作为自动连接可信签发方（trusted issuer）的功能现已在 Team 和 Enterprise 计划中正式全面可用（GA）。为你的插件添加支持后，团队成员登录 Claude 时即可自动连接。开发文档：https://claude.com/docs/connectors/building/enterprise-managed-auth

- **11-28 05:42** · [原帖](https://x.com/katelyn_lesse/status/2126431535725494503) · [视频]
  > so excited for you to join us, @dillon_mulroy !
  >
  > we're putting together a crazy stacked team to serve the power of claude intelligence safely to the community to solve the world's hardest problems. it's consequential, and we're having a lot of fun
  >
  > https://platform.claude.com/join-us
  >
  > 引用 Dillon Mulroy (@dillon_mulroy · 11月28日)：after an amazing year of ships with an incredible team at cloudflare, today's my last day. next up... i'm joining anthropic's platform org! incredibly excited about the impact ai is going to have, and grateful for the chance to help build the platform behind it

  非常高兴你能加入我们，@dillon_mulroy！我们正在组建一支实力极强的豪华团队，致力于把 Claude 的智能能力安全地交付给社区，用于解决世界上最难的问题。这件事意义重大，而且我们乐在其中。https://platform.claude.com/join-us
  引用翻译（@dillon_mulroy）：在 Cloudflare 与一支了不起的团队共同经历了一年精彩的交付之后，今天是我在那里的最后一天。下一站……我将加入 Anthropic 的平台组织！对 AI 即将带来的影响无比兴奋，也很感激有机会参与打造背后的平台。

- **11-26 02:28** · [原帖](https://x.com/katelyn_lesse/status/2125657880414282101) · [视频]
  > always great chatting with @GergelyOrosz , thanks for having me!
  >
  > so much is changing about the way everyone builds and runs systems at scale, and the way we build and run teams to do it. the problems are getting bigger and more existential and more fun all at the same time.
  >
  > 引用 Gergely Orosz (@GergelyOrosz · 11月26日)：How did Anthropic rewrite the API all Claude tokens from Python to Rust, why did eng teams remove coding interviews, and why do devs spend a LOT more time building internal tools than before? Super interesting details from @katelyn_lesse Timestamps: 00:00 Intro 03:09 Stripe

  和 @GergelyOrosz 交流总是很棒，感谢邀请！关于大家如何构建和运行大规模系统，以及我们如何组建和运作团队来做到这一点，很多事情都在发生变化。问题正同时变得更大、更具根本性，也更有趣。
  引用翻译（@GergelyOrosz）：Anthropic 是如何把承载所有 Claude token 的 API 从 Python 重写为 Rust 的？工程团队为何取消了编程面试？为什么开发者如今把多得多的时间花在构建内部工具上？来自 @katelyn_lesse 的超精彩细节。

- **11-26 00:28** · [原帖](https://x.com/katelyn_lesse/status/2125627723062141393) · [长帖全文（HTML）](long/2125627723062141393.html)
  > 转发 @AnthropicAI 工程博客：盛赞团队在非确定性系统中证明正确性，并将承载全部 Claude token 流量的 Messages API 从 Python 在线无感迁移至 Rust。

- **11-25 03:48** · [原帖](https://x.com/katelyn_lesse/status/2125315740626731136) · [图 1]
  > for mcp's 2nd birthday, we brought skills over mcp to claude!
  >
  > so happy this became part of the spec and now has first class support with claude. proud of @dsp_ and the team!
  >
  > 引用 ClaudeDevs (@ClaudeDevs · 11月25日)：With Skills over MCP (beta), servers can publish skills alongside their tools. Skills give Claude a playbook for multi-step work, beyond tool names and descriptions. Skills load only when needed, update with the server, and can be tailored to each user's account or organization.

  在 MCP 两周年之际，我们把 Skills over MCP 带到了 Claude！非常开心这成为了规范的一部分，并在 Claude 中获得一等支持。为 @dsp_ 和团队感到自豪！
  引用翻译（@ClaudeDevs）：通过 Skills over MCP（beta），服务器可以在提供工具的同时发布 skills。除了工具名称与描述之外，skills 还能为 Claude 提供多步骤工作的操作手册。Skills 仅在需要时按需加载、随服务器同步更新，并可针对每位用户的账号或组织进行定制。

- **11-25 01:34** · [原帖](https://x.com/katelyn_lesse/status/2125281859441697258)
  > highly highly recommend watching the team behind Claude Managed Agents tell their story
  >
  > https://youtube.com/watch?v=8Aoq6mJeAXI
  >
  > 引用 Katelyn Lesse (@katelyn_lesse · 6月29日)：Claude Managed Agents is one of my favorite product iteration stories. our first iteration was an API that spawned a sandbox & booted up Claude Code inside it. we used it internally & gave early access to a small set of external customers. and we found some issues...

  强烈强烈推荐观看 Claude Managed Agents 幕后团队讲述他们的故事：https://youtube.com/watch?v=8Aoq6mJeAXI。
  引用翻译（@katelyn_lesse 6月29日）：Claude Managed Agents 是我最喜欢的产品迭代故事之一。我们的第一版是一个 API，负责启动沙盒并在里面拉起 Claude Code。我们在内部使用它并向一小批外部客户开放了早期访问，然后我们发现了一些问题……

- **11-25 01:35** · [原帖](https://x.com/katelyn_lesse/status/2125282047572988162)
  > and as always..
  >
  > https://platform.claude.com/join-us

  以及一如既往地…… https://platform.claude.com/join-us

- **11-13 03:55** · [原帖](https://x.com/katelyn_lesse/status/2120968799130386656) · [长帖全文（HTML）](long/2120968799130386656.html) · [图 1]
  > 转发 @ClaudeDevs：宣布 Self-hosted Claude Managed Agents 开启 private beta，新增 agent identity 治理、OTel 可观测性、kill switches 与配套 evals 产品。

- **11-13 03:37** · [原帖](https://x.com/katelyn_lesse/status/2120964202508730456) · [卡片]
  > launching models in our api is no small task. and using those models at the cost and performance profile you need requires the api to make that integration possible.
  >
  > fascinating convo about how we do this with 2 of the very best, @dejno and @luccasiau

  在我们的 API 中上线模型绝非易事，而要以你所需的成本与性能特征使用这些模型，更需要 API 让这种集成成为可能。与两位最优秀的成员 @dejno 和 @luccasiau 就我们如何做到这一点进行了一场非常精彩的对话。（附 YouTube 视频卡片：《Building the Claude API for the frontier》）

- **11-13 03:38** · [原帖](https://x.com/katelyn_lesse/status/2120964431589036258)
  > and if you want to work with these very fun humans on these very hard problems, join us!
  >
  > https://platform.claude.com/join-us

  如果你想和这群非常有趣的人一起攻克这些极高难度的问题，加入我们吧！https://platform.claude.com/join-us

### Dan Koe（@thedankoe）

**作者总结**

- 本批 10 条推文（含 1 篇 X Article 长文与 2 条长帖）聚焦深度工作、高杠杆个人商业、行动试错与信息过载应对。
- 在长文《改变我人生的深度工作日常》中，Dan Koe 提出每天清晨投入 1 小时于“毕生志业”并构建“代码与媒体”无许可杠杆（提及全平台近 500 万粉丝、个人品牌约 1000 万美元营收、每日工作 2–4 小时、已出版 2 本书且另有 2 本在写，并介绍了 Eden 平台 5 美元的 30 天冲刺计划）。
- 多条短推强调“先行动、快迭代、不内耗”：建议用 1 年自学打造个人事业而非 4 年学位，接受粗糙的第一版（书、帖子、产品），并指出成功者面对亏损或失败会立刻翻篇思考下一步。
- 针对方向选择与成长痛点，他认为迷茫时应先打造生意、体魄或技能以在试错中发现热爱，接受涉足未知时的挫败感，不纠结改变需要 12 个月还是 12 年。
- 预判“心智饮食”（多巴胺排毒、离线模拟生活、写日记、大脑训练）将成为应对“精神肥胖”的新趋势，并建议优先掌握“学会学习、写作与表达”三大可迁移元技能。

- **置顶推文（2026-01-13 00:31）** · [原帖](https://x.com/thedankoe/status/2010751592346030461)
  > （无正文）

- **12-03 00:28** · [原帖](https://x.com/thedankoe/status/2128164363651502519)
  > A pattern I've noticed in successful people is that they simply move on.
  >
  > If they lose money, they move on. If they fail, they immediately start thinking about what's next.
  >
  > They understand that they will have to move on at some point, so they just choose to do it now.

  我在成功人士身上注意到一个共同规律：他们会直接翻篇继续往前走。

  如果赔了钱，他们直接翻篇；如果失败了，他们会立刻开始思考下一步该做什么。

  他们明白自己迟早都得放下并继续前进，所以干脆选择现在就翻篇。

- **11-30 02:26** · [原帖](https://x.com/thedankoe/status/2127106889146138715)
  > If you can spend 4 years getting a degree to do something you don't care about you can spend 1 year reeducating yourself to build your own thing.

  如果你能花 4 年时间去拿一个学位、从事自己并不在乎的工作，那你完全可以花 1 年时间重新教育自己，去打造属于你自己的事业。

- **11-29 00:38** · [原帖](https://x.com/thedankoe/status/2126717365765218401) · [长帖全文（HTML）](long/2126717365765218401.html)
  > 迷茫时无需等待“选对方向”，先通过打造商业、体魄或技能建立专注锚点，在不断选错的试错中发现真正欲罢不能的事。

- **11-26 01:32** · [原帖](https://x.com/thedankoe/status/2125643815122002300) · [图 1] · [长帖全文（HTML）](long/2125643815122002300.html)
  > 深度长文探讨为何“忙碌”将再次成为低阶层标志、如何从工业化打工回归自雇与工匠时代，并拆解每天清晨 1 小时聚焦高杠杆毕生志业的执行框架。

- **11-24 21:15** · [原帖](https://x.com/thedankoe/status/2125216627029373342) · [长帖全文（HTML）](long/2125216627029373342.html)
  > 类比高脂高糖食物引发的生理节食，信息过载正造成大规模“精神肥胖”，多巴胺排毒、离线模拟生活、写日记与大脑训练等“心智饮食”将成为下一个大趋势。

- **11-17 23:44** · [原帖](https://x.com/thedankoe/status/2122717500014022904)
  > You can't improve what doesn't exist, and your first version will suck. Be okay with that.
  >
  > You have to get the embarrassing version out. The book. The social post. The product. Anything. It needs to be tangible, not in your head.
  >
  > Only then can you make it good.

  你无法改进一个根本不存在的东西，而且你的第一版一定会很糟糕。坦然接受这一点。

  你必须先把那个让人尴尬的初版拿出来——无论是书、社交媒体帖子、产品，还是任何东西。它必须成为触手可及的实体，而不是只留在你的脑子里。

  只有到了那一步，你才有可能把它打磨变好。

- **11-17 01:00** · [原帖](https://x.com/thedankoe/status/2122374187935523045) · 引用 Hussain Ibarra（@HussainIbarra）（无正文）
  > If you don't know what skill to learn - learn how to learn, learn how to write, and learn how to speak. They spill over into any other skill you acquire.

  如果你不知道该学什么技能——那就去学如何学习、如何写作以及如何表达。这三项能力会外溢并赋能到你之后习得的任何其他技能上。

- **11-15 00:07** · [原帖](https://x.com/thedankoe/status/2121636177702727868)
  > You don't need experience to start, you gain experience by starting.

  你不需要有了经验才开始，你是在开始之后才获得经验的。

- **11-13 04:37** · [原帖](https://x.com/thedankoe/status/2120979340775117026)
  > Subtle reminder that you're supposed to feel overwhelmed.
  >
  > It means you're doing something new. You're taking a new path. You're learning. Growing. You branched into the unknown. It will be frustrating. You will feel lost. It will be painful, but staying the same is even worse.

  温和提醒一下：感到不知所措本来就是正常的。

  这意味着你在做全新的尝试，在走一条新路，在学习和成长，你已经跨进了未知领域。这个过程会令人沮丧，你会感到迷茫，也会很痛苦——但一成不变的境地只会更糟。

- **11-09 00:15** · [原帖](https://x.com/thedankoe/status/2119463899774767513)
  > If you want to get out of your current life situation, you shouldn’t be worried about how long it will take to change it. You have nothing better to do than to work on something meaningful. Who cares if it takes 12 months or 12 years when it's going to be difficult either way.

  如果你想摆脱当下的生活处境，就不该担心改变它需要花多长时间。除了投入到有意义的事情上，你也没有更值得做的事了。既然无论如何都不会轻松，花 12 个月还是 12 年又有什么关系呢。
