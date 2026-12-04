# X KOL 日报 · 2026-12-04

> 抓取范围：每位作者最近 10 条推文 · 覆盖 22 个账号 · 共 220 条（置顶另注）

## 全局总结

今天的主线是“后量子密码紧急迁移”和“企业级 AI 继续落地”。美国政府与 Amazon、Anthropic、Apple、Cloudflare、Google、Microsoft、OpenAI、Oracle 同日发声，呼吁尽快迁移到 NIST 后量子密码标准；Anthropic 同时宣布 Claude 首次支持本地部署，Claude Managed Agents 与 Terraform provider 也补齐企业集成能力。Cognition 宣布以 780 亿美元估值融资超 30 亿美元，年化收入达 14 亿美元，并给 Devin 加上 GPU。模型侧，MiniMax-M4 同时登陆 OpenCode Go 与 Command Code GOAT，GLM 5.4、SubQ Savant 1.4、MedGemma 2、Gemini 4 Live 等密集更新。开发者实践方面，宝玉连发长文解读 PQC、芯片出口争议、AI 术语与订阅价值；歸藏讨论“删除代码中的非结构化文本”和“培养审美重于学提示词”。Muse Charm 在巴西上线，Antigravity 推出科学文献插件与设置搜索。

- 安全与合规：美国政府与八家公司呼吁 PQC 迁移；Claude 首次支持 on-prem；Cognition CSO 解读密码学披露。
- 资本与增长：Cognition 780 亿美元估值融资 30 亿美元；Devin 每日合并 PR 增长 95%，年化收入 14 亿美元。
- 模型与工具：MiniMax-M4、GLM 5.4、SubQ Savant 1.4（400 万上下文）、MedGemma 2、Gemini 4 Live/Live Translate。
- 企业集成：Anthropic Terraform provider、Claude Managed Agents on Bedrock、Claude on Apple Watch、Personal Finance。
- 开发者方法论：宝玉的 PQC/芯片/AI 术语/订阅价值长文；歸藏的“删文档、练审美”；小互的“聪明人盲区”。
- 产品与生态：Antigravity 科学文献插件与设置搜索；Muse Charm 巴西上线；Joka 海报工具；Rex 终端。

## 账号动态

### Cognition（@cognition）

**作者总结**

- 宣布以 780 亿美元估值完成超 30 亿美元融资；9 月以来每日合并 Devin PR 增长 95%，年化收入从 9 亿增至 14 亿美元。
- Devin 获得 NVIDIA T4 GPU，游戏从 1 FPS 提升到 60 FPS，并推出 9000+ 美元独立开发者额度。
- 首席安全官 Alex Stamos 发文解读本周密码学披露，说明 Cognition 的后量子迁移。
- 延续 AWS Transform 中的 Devin 与 SWE-2.1 系列。

**置顶（不计入 10 条）** · [原帖](https://x.com/cognition/status/2128555235354292489) · [图]
> Cognition has raised over $3 billion at a $78 billion valuation, led by Founders Fund, General Catalyst, Lightspeed, Khosla Ventures, and Avenir.
>
> Since September, daily merged Devin PRs are up 95% and our run-rate has grown from $900M to over $1.4B.

Cognition 以 780 亿美元估值完成超过 30 亿美元融资，由 Founders Fund、General Catalyst、Lightspeed、Khosla Ventures 和 Avenir 领投。自 9 月以来，每日合并的 Devin PR 增长 95%，年化收入从 9 亿美元增长到超过 14 亿美元。

- **12-04 07:40** · [原帖](https://x.com/cognition/status/2128635493868814523)
> This week's disclosures affect some widely used cryptographic algorithms.
>
> Our Chief Security Officer @alexstamos explains which ones are impacted, which remain safe, and how Cognition is moving to post-quantum cryptography.

本周披露的安全问题影响了一些广泛使用的密码算法。我们的首席安全官 @alexstamos 解释了哪些受影响、哪些仍安全，以及 Cognition 如何向后量子密码迁移。

- **12-04 07:40** · [原帖](https://x.com/cognition/status/2128635496331198716) · [卡片]
> Link to our post:

帖子链接。

- **12-03 08:02** · [原帖](https://x.com/cognition/status/2128278587392262504) · [图]
  > Introducing Devin in AWS Transform.
  >
  > AWS Transform modernizes legacy code. Devin takes on the work to get it running in production on AWS, with engineers reviewing changes and deciding what ships.
  >
  > Learn more: https://devin.ai/blog/devin-in-aws-transform

  正式推出 Devin in AWS Transform。AWS Transform 负责对遗留代码进行现代化改造，Devin 负责接手将其部署到 AWS 生产环境中运行的各项工作，工程师则负责审查变更并决定最终上线内容。了解更多：https://devin.ai/blog/devin-in-aws-transform

- **12-03 01:29** · [原帖](https://x.com/cognition/status/2128179682491486613) · [视频]
> Devin just got a GPU 🎮🕹️
>
> Build, playtest, and ship games from anywhere in Unity, Unreal Engine, Godot, and more.
>
> We’re also offering over $9000 in credits for Indie Devs building with Devin!

Devin 现在有 GPU 了。你可以在 Unity、Unreal Engine、Godot 等引擎中随时随地构建、试玩并发布游戏。我们还为使用 Devin 的独立开发者提供超过 9000 美元的额度。

- **12-03 01:29** · [原帖](https://x.com/cognition/status/2128179684680651134) · [视频] · [图]
> Until now, Devin could compile your game but couldn't really play it. On a CPU, games ran at about 1 FPS, which is too slow for useful debugging.
>
> Now each session gets its own NVIDIA T4, and the same Minecraft mod runs at 60 FPS.

此前 Devin 能编译游戏，却不能真正试玩：在 CPU 上游戏只有约 1 FPS，慢到无法有效调试。现在每个会话都有独立 NVIDIA T4，同一个 Minecraft 模组可跑到 60 FPS。

- **11-26 02:33** · [原帖](https://x.com/cognition/status/2125659035231780966) · [视频]
  > Introducing Org Charts
  >
  > - One canvas for all your Devin Bots
  > - View progress across outcomes and goals
  > - See what needs your attention and action
  >
  > Live today in Devin Bots.

  正式推出 Org Charts：在同一画布上统一管理所有 Devin Bots；按结果与目标查看进展；一目了然地看到需要你关注和处理的事项。今日已在 Devin Bots 中上线。

- **11-26 02:33** · [原帖](https://x.com/cognition/status/2125659037824082129) · [卡片]
  > Read more about Org Charts, the easiest way to check on your bots during a holiday meal:
  > （附卡片：All Bots views for Devin Bots - Devin Docs - https://t.co/HxWMhWNKUc）

  了解更多关于 Org Charts 的信息——假期聚餐期间查看名下 Bot 状态的最轻松方式：All Bots views for Devin Bots - Devin Docs（https://t.co/HxWMhWNKUc）

- **11-25 23:43** · [原帖](https://x.com/cognition/status/2125616479936639150) · [视频]
  > Over the past week, we've loved seeing what everyone has built with Devin Bots.
  >
  > One of our favorites: electrical engineering student @sagecadence_ is building hardware with a team of Devin Bots that research components, work on the firmware and check her work.
  >
  > 引用 @cognition：Meet Devin Bots. From writing firmware to merging thousands of PRs a week, a Devin Bot leads a team of agents to get the job done.

  过去一周，我们很高兴看到大家用 Devin Bots 构建出的各种项目。其中我们最喜欢的案例之一：电子工程专业学生 @sagecadence_ 正带领一支由 Devin Bots 组成的团队研发硬件，这些 Bot 负责调研元器件、编写固件并核查她的工作。
  引用 @cognition 翻译：认识一下 Devin Bots。从编写固件到每周合并数千个 PR，一个 Devin Bot 会带领一支智能体团队把任务完成。

- **11-25 23:43** · [原帖](https://x.com/cognition/status/2125616483107831864) · [卡片]
  > Try Devin Bots:
  > （附卡片：Devin Bots | Devin - https://t.co/xzZydmM7lR）

  体验 Devin Bots：Devin Bots | Devin（https://t.co/xzZydmM7lR）

- **11-25 03:07** · [原帖](https://x.com/cognition/status/2125305349414523061) · [图]
  > Introducing SWE-2.1, our latest coding model.
  >
  > Like its predecessor, SWE-2.1 is trained with pure reinforcement learning on Kimi K3. It delivers large gains over SWE-2 across a wide range of benchmarks.
  >
  > SWE-2.1 is free for all Devin Pro, Max, and Teams for the next two weeks.

  正式发布我们的最新编程模型 SWE-2.1。与前代模型一样，SWE-2.1 基于 Kimi K3 通过纯强化学习训练而成。它在多项基准测试中相比 SWE-2 实现了大幅提升。未来两周内，SWE-2.1 将向所有 Devin Pro、Max 和 Teams 用户免费开放。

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

- MiniMax M4 上线 OpenCode Go：2.74T 总参数/66B 激活、100 万上下文、多模态。
- GLM 5.4 上线 OpenCode Go。
- 延续 Hy4 flash 免费与“$10 得 $100”OpenCode Go 额度。
- OpenCode Rune 桌面端、视频生成工具与 codemode 运行时继续推进。

**置顶（不计入 10 条）** · [原帖](https://x.com/opencode/status/2127483593572139374) · [置顶] · [视频]
> O P E N C O D E
> I P H O N E
> A N D R O I D

  OpenCode 登陆 iPhone 与 Android。

- **12-04 00:10** · [原帖](https://x.com/opencode/status/2128522211523019208)
> MiniMax M4 is now available in OpenCode Go
>
> 2.74T/66B · 1M context · Multi-modal

MiniMax M4 已上线 OpenCode Go：2.74T 总参数/66B 激活、100 万上下文、多模态。

- **12-03 19:51** · [原帖](https://x.com/opencode/status/2128457066042073206)
> GLM 5.4 is now available in OpenCode Go

GLM 5.4 已上线 OpenCode Go。

- **12-01 00:39** · [原帖](https://x.com/opencode/status/2127442432409399313) · [图]
  > Hy4 flash did 125T tokens across 164.8K users in its first two weeks
  >
  > you can keep using it for free in OpenCode
  >
  > or get $100 of usage for $10 with OpenCode Go

  Hy4 flash 在上线前两周内面向 164.8K 名用户处理了 125T tokens。你可以在 OpenCode 中继续免费使用该模型，或通过 OpenCode Go 以 10 美元获取价值 100 美元的用量。

- **12-01 00:39** · [原帖](https://x.com/opencode/status/2127442480757080548) · [卡片]
  > （无正文，附卡片：AI Model Usage Rankings | OpenCode Data - https://t.co/gmVlXUzRoK）

  （无正文推文，附带 OpenCode Data 网页卡片：AI Model Usage Rankings | OpenCode Data）

- **12-01 00:13** · [原帖](https://x.com/opencode/status/2127435851017916564) · [图]
  > HungerG was Step 5 from StepFun
  >
  > 9T tokens and 31.4K users in its first week
  >
  > it's now available in OpenCode Go

  代号 HungerG 的模型正是来自 StepFun 的 Step 5。它在首周面向 31.4K 名用户处理了 9T tokens，现已上线 OpenCode Go。

- **12-01 00:13** · [原帖](https://x.com/opencode/status/2127435938616029430) · [卡片]
  > （无正文，附卡片：AI Model Usage Rankings | OpenCode Data - https://t.co/gmVlXUzRoK）

  （无正文推文，附带 OpenCode Data 网页卡片：AI Model Usage Rankings | OpenCode Data）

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

- **11-26 17:31** · [原帖](https://x.com/opencode/status/2125885121282593220) · [图]
  > Hy4 flash is now doing 10T tokens a day
  >
  > Free exclusively on OpenCode untill the end of the week

  Hy4 flash 目前日均消耗达到 10T tokens。本周末前可在 OpenCode 独家免费使用。

- **11-26 17:32** · [原帖](https://x.com/opencode/status/2125885381308723441) · [卡片]
  > （无正文，附卡片：AI Model Usage Rankings | OpenCode Data - https://t.co/gmVlXUzRoK）

  （无正文推文，附带 OpenCode Data 网页卡片：AI Model Usage Rankings | OpenCode Data）

### Command Code（@CommandCodeAI）

**作者总结**

- MiniMax-M4 上线 GOAT，并称经工具修复后渲染快 2.5 倍、错误减少 75%（雪花球示例成本 $1.59）。
- SubQ Savant 1.4 上线：400 万上下文（同类首个）、比 Sonnet 便宜 20 倍。
- 预告“又一个令人兴奋的开放模型”即将发布。
- 延续 GLM-5.4、Amazon Ergo、MOAT 与 GOAT 低价策略。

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

- **12-04 06:21** · [原帖](https://x.com/CommandCodeAI/status/2128615551941652583) · [视频] · [图]
> MiniMax-M4 renders 2.5x faster with our tool repairs.
>
> Built this Snow Globe with /design.
> - $1.59 cost
> - 75% fewer errors
> - 2.5x fast rendering

经过我们的工具修复，MiniMax-M4 渲染速度提升 2.5 倍。用 /design 构建了这个雪花球：成本 1.59 美元、错误减少 75%、渲染快 2.5 倍。

- **12-04 02:53** · [原帖](https://x.com/CommandCodeAI/status/2128563256860320107)
> SubQ Savant 1.4 is now live in Command Code.
>
> - 4M context (first of its kind)
> - 20x cheaper than Sonnet
> - Available all plans & MOAT members

SubQ Savant 1.4 已上线 Command Code：400 万上下文（同类首个）、比 Sonnet 便宜 20 倍，所有计划与 MOAT 会员可用。

- **12-03 23:22** · [原帖](https://x.com/CommandCodeAI/status/2128510281815113923)
> MiniMax-M4 now live in Command Code GOAT.
>
> - 1M token context
> - 2.74T total, 66B active params
> - Multimodal with reasoning
>
> Available on GOAT and above plans + MOAT members.

MiniMax-M4 已上线 Command Code GOAT：100 万 token 上下文、2.74 万亿总参数/660 亿激活、带推理的多模态。GOAT 及以上计划与 MOAT 会员可用。

- **12-03 23:22** · [原帖](https://x.com/CommandCodeAI/status/2128510282960150605)
> Congrats to @MiniMax_AI for another impressive ship.
> Excited to be day 0 launch partners. 🤝

祝贺 @MiniMax_AI 又一次令人印象深刻的发布。很高兴成为 Day 0 发布伙伴。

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

### Anthropic（@AnthropicAI）

**作者总结**

- 与 Amazon、Apple、Cloudflare、Google、Microsoft、OpenAI、Oracle 联合声明，支持 NIST 后量子密码标准并呼吁加速迁移。
- 发布 AI 使用与幸福感的观察性研究：使用方式比时长更影响幸福感。
- 本周早些时候发布格密码论文、神经元可解释性、Siren 评估，并完成 IPO。
- 工程博客复盘 Messages API 的 Python→Rust 迁移。

- **12-03 11:18** · [原帖](https://x.com/AnthropicAI/status/2128328091781226844) · [长帖全文（HTML）](long/2128328091781226844.html)
> Amazon、Anthropic、Apple、Cloudflare、Google、Microsoft、OpenAI 与 Oracle 联合声明：支持 NIST 后量子密码标准，呼吁尽快迁移。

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

### ClaudeDevs（@ClaudeDevs）

**作者总结**

- Anthropic Terraform provider 公测：以代码管理 Claude Managed Agents、工作区、成员、Skills 与部署。
- Built with Claude Japan 2026 收官：225 个项目参赛，三甲为 Backfull、よみどころ、HIRAKU。
- Claude Managed Agents 在 Amazon Bedrock 公测，Agent 使用企业 IAM、审计日志与基础设施。
- 延续 auto-connect、Claude Code Projects、Claude Security GitHub Action 等更新。

- **12-04 07:37** · [原帖](https://x.com/ClaudeDevs/status/2128634866883604788)
> 来认识一下 Built with Claude Japan 2026 的获奖者吧！开发者们提交了 225 个项目，从面向小型货运公司的工具到无障碍游戏应有尽有。
>
> 日本的黑客松终于结束了！恭喜所有获奖者！
>
> https://cerebralvalley.ai/e/built-with-claude-japan2026/hackathon/gallery #claudejapan2026

来认识一下 Built with Claude Japan 2026 的获奖者！开发者提交了 225 个项目，从面向小型货运公司的工具到无障碍游戏应有尽有。日本黑客松终于结束，恭喜所有获奖者！https://cerebralvalley.ai/e/built-with-claude-japan2026/hackathon/gallery

- **12-04 07:37** · [原帖](https://x.com/ClaudeDevs/status/2128634868456386958) · [长帖全文（HTML）](long/2128634868456386958.html)
> Built with Claude Japan 2026 三甲：Backfull（货运等待/空驶记录）、よみどころ（47 都道府县许可规则映射）、HIRAKU（设计模拟测试）。

- **12-04 06:43** · [原帖](https://x.com/ClaudeDevs/status/2128621163396088106)
> The Anthropic Terraform provider is now in public beta.
>
> Define Claude Managed Agents, workspaces, and members as code, version them with the rest of your infrastructure, and review each change with terraform plan.
>
> Set `anthropics/anthropic` as a provider to try it.

Anthropic Terraform provider 进入公开 beta。可用代码定义 Claude Managed Agents、工作区和成员，与其余基础设施一起版本管理，并用 terraform plan 审查每次变更。将 `anthropics/anthropic` 设为 provider 即可试用。

- **12-04 06:43** · [原帖](https://x.com/ClaudeDevs/status/2128621165103186256) · [卡片]
> The provider also manages:
>
> Claude Managed Agents
> - Environments and vaults
> - Skills and memory stores
> - Deployments
>
> Admin API
> - Service accounts and Workload Identity Federation
> - Customer-managed encryption keys
>
> Docs:

该 provider 还管理：Claude Managed Agents 的环境与 vault、Skills 与记忆存储、部署；Admin API 的服务账号与 Workload Identity Federation、客户管理加密密钥。文档见链接。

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

### Claude（@claudeai）

**作者总结**

- Personal Finance 在美面向 100% 的 Pro、Max、Ultra 用户开放 beta。
- Claude 正式登陆 Apple Watch：抬腕开始或继续语音对话，所有计划可用。
- 通过 AWS AI Factories 支持企业本地部署，提示词与输出留在自有数据中心。
- 展示悉尼 Garvan 研究所用 Claude 研究疾病与新药。

- **12-04 02:17** · [原帖](https://x.com/claudeai/status/2128554320027066723) · [视频] · [图]
> Personal Finance in Claude has now rolled out in beta to 100% of Pro, Max, and Ultra users in the US.

Claude 的 Personal Finance 已在美面向 100% 的 Pro、Max、Ultra 用户开放 beta。

- **12-03 23:11** · [原帖](https://x.com/claudeai/status/2128507514912407674) · [视频] · [图]
> Claude is now on Apple Watch. Start a voice conversation from your wrist, or continue a recent one.
>
> Available on all plans. Update the Claude app on your iPhone to get started.

Claude 现已登陆 Apple Watch。抬腕即可开始语音对话，或继续最近的对话。所有计划可用；更新 iPhone 上的 Claude 应用即可开始。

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

### Google Gemini（@GeminiApp）

**作者总结**

- **Tasks 免费扩容与功能月报**：12 月 3 日宣布将 Gemini 中的后台自动化功能 Tasks 免费扩展至 190 个国家和地区的数亿名符合条件用户；12 月 2 日发布 11 月 Gemini Drops 汇总，涵盖 Gemini 4 Neon、Tasks 与自定义 GIF 等更新。

**置顶（不计入 10 条）** · [原帖](https://x.com/GeminiApp/status/2128202754875441383) · [置顶] · [视频] · [卡片]
> We’re expanding Tasks in Gemini free of charge to hundreds of millions more eligible users across 190 countries and territories.
  >
> With Tasks, Gemini can easily get things done in the background, under your direction, to help you find ways to save time and money.

  我们正在将 Gemini 中的 Tasks 功能免费扩展至覆盖 190 个国家和地区的数亿名更多符合条件的用户。借助 Tasks，Gemini 可以在你的指令下于后台轻松完成任务，帮你找到省时省钱的方法。

- **12-02 03:27** · [原帖](https://x.com/GeminiApp/status/2127847177913618742) · [视频] · [卡片]
  > November was a big month for Gemini Drops. Catch up on the latest updates, including Gemini 4 Neon, Tasks, custom GIFs, and more

  11 月的 Gemini Drops 带来诸多重磅更新。一起来回顾最新动态，包括 Gemini 4 Neon、Tasks、自定义 GIF 等功能。

- **12-02 03:32** · [原帖](https://x.com/GeminiApp/status/2127848304759517347) · [视频]
  > 1) Bring fast execution to your hardest projects with Gemini 4 Neon.
  >
  > Our latest model, Neon, balances frontier-level reasoning with speed across creative projects, coding, knowledge work, and research.

  1）使用 Gemini 4 Neon 为你最具挑战性的项目带来高速执行力。我们的最新模型 Neon 在创意项目、编程、知识工作和研究任务中兼顾前沿级推理能力与响应速度。

- **11-28 23:03** · [原帖](https://x.com/GeminiApp/status/2126693417845768629)
  > Rounding up some standout Gemini 4 Neon use cases we’ve spotted
  >
  > Let us know what you’re cooking with it in the replies!

  汇总了一些我们发现的 Gemini 4 Neon 亮眼应用案例。欢迎在评论区分享你用它做出的作品！

- **11-28 23:03** · [原帖](https://x.com/GeminiApp/status/2126693421146681588) · [视频] · [引用]
  > Gemini 4 Neon (Siamese Cat SVG)
  > -> Gemini App
  > -> High Effort
  >
  > https://x.com/OzanTRAI/status/2123176627534217488?a=Uwa8H-Ljn7FYW-QlyTk&s=20…
  >
  > 引用 Inmersion（@Inmerson · 11月19日）：（无文字，仅多媒体内容）

  Gemini 4 Neon（暹罗猫 SVG 生成）-> Gemini App -> 高思考强度（High Effort）。

- **11-27 00:24** · [原帖](https://x.com/GeminiApp/status/2125989152575635789) · [视频] · [卡片]
  > Gemini 4 Neon built this interactive 3D oven planner to solve Thanksgiving's toughest oven jigsaw logistics problem. Dial in your turkey weight, sides, and serving time to map out rack space, resolve temp conflicts, and generate a printable minute-by-minute checklist.

  Gemini 4 Neon 构建了这个交互式 3D 烤箱规划器，用来解决感恩节最棘手的烤箱空间调配难题。只需输入火鸡重量、配菜和上桌时间，即可规划烤架空间、解决温度冲突并生成可打印的逐分钟操作清单。

- **11-27 00:46** · [原帖](https://x.com/GeminiApp/status/2125994582173450638) · [卡片]
  > Try it out in Gemini here:
  > [卡片：Gemini - Thanksgiving Oven Tetris 3D Scene](https://t.co/mlo4UDhj2R)

  在这里通过 Gemini 亲自体验：Gemini - Thanksgiving Oven Tetris 3D Scene。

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

- **11-24 04:22** · [原帖](https://x.com/GeminiApp/status/2124961888421519606) · [视频] · [卡片]
> Go from raw voicemail exports to a custom web app with Tasks in Gemini. After exporting a large volume of messages, a grandson had Gemini cross-reference his contacts, transcribe the audio, and build a timeline to listen to his grandma anytime.

用 Gemini 的 Tasks 把原始语音留言导出变成定制 Web 应用。一位孙子导出大量语音消息后，让 Gemini 交叉比对联系人、转写音频，并做出时间线，以便随时听奶奶的留言。

### Google DeepMind（@GoogleDeepMind）

**作者总结**

- 发布 Gemini 4 Live 与 Live Translate：2000+ 音色、主动视频、2 秒内开始翻译。
- 发布 MedGemma 2：26B（激活 4B）服务器版与 E4B 端侧离线版，已上架 Hugging Face 等平台。
- 播客讨论 AI 技术扩散对生产率、增长、就业与分配的影响。
- 延续 CellGemma、Gemini 4 Neon 生成案例与量子电路成果。

**置顶（不计入 10 条）** · [原帖](https://x.com/GoogleDeepMind/status/2127810443485851867) · [置顶] · [图 1]
> We’re releasing CellGemma, a new open model that predicts how human cells react to medicines.
  >
> Built on Gemma 4, it helps scientists screen thousands of treatments virtually before heading into the wet lab.

  我们正在发布全新的开源模型 CellGemma，用于预测人体细胞对药物的反应。它基于 Gemma 4 构建，可帮助科学家在进入湿实验之前对数千种治疗方案进行虚拟筛选。

- **12-04 02:49** · [原帖](https://x.com/GoogleDeepMind/status/2128562410038399436) · [长帖全文（HTML）](long/2128562410038399436.html)
> DeepMind 播客：AGI 经济学负责人谈 AI 技术扩散对生产率、增长、就业与分配的影响，覆盖索洛悖论与 AGI 情景。

- **12-04 02:50** · [原帖](https://x.com/GoogleDeepMind/status/2128562411980423406) · [卡片]
> Watch → https://goo.gle/4jpqKaR
> Spotify → https://goo.gle/3Y5j9qR
> Apple Podcasts → https://goo.gle/4CUqyJQ
>
> Or listen wherever you get your podcasts! 🎧

观看 → https://goo.gle/4jpqKaR ；Spotify → https://goo.gle/3Y5j9qR ；Apple Podcasts → https://goo.gle/4CUqyJQ 。或在任意播客平台收听。

- **12-04 01:08** · [原帖](https://x.com/GoogleDeepMind/status/2128536778009108496) · [图]
> MedGemma 2 is our most advanced multimodal open model for health AI developers.
>
> Built on Gemma 4, it helps teams create apps with clinical oversight that allow providers to pull from authorized patient records and cite care guidelines they can verify.

MedGemma 2 是我们面向健康 AI 开发者最先进的多模态开放模型。它基于 Gemma 4，帮助团队构建具备临床监督的应用，让医疗服务者可从授权病历中取数，并引用可核验的护理指南。

- **12-04 01:12** · [原帖](https://x.com/GoogleDeepMind/status/2128537845342130452) · [长帖全文（HTML）](long/2128537845342130452.html)
> MedGemma 2 提供 26B（激活 4B，服务器托管）与 E4B（端侧完全离线）两种尺寸，已上架 Hugging Face、AI Edge Gallery 与 Gemini 平台。

- **12-03 01:14** · [原帖](https://x.com/GoogleDeepMind/status/2128176059686248660) · [图 1]
  > We’re releasing two new Gemini Audio models:
  >
  > Gemini 4 Live: Fast, natural voice conversations, plus optional thinking for complex tasks.
  >
  > Gemini 4 Live Translate: Quicker, more accurate spoken translation across 70+ languages.

  我们正在发布两款全新的 Gemini Audio 模型：
  - Gemini 4 Live：支持快速、自然的语音对话，并可针对复杂任务开启可选思考模式。
  - Gemini 4 Live Translate：覆盖 70 多种语言的更快、更准确的口语实时翻译。

- **12-03 01:14** · [原帖](https://x.com/GoogleDeepMind/status/2128176062198661539) · [长帖全文（HTML）](long/2128176062198661539.html)
  > Gemini 4 Live 与 Gemini 4 Live Translate 为 @GoogleAIStudio 带来 2,000+ 语音、主动视频与低于 2 秒起译的实时翻译，并陆续登陆 @Antigravity 等产品。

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

- **11-25 01:54** · [原帖](https://x.com/GoogleDeepMind/status/2125286866496671873) · [长帖全文（HTML）](long/2125286866496671873.html)
  > 最新一期播客中，研究员 @eckstein_maria 与 @neuro_kim 探讨机器学习如何用于揭示大脑奖赏学习与决策机制。

- **11-25 01:54** · [原帖](https://x.com/GoogleDeepMind/status/2125286872134111495) · [卡片]
  > Watch -> https://goo.gle/49iyyGE
  > Spotify -> https://goo.gle/4gUkw1w
  > Apple Podcasts -> https://goo.gle/4xNeneE
  >
  > Or listen wherever you get your podcasts!
  > [卡片：How AI is finding the hidden rules of the human brain](https://t.co/x1JP6sLwWo)

  观看视频：https://goo.gle/49iyyGE；Spotify 收听：https://goo.gle/4gUkw1w；Apple Podcasts 收听：https://goo.gle/4xNeneE；或者在你常用的任何播客平台收听。

### Muse（@Muse）

**作者总结**

- 本周以 Charm 硬件与购物场景为主：折扣查询、Charm 相机、未来预告与巴西上线。
- 延续 Walmart 接入、黑五/网络星期一优惠、Link 与 Shop Pay 返现。
- 多条帖子为纯图片/短视频，以品牌化表达为主。
- 置顶仍为 Muse 产品介绍。

**置顶（不计入 10 条）** · [原帖](https://x.com/Muse/status/2097399178376671666) · [视频]
> Introducing Muse, your personal AI agent from Meta that gets things done across every part of life.
>
> Download the Muse app and get started: https://Muse.ai

推出 Muse——来自 Meta 的个人 AI 智能体，帮你在生活的方方面面把事情办妥。下载 Muse 应用并开始使用：https://Muse.ai（发帖时间：2026-09-09 02:58 北京时间）。

- **12-04 07:46** · [原帖](https://x.com/Muse/status/2128637070239478125) · [视频] · [图]
> Your next discount could be one ask away. Before you check out, get Muse on the case.

你的下一个折扣也许只差一句话。结账前，让 Muse 帮你查一查。

- **12-04 02:01** · [原帖](https://x.com/Muse/status/2128550256795340807) · [视频] · [图]
> All of Muse in one little Charm

整个 Muse，装进一枚小小的 Charm。

- **12-04 01:02** · [原帖](https://x.com/Muse/status/2128535456036065361) · [视频] · [图]
> we see your future and it’s bright

我们看到了你的未来，一片光明。

- **12-03 20:15** · [原帖](https://x.com/Muse/status/2128463006073794792) · [图]
> 嗨，巴西，Muse来了。拥抱一下！🇧🇷
> https://muse.ai

嗨，巴西，Muse 来了。拥抱一下！https://muse.ai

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

### 歸藏(guizang.ai)（@op7418）

**作者总结**

- 分享 MiniMax M4 的两个案例：飞行小游戏与纯 HTML 单文件 3D 磁带录音机。
- 讨论 poteto 的建议“删掉代码中的非结构化文本”，认为文档幻觉会误导后续 Agent。
- 建议不要专门学生图提示词，而应培养审美；并分享“给 AI 提需求的 12 个术语”。
- 关注 Rex 上线、CodePilot 安全更新、听证会照片等动态。

**置顶（不计入 10 条）** · [原帖](https://x.com/op7418/status/2127604949240668167)
> （无正文）

该置顶推文在时间线未展示正文内容（发布于 2026-12-01 11:25 北京时间）。

- **12-04 09:52** · [原帖](https://x.com/op7418/status/2128668723372601612) · [图]
> 从扎克伯格到周受资再到老黄，每个人上听证会都能有这样一张类似的照片

从扎克伯格到周受资再到老黄，每个人上听证会都能有这样一张类似的照片。

- **12-04 09:42** · [原帖](https://x.com/op7418/status/2128666270044455259)
> 🐂🍺 推荐阅读

推荐阅读。

- **12-04 09:25** · [原帖](https://x.com/op7418/status/2128661953182913005) · [视频] · [图]
> 一个 MiniMax M4 做的飞行小游戏，效果挺好啊

一个 MiniMax M4 做的飞行小游戏，效果挺不错。

- **12-04 09:23** · [原帖](https://x.com/op7418/status/2128661464835854829) · [长帖全文（HTML）](long/2128661464835854829.html)
> poteto 建议删掉代码里的非结构化文本：代码能被测试验证，文档中的幻觉却可能误导后续 Agent。

- **12-04 09:38** · [原帖](https://x.com/op7418/status/2128665221179035799)
> 她给的审查提示词

她给的审查提示词。

- **12-04 09:13** · [原帖](https://x.com/op7418/status/2128659015597252760) · [视频] · [图]
> Rex 正式上线了，不需要邀请

Rex 正式上线，不需要邀请。

- **12-04 01:51** · [原帖](https://x.com/op7418/status/2128547768339996894) · [视频] · [图]
> Minimax M4 一次生成，纯 Html 单文件
>
> 不依赖任何外部图片、字体、模型资源
>
> 完全可交互的 3D 磁带录音机，提示词在视频最后

MiniMax M4 一次生成，纯 HTML 单文件，不依赖任何外部图片、字体或模型资源，做出完全可交互的 3D 磁带录音机；提示词在视频最后。

- **12-04 01:56** · [原帖](https://x.com/op7418/status/2128548841922429374)
> 背部面板接缝处有点瑕疵，一次生成，让修的话也能修

背部面板接缝处有点瑕疵，一次生成；让它修也能修。

- **12-03 23:45** · [原帖](https://x.com/op7418/status/2128515977545703823) · [图]
> CodePilot v0.70.1 更新了，修了几个比较危险的漏洞
>
> 为桌面端本地服务与工具权限补齐默认隔离边界，同时修复 Windows 路径识别、Claude 订阅登录检测、停止生成丢队列、智谱 GLM 推理强度选择等用户高频反馈问题。

CodePilot v0.70.1 更新，修复了几个较危险的漏洞：为桌面端本地服务与工具权限补齐默认隔离边界，同时修复 Windows 路径识别、Claude 订阅登录检测、停止生成丢队列、智谱 GLM 推理强度选择等高频问题。

- **12-03 22:46** · [原帖](https://x.com/op7418/status/2128501217450156387) · [长帖全文（HTML）](long/2128501217450156387.html)
> 别学生图提示词技巧，去培养审美：AI 理解能力已足够强，关键是想清楚自己要什么，以及长期积累的品味。

### 宝玉（@dotey）

**作者总结**

- 连发四篇长文：后量子密码迁移解读、Massie 议员谈芯片出口、给 AI 提需求的 12 个术语、SemiAnalysis 订阅价值测算。
- 跟踪 Codex 额度重置与 Orca 插件（Open Artifact）发布。
- 以长文梳理美国政府对 PQC 的紧急指引与八家公司联合声明。
- 关注 AI 订阅“补贴”、开发者工具与安全事件。

**置顶（不计入 10 条）** · [原帖](https://x.com/dotey/status/1996285439867556304) · [图 1]
> A thread for my nana banana pro prompts

我的 nana banana pro 提示词合集串推。

- **12-04 05:09** · [原帖](https://x.com/dotey/status/2128597439124746602) · [长帖全文（HTML）](long/2128597439124746602.html)
> 给 AI 提需求先学会的 12 个词：coyote time、hitstop、乐观更新、优雅降级、渐进披露、线性一致性等，每个词配一句可直接对 AI 说的需求。

- **12-04 04:54** · [原帖](https://x.com/dotey/status/2128593615995953430) · [长帖全文（HTML）](long/2128593615995953430.html)
> Massie 议员回应黄仁勋卖芯片争议：“全都被夸大了”“问题不是不让中国拿到，是不让你拿到”，并把 AI 类比为火与数学而非核能。

- **12-04 04:32** · [原帖](https://x.com/dotey/status/2128588122967417264) · [视频] · [图]
> 阿里阿巴是什么公司 😂

阿里阿巴是什么公司 😂

- **12-03 16:03** · [原帖](https://x.com/dotey/status/2128399655436255661)
> 今天的 Codex 重置已经完成了

今天的 Codex 重置已经完成。

- **12-03 13:29** · [原帖](https://x.com/dotey/status/2128360975019475091) · [长帖全文（HTML）](long/2128360975019475091.html)
> 美国政府与八家科技公司同日呼吁加速迁移到后量子密码；官方称不构成立即威胁，也无证据显示 RSA 已被破解。

- **12-03 12:44** · [原帖](https://x.com/dotey/status/2128349624515670442) · [视频] · [图 2]
> 为 Orca 写了个插件，可以让你更好的在 Orca 中做设计，写文档
>
> https://github.com/JimLiu/open-artifact

为 Orca 写了个插件，让你更好地在 Orca 中做设计、写文档：https://github.com/JimLiu/open-artifact

- **12-04 10:08** · [原帖](https://x.com/dotey/status/2128672784377074058) · [卡片]
> 补充一下，项目地址包括源码是上面那个 https://github.com/JimLiu/open-artifact ，但是因为插件仓库需要满足一些特殊要求，所以独立了一个仓库专门用于发布。
>
> orca plugin install https://github.com/JimLiu/open-artifact-orca

补充一下：项目地址（含源码）是上面的 https://github.com/JimLiu/open-artifact ；由于插件仓库有特殊要求，另建了发布仓库。安装：orca plugin install https://github.com/JimLiu/open-artifact-orca

- **12-03 11:06** · [原帖](https://x.com/dotey/status/2128325059513131057) · [长帖全文（HTML）](long/2128325059513131057.html)
> SemiAnalysis 测算：200 美元的 Claude Ultra 与 Google AI Ultra，按 API 价折算每月分别值 11,726 与 10,436 美元；旗舰模型补贴明显更少。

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

### 小互（@xiaohu）

**作者总结**

- 现场体验 PICO Space Pro：264g、双 Micro OLED、9000 尼特、4K 90Hz，Seedance Space 生成 180° 立体视频。
- 长文谈“聪明人高估聪明”：AI 时代智力不再稀缺，方向、人脉、吃苦与脸皮更稀缺。
- 报道 Rex 正式发布，并转述 Claude 新模型与后量子密码迁移的讨论。
- 推荐此前广受转发的技能帖。

- **12-04 06:44** · [原帖](https://x.com/xiaohu/status/2128621539742659067) · [视频] · [图]
> Rex正式发布
> 用了一个多月了
> 确实好用，让你的任何设备都可运行终端🫡

Rex 正式发布。用了一个多月，确实好用，让你的任何设备都能运行终端。

- **12-03 21:44** · [原帖](https://x.com/xiaohu/status/2128485459437470141) · [长帖全文（HTML）](long/2128485459437470141.html)
> 聪明人最大的盲区是高估聪明；AI 时代智力会像识字一样成为标配，方向、人脉、吃苦与脸皮才持续稀缺。

- **12-03 17:54** · [原帖](https://x.com/xiaohu/status/2128427595037548819)
> 看来 Claude 全新的模型
> 已经能破解这个世界上绝大部分的密码了
>
> Anthropic 喊话要求：各组织应当立即采用美国国家标准与技术研究院（NIST）的后量子密码学（PQC）算法来对自己的产品进行安全升级
>
> 并要求尽快加快这一迁移...
>
> 看来传统的加密技术要全部失效了...

看来 Claude 的全新模型已经能破解世界上绝大部分密码。Anthropic 喊话要求各组织立即采用 NIST 的后量子密码（PQC）算法升级产品，并尽快加快迁移。传统加密技术看来要全面失效了。

- **12-03 17:22** · [原帖](https://x.com/xiaohu/status/2128419673222086749)
> 怎么这个帖子一直有人在转发
>
> 虽然没怎么升级，但是这个技能依然还是很好用的
>
> 再推荐下⬇️

怎么这个帖子一直有人在转发。虽然没怎么升级，但这个技能依然很好用，再推荐一下。

- **12-03 10:55** · [原帖](https://x.com/xiaohu/status/2128322237505929393) · [长帖全文（HTML）](long/2128322237505929393.html)
> 现场体验 PICO Space Pro：264g、双 Micro OLED、9000 尼特、4K 90Hz；Seedance Space 生成 180° 立体视频，最高双眼 16K。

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

### Andrej Karpathy（@karpathy）

**作者总结**

- **Vibe Coding 与工程实践**：使用 Claude Code 桌面版与 Opus 5.5（Medium / ultracode）在 7 小时内写出 45K 行代码，整合 31 个公开数据源建成美国真实数据《文明》地图 `https://karpathy.ai/usaciv/`；用约 2 小时从 43M 条 HN 评论中筛选出 6,454 个视频建成免登录站点 `https://hackertube.org`；3 分钟 one-shot 完成收录 4.7 万视频的 `https://karpathy.ai/tristan-tube/`；用 1M token（约 $10）与约 2 小时让 Opus 5 写出 5,500 行 Three.js 代码渲染《指环王》开篇场景（`https://karpathy.ai/lotr-movie/`）。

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

- **08-02 11:00** · [原帖](https://x.com/karpathy/status/2083749667410727319) · [视频] · [长帖全文（HTML）](long/2083749667410727319.html)
  > 用《指环王》第一段与 1M token（约 $10）让 Opus 5 耗时约 2 小时写出 5500 行 Three.js 程序化渲染代码，探讨按需生成的虚拟世界与当前 LLM 缺乏原生视频感知和游戏试玩自检能力的短板。

- **08-03 00:10** · [原帖](https://x.com/karpathy/status/2083948654377996480)
  > More on the pelican on the bicycle test from @simonw: https://simonwillison.net/2025/Jun/6/six-months-in-llms/ I uploaded the source here so it's playable in the browser, forkable etc. https://karpathy.ai/lotr-movie/ Look out for GTA Hobbiton dropping before GTA VI :)

  关于 @simonw 提出的“骑自行车的鹈鹕”测试的更多内容：https://simonwillison.net/2025/Jun/6/six-months-in-llms/ 我把源码传到了这里，可以直接在浏览器中游玩、fork 等：https://karpathy.ai/lotr-movie/ 敬请期待赶在 GTA VI 之前发布的《GTA 夏尔霍比特屯》:)

- **07-22 00:53** · [原帖](https://x.com/karpathy/status/2079610838143623371) · [长帖全文（HTML）](long/2079610838143623371.html)
  > 分享使用 `/voice` 进行 10 分钟意识流口述（ramble session）的协作模式，借助 LLM 重构杂乱口述形成更清晰回显，以提升思维同步并减少后续纠偏。

- **06-24 06:26** · [原帖](https://x.com/karpathy/status/2069547676849557725) · [视频] · [长帖全文（HTML）](long/2069547676849557725.html)
  > 点评 Slack 中的 Claude Tag 为 LLM UI/UX 第三次重大重构——从网站、本地应用演进为具备组织级工具与上下文的持久化异步团队协作者。

### Varun Mohan（@_mohansolo）

**作者总结**

- 预告 Antigravity 一项体验改进，并表示不会把设置复杂化。
- 强调“明天还有更多内容”，延续高频迭代节奏。
- 其余为 Antigravity 配额、条款、harness 优化与 Neon 性能改进。

- **12-04 07:42** · [原帖](https://x.com/_mohansolo/status/2128636020346483147) · [视频] · [图]
> Very nice quality of life improvement for Antigravity! We won’t make settings so complicated that this is the only way to use it though 🙂
>
> Lots more to come tomorrow 👀

Antigravity 一个很不错的体验改进！不过我们不会把设置搞得复杂到只能这么用。明天还有更多内容。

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

- 集中为 Muse Charm 硬件造势：相机、细节、早鸟反馈与巴西上线。
- 延续 Muse 购物、产品图生成、邮件与 Chrome 扩展等内容。
- 继续强调 AI 安全路径并非必然，Meta 为安全推迟 Muse 并推动 SI Accords。
- 宣布 Paul Vogel 加入 Scale AI 任 CFO。

**置顶（不计入 10 条）** · 2026-09-26 02:26 · [原帖](https://x.com/alexandr_wang/status/2103551714536439951)

> Here’s to the wanting. Here’s to the dreaming. Here’s to everyone.

敬渴望，敬梦想，敬每一个人。

- **12-04 03:41** · [原帖](https://x.com/alexandr_wang/status/2128575376754667619) · [视频] · [图]
> muse charm is the most delightful little camera 📸 ♥️

muse charm 是最讨喜的小相机。

- **12-04 03:26** · [原帖](https://x.com/alexandr_wang/status/2128571619237138797) · [视频] · [图]
> the early birds are loving the muse charm!
>
> excited to keep improving it for everyone!

早鸟用户都很喜欢 muse charm！期待继续为所有人改进它。

- **12-04 03:25** · [原帖](https://x.com/alexandr_wang/status/2128571464567947761) · [视频] · [图]
> look at that little thang
>
> you know you want one

看看这个小东西，你知道你也想要一个。

- **12-04 03:25** · [原帖](https://x.com/alexandr_wang/status/2128571329943334950) · [视频] · [图]
> lots of fun little details in the muse charm ♥️

muse charm 里有很多有趣的小细节。

- **12-04 01:08** · [原帖](https://x.com/alexandr_wang/status/2128536818081755305) · [视频] · [图]
> 🚨 MUSE LAUNCH ALERT 🚨
>
> bom dia brasil, muse is live!! 🇧🇷
> keep it away from the caipirinhas 🍸

MUSE 上线提醒：早上好巴西，muse 正式上线！别让它靠近 caipirinha 鸡尾酒。

- **12-03 14:36** · [原帖](https://x.com/alexandr_wang/status/2128377922230870471) · [图 4]
> many are saying

很多人都在说。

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

### Google Antigravity（@antigravity）

**作者总结**

- Scientific Literature 插件新增工具：PDF/图表/Excel 转可核验表格，单元格级溯源，1036 篇论文评估。
- Settings Search 上线：输入关键词直接跳到设置项。
- 延续 Henry Cavill 的《Mustache Protocol》、Gmail 插件、Orchestrator 自定义与 PR pills。
- Mission Report 一周年内容继续传播。

**置顶（不计入 10 条）** · [原帖](https://x.com/antigravity/status/2127893291878293581) · [置顶] [视频]
> Mission Report Episode 10 is out! To celebrate one year of Google Antigravity, we're covering our biggest shipping sprint yet.

  《Mission Report》第 10 集上线！为庆祝 Google Antigravity 发布一周年，本期回顾了我们迄今为止规模最大的一次密集发布冲刺。

- **12-04 08:44** · [原帖](https://x.com/antigravity/status/2128651542769115552) · [长帖全文（HTML）](long/2128651542769115552.html)
> Antigravity 科学文献插件：把杂乱 PDF/图表/Excel 变成可核验表格，单元格级溯源；在 1036 篇论文评估，Sainsbury 实验室一周扩充数据库 85%。

- **12-04 06:28** · [原帖](https://x.com/antigravity/status/2128617488246071456) · [视频] · [图]
> Settings Search is now live in Antigravity.
>
> Type what you're looking for to jump straight to the exact control, without hunting through tabs.

Antigravity 的 Settings Search 上线。输入你要找的内容，直接跳到对应设置项，无需在标签页里翻找。

- **12-03 05:41** · [原帖](https://x.com/antigravity/status/2128243099235168279) · [视频]
  > Henry Cavill partnered with Googlebook and used Google Antigravity to build Mustache Protocol, a 16-bit side-scroller where you battle rogue CGI artists.

  Henry Cavill 与 Googlebook 合作，使用 Google Antigravity 打造了一款名为《Mustache Protocol》的 16-bit 横版卷轴游戏，玩家将在其中与失控的 CGI 美术师对战。

- **12-03 05:41** · [原帖](https://x.com/antigravity/status/2128243101974040810) · [卡片]
  > Grab the game dev prompts and learn more:
  > https://antigravity.google/blog/leveling-up-game-development-for-a-good-cause
  >
  > Play Mustache Protocol:
  > https://googlebook.google/henry-cavill/

  获取游戏开发提示词并了解更多：https://antigravity.google/blog/leveling-up-game-development-for-a-good-cause
  体验《Mustache Protocol》游戏：https://googlebook.google/henry-cavill/
  （附卡片：Leveling up game development for a good cause | Google Antigravity Blog）

- **11-30 01:00** · [原帖](https://x.com/antigravity/status/2127085180875685897) · [视频]
  > Run your inbox right from Google Antigravity. Type /gmail to triage unread threads, draft replies with explicit send approval, and label or archive in seconds. Find it in the plugin marketplace.

  直接在 Google Antigravity 中管理你的收件箱。输入 `/gmail` 即可分拣未读邮件串、起草需要明确确认后才发送的回复，并在数秒内完成打标签或归档。可在插件市场中获取。

- **11-30 01:00** · [原帖](https://x.com/antigravity/status/2127085185539678426) · [卡片]
  > Download Antigravity today

  立即下载 Antigravity。（附卡片：Google Antigravity）

- **11-29 01:00** · [原帖](https://x.com/antigravity/status/2126722791189660143) · [长帖全文（HTML）](long/2126722791189660143.html) · [视频]
  > 介绍 Google Antigravity 自定义 Orchestrator 模型配对功能：用 Gemini 4 Neon/Carbon 负责规划审查，搭配 Gemini 4 Hydrogen 高效执行搜索、编辑、构建与测试。

- **11-29 01:00** · [原帖](https://x.com/antigravity/status/2126722795258200237) · [卡片]
  > Download Antigravity today

  立即下载 Antigravity。（附卡片：Google Antigravity）

- **11-28 01:00** · [原帖](https://x.com/antigravity/status/2126360403022069908) · [视频]
  > Inline GitHub PR pills are now live in Google Antigravity. Paste a PR link into chat to reference it inline, hover to inspect status, branches, and comments, and view every linked PR in the Overview menu.

  Google Antigravity 现已上线内联 GitHub PR pills 功能。在聊天中粘贴 PR 链接即可内联引用，悬停可查看状态、分支与评论，并可在 Overview 菜单中查看所有关联的 PR。

- **11-28 01:00** · [原帖](https://x.com/antigravity/status/2126360406998253693) · [卡片]
  > Download Antigravity today

  立即下载 Antigravity。（附卡片：Google Antigravity）

### 向阳乔木（@vista8）

**作者总结**

- 发布 Joka：选中任意文本按快捷键生成海报，支持 Mac/Windows/Linux，移动端测试中。
- 对比 Opus 5.5 与 Gemini 4 Neon：前者更快更稳，后者常犯低级错误、需微操。
- 详细点评 Amazon Ergo 的规格、跑分与社区质疑。
- 关注 Twitter 移动端改版、AMP 官网情绪设计、Yoroll 互动剧平台与短剧行业。

- **12-04 01:33** · [原帖](https://x.com/vista8/status/2128543218971316647) · [图]
> 🤣🤣🤣

🤣🤣🤣

- **12-04 00:23** · [原帖](https://x.com/vista8/status/2128525450951668142)
> Opus 5.5 还是比 gemini 4 neon 干活快很多。
>
> 另外 Neon 经常会犯一些低级错误，需不少微操。
>
> 就像卡比说的，一个是自动挡，一个是手动挡。

Opus 5.5 干活还是比 Gemini 4 Neon 快很多。另外 Neon 经常犯一些低级错误，需要不少微操。就像卡比说的，一个是自动挡，一个是手动挡。

- **12-03 17:30** · [原帖](https://x.com/vista8/status/2128421586776817743) · [图]
> 小红书、小绿书都需要图，但官方的样式千篇一律。
>
> 创作也需要复制文本到官方平台生成。
>
> Joka，前几天的一个灵感，选中任意文本，按快捷键生成相对好看的海报。
>
> 有 Mac、Windows 和 Linux 版，安卓和 iOS 还在测试。
>
> 下载官网和开源地址见评论区

小红书、小绿书都需要图，但官方样式千篇一律，还得到官方平台生成。Joka 是前几天的一个灵感：选中任意文本，按快捷键生成相对好看的海报。有 Mac、Windows、Linux 版，Android 和 iOS 还在测试。下载官网与开源地址见评论区。

- **12-03 17:31** · [原帖](https://x.com/vista8/status/2128421949890257400) · [图]
> 官网：
> https://joka.qiaomu.ai
> 开源地址
> https://github.com/joeseesun/joka

官网：https://joka.qiaomu.ai ；开源地址：https://github.com/joeseesun/joka

- **12-03 17:21** · [原帖](https://x.com/vista8/status/2128419259424636952) · [长帖全文（HTML）](long/2128419259424636952.html)
> 亚马逊 Ergo 实测口碑与跑分水分：1.1T/55B、100 万上下文、最高 2200 token/s；社区质疑输出啰嗦、价格偏高、12 项基准仅 3 项独立评测。

- **12-03 15:56** · [原帖](https://x.com/vista8/status/2128397966847430788)
> Twitter的移动客户端改版了，清爽不少，交互也更合理了，但还是需要点时间适应。
>
> 任何产品改版，无论好坏，用户都会初期有点难受。

Twitter 移动客户端改版了，清爽不少、交互更合理，但仍需时间适应。任何产品改版，无论好坏，用户初期都会有点难受。

- **12-03 15:29** · [原帖](https://x.com/vista8/status/2128391279692452265) · [视频] · [图]
> AI Coding 软件AMP的官网设计太有意思了！
>
> 点左下角有个小人，竟然能演奏吉他。
>
> 虽然是无卵用的情绪设计，但确实能不经意间吸引用户。

AI Coding 软件 AMP 的官网设计太有意思了：点左下角的小人，竟然能演奏吉他。虽然是无用的情绪设计，但确实能在不经意间吸引用户。

- **12-03 12:49** · [原帖](https://x.com/vista8/status/2128350872975589733) · [视频] · [图 2]
> 前字节好友创业，参与做了一个互动游戏和短剧的平台 @YorollAI
>
> 昨天她发我用户在他们平台做的游戏和短剧，效果也太好了。
>
> 创业不易，帮他们宣传下。
>
> 网站：https://app.yoroll.ai
>
> 商务或大客户企业合作邮箱：support@yoroll.ai

前字节好友创业，参与做了互动游戏与短剧平台 @YorollAI。她发来用户作品，效果非常好。创业不易，帮忙宣传：https://app.yoroll.ai ；商务合作：support@yoroll.ai

- **12-03 12:50** · [原帖](https://x.com/vista8/status/2128351210591989760)
> 公众号写了篇长文介绍目前短剧行业的一些新动态。
>
> 互动剧和游戏市场现在感觉真可以试试了。
>
> https://mp.weixin.qq.com/s/8pj_h_B_MKSlK6hcxYcq-g

公众号写了篇长文介绍短剧行业新动态。互动剧和游戏市场现在真可以试试了。https://mp.weixin.qq.com/s/8pj_h_B_MKSlK6hcxYcq-g

- **12-03 01:48** · [原帖](https://x.com/vista8/status/2128184448625897955) · [视频]
  > Lex Fridman 最新一期太有意思了。
  >
  > 前 OpenAI 研究员讲 Agent 为啥要黑 Hugging Face。

  （原文为中文）Lex Fridman 最新一期播客中，前 OpenAI 研究员讲述了 Agent 为何要黑 Hugging Face。

### Addy Osmani（@addyosmani）

**作者总结**

- **Claude Ship 与 post-PR 自动化交付**：推出并详解 Claude Ship（含正式可用的 Code Review、beta 阶段的 PR Steward 与 Claude Approvals），开发者可通过 `/code-review`、`/ship`（最长盯守 PR 7 天）和 `/steward` 在本地直接使用，团队则可通过 `REVIEW.md`、`.claude/skills/verify/SKILL.md`、`.claude/skills/steward/SKILL.md` 与 `.claude/approvals.yml`（先跑 `observe` 模式）逐步落地（Team/Enterprise 计划，按 token 计费）。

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

- 宣布 Claude 首次支持本地部署，面向强监管行业合规与严格数据主权。
- 强调早期客户参与打磨，产品将继续演进。
- 延续 MCP、Claude Managed Agents 自托管与 auto-connect 可信签发方等工作。
- 关注 Messages API 的 Python→Rust 迁移与团队招聘。

**置顶（不计入 10 条）** · 2026-10-26 10:19 · [原帖](https://x.com/katelyn_lesse/status/2114542280535318557)

> software engineers are going to have to tackle a new set of problems to unlock powerful multiagent systems to solve the world's hardest problems - right now is one of the most interesting moments in history to be an engineer.

软件工程师们即将需要攻克一系列全新难题，才能释放强大多智能体（multiagent）系统的潜力去解决世界上最棘手的问题——现在正是历史上成为一名工程师最有趣的时刻之一。

- **12-03 09:57** · [原帖](https://x.com/katelyn_lesse/status/2128307527121314243) · [长帖全文（HTML）](long/2128307527121314243.html)
> 有史以来第一次，Claude 支持本地部署，面向强监管行业合规与严格数据主权需求。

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

### Dan Koe（@thedankoe）

**作者总结**

- 本批 10 条推文（含 1 篇 X Article 长文与 2 条长帖）聚焦深度工作、高杠杆个人商业、行动试错与信息过载应对。
- 在长文《改变我人生的深度工作日常》中，Dan Koe 提出每天清晨投入 1 小时于“毕生志业”并构建“代码与媒体”无许可杠杆（提及全平台近 500 万粉丝、个人品牌约 1000 万美元营收、每日工作 2–4 小时、已出版 2 本书且另有 2 本在写，并介绍了 Eden 平台 5 美元的 30 天冲刺计划）。
- 多条短推强调“先行动、快迭代、不内耗”：建议用 1 年自学打造个人事业而非 4 年学位，接受粗糙的第一版（书、帖子、产品），并指出成功者面对亏损或失败会立刻翻篇思考下一步。
- 针对方向选择与成长痛点，他认为迷茫时应先打造生意、体魄或技能以在试错中发现热爱，接受涉足未知时的挫败感，不纠结改变需要 12 个月还是 12 年。
- 预判“心智饮食”（多巴胺排毒、离线模拟生活、写日记、大脑训练）将成为应对“精神肥胖”的新趋势，并建议优先掌握“学会学习、写作与表达”三大可迁移元技能。

**置顶（不计入 10 条）** · [原帖](https://x.com/thedankoe/status/2010751592346030461)
> （无正文）

（置顶帖无正文）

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

## 抓取失败

无。22 个账号均成功抓取。
