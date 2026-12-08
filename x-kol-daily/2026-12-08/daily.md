# X KOL 日报 · 2026-12-08

> 抓取范围：每位作者最近 10 条推文 · 覆盖 22 个账号 · 共 220 条（置顶另注）

## 全局总结

今天最重的一条是安全：Cognition 发布 Devin Red Teaming，用 Agent 集群模拟未认证、已认证和内部攻击者，每个漏洞都有视频复现并直接映射到代码文件，还为防御方提供 1 亿美元以上免费扫描，号称对部分客户 0 误报。Command Code 则把子 Agent 做成可后台并行、可跟踪状态与 token 的工作流，并免费开放 SubQ Savant 1.4。Muse 从软件走到硬件，发布钥匙扣设备 Charm，同时登陆欧盟 27 国、瑞士和 CarPlay。中文圈继续消化模型能力：小互实测 MiniMax-M4 能自主搭建 15 文件、3500+ 行工程，歸藏介绍 MiniMax MFlashKV 把 KV Cache 下沉到 SSD、成本降 160 倍，宝玉则连发长文讨论 UXR、设计模式与 MCP/Skill/Artifacts 的分工。

- 安全 Agent：Devin Red Teaming 上线，模拟攻击、视频证明、自动开 PR 修复，0 误报与 1 亿美元免费扫描。
- Agent 工作流：Command Code 子 Agent 支持 Ctrl+B 后台并行、↓ 跟踪状态/耗时/token、完成后自动恢复。
- 模型与硬件：SubQ Savant 1.4 免费；Muse Charm 钥匙扣设备发布，Muse 登陆欧盟/瑞士/CarPlay。
- 中文长文：宝玉谈 UXR 收缩、设计模式在 AI 时代的有害性、MCP/Skill/Artifacts 分工与“先跑起来”。
- 模型实测：小互测 MiniMax-M4 的审美与工程落地；歸藏介绍 MFlashKV；向阳乔木给出 Qwen4 本地部署组合。
- 工程方法：Addy Osmani 提醒保持批判性思维；Dan Koe 建议每天留 30 分钟学习。

## 账号动态

### Cognition（@cognition）

**作者总结**

- 推出 Devin Red Teaming：Agent 集群模拟攻击、证明漏洞并开 PR 修复。
- 六步流程：授权目标、绘制攻击面、Agentic MapReduce 并行狩猎、视频证明、按根因修复、持续监控。
- Devin Security 为防御方提供 1 亿美元以上免费扫描。
- 延续 SWE-2.1、Devin 云与 Android 应用等更新。

**置顶（不计入 10 条）** · [原帖](https://x.com/cognition/status/2128555235354292489) · [图]
> Cognition has raised over $3 billion at a $78 billion valuation, led by Founders Fund, General Catalyst, Lightspeed, Khosla Ventures, and Avenir.
>
> Since September, daily merged Devin PRs are up 95% and our run-rate has grown from $900M to over $1.4B.

Cognition 以 780 亿美元估值完成超过 30 亿美元融资，由 Founders Fund、General Catalyst、Lightspeed、Khosla Ventures 和 Avenir 领投。自 9 月以来，每日合并的 Devin PR 增长 95%，年化收入从 9 亿美元增长到超过 14 亿美元。

- **12-08 00:49** · [原帖](https://x.com/cognition/status/2129981625538576856) · [图 2]
> Introducing Devin Red Teaming: an agent swarm that simulates attacks on your running apps, proves every vulnerability, and opens PRs to fix them.
>
> Available today in Devin Security – with $100M+ in free scans for defenders.
>
> So you can only be in the news when you want to be.

推出 Devin Red Teaming：一个 Agent 集群，可模拟对你运行中应用的攻击，证明每个漏洞，并开 PR 修复。今天在 Devin Security 上线，为防御方提供 1 亿美元以上的免费扫描——让你只在自己想上新闻时上新闻。

- **12-08 00:49** · [原帖](https://x.com/cognition/status/2129981630974480859) · [视频] · [长帖全文（HTML）](long/2129981630974480859.html)
> Devin Red Teaming 六步：授权目标、绘制攻击面、Agentic MapReduce 并行狩猎、视频证明漏洞、按根因修复、持续监控。

- **12-05 05:28** · [原帖](https://x.com/cognition/status/2128964649962156146) · [长帖全文（HTML）](long/2128964649962156146.html)
> Devin 推出 Security Bot：自动聚类安全发现、生成排序修复计划，在 Slack 提醒负责人并跟进到合并，还会记住团队反馈。

- **12-05 05:28** · [原帖](https://x.com/cognition/status/2128964651811487771)
> Learn more and get started with the Security Bot, live today in Devin Security:

了解并开始使用 Security Bot，今天已在 Devin Security 上线。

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

### Devin Developers（@devindevelopers）

**作者总结**

- Devin Red Teaming 正式上线，对部分客户报告 0 误报。
- 支持对线上应用模拟攻击、验证发现并合并修复。
- 与 Cognition 同步发布，强调“发现、证明、修复”。
- 延续 Devin 云、/cloud-setup 与 Android 应用。

**置顶（不计入 10 条）** · [原帖](https://x.com/devindevelopers/status/2128894325475918218) · [视频] · [长帖全文（HTML）](long/2128894325475918218.html)
> Devin 推出 XBOX 开发插件：自动配置 CLI/Visual Studio/GDK，构建、启动、测试手柄输入，并协助 ID@XBOX 申请与预告片剪辑，最高 6.5 万美元额度。

- **12-08 01:23** · [原帖](https://x.com/devindevelopers/status/2129990236922892387) · [图]
> Devin Red Teaming is live today. It's the first security product that has reported 0 false positives to some customers.
>
> Simulate attacks against your live apps, verify findings, and merge fixes.
>
> Learn more: https://devin.ai/blog/red-teaming

Devin Red Teaming 今天上线。它是首个对部分客户报告 0 误报的安全产品。可对线上应用模拟攻击、验证发现并合并修复。

- **12-05 11:29** · [原帖](https://x.com/devindevelopers/status/2129055548788117924) · [视频] · [长帖全文（HTML）](long/2129055548788117924.html)
> Devin 推出 /cloud-setup：一条命令把本地 Skills、规则、subagents、MCP、插件、密钥、环境变量与 Memory 搬到云端，并支持从 Claude Code、Codex、Copilot 等导入。

- **12-05 04:07** · [原帖](https://x.com/devindevelopers/status/2128944330710692334)
> Devin Bots are built to own outcomes: give it a goal, and your Bot continuously builds, tests, and runs code with a swarm of agents to accomplish your outcome.
>
> Check out one example – how @wyanrr on the @getserval team hillclimbed browser agent task completion with Devin Bots:

Devin Bots 为“对结果负责”而设计：给它一个目标，Bot 就会用一组 agent 持续构建、测试并运行代码，直到达成结果。看看 @getserval 团队的 @wyanrr 如何用 Devin Bots 提升浏览器 agent 的任务完成率。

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

### OpenCode（@opencode）

**作者总结**

- OpenCode Go 推出 Step5 用量促销：10 美元得 60 美元额度，为期两周。
- 延续 SubQ Savant 1.4 免费与 Tinsel Alpha 供给。
- 继续补充长上下文与多模态模型选择。
- 旧置顶 OpenCode 移动端仍在时间线。

**置顶（不计入 10 条）** · [原帖](https://x.com/opencode/status/2129350779769348567) · [视频]
> mr deepseeks

mr deepseeks（配视频）

- **12-08 00:02** · [原帖](https://x.com/opencode/status/2129969714910884194)
> $10 for $60 of Step5 usage on OpenCode Go for the next two weeks

未来两周，在 OpenCode Go 上花 10 美元可得 60 美元的 Step5 用量。

- **12-07 02:53** · [原帖](https://x.com/opencode/status/2129650503659483168)
> SubQ Savant 1.4 is now available in OpenCode
>
> 4M Context
> Multi-modal
> No training on data
>
> Free for the next few days

SubQ Savant 1.4 已上线 OpenCode：400 万上下文、多模态、不用用户数据训练，未来几天免费。

- **12-05 11:53** · [原帖](https://x.com/opencode/status/2129061559817076877)
> Tinsel Alpha is free for the next few days
>
> - 1M Context
> - Multi-modal
> - No training on data
>
> A small model for high-volume coding and tool-use tasks. Available in limited regions.

Tinsel Alpha 未来几天免费：100 万上下文、多模态、不用用户数据训练。面向高并发编码与工具调用任务，限部分地区可用。

- **12-04 00:10** · [原帖](https://x.com/opencode/status/2128522211523019208)
> MiniMax M4 is now available in OpenCode Go
>
> 2.74T/66B · 1M context · Multi-modal

MiniMax M4 已上线 OpenCode Go：2.74T 总参数/66B 激活、100 万上下文、多模态。

- **12-03 19:51** · [原帖](https://x.com/opencode/status/2128457066042073206)
> GLM 5.4 is now available in OpenCode Go

GLM 5.4 已上线 OpenCode Go。

- **12-01 03:23** · [原帖](https://x.com/opencode/status/2127483593572139374) · [视频]
> O P E N C O D E
> I P H O N E
> A N D R O I D

OpenCode 登陆 iPhone 与 Android。

- **12-01 03:24** · [原帖](https://x.com/opencode/status/2127483961354097057) · [卡片]
> （无正文，附卡片）

（无正文，附卡片）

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

### Command Code（@CommandCodeAI）

**作者总结**

- 子 Agent 大幅升级：Ctrl+B 后台并行、按 ↓ 跟踪状态/耗时/token/轮次、完成后自动恢复。
- SubQ Savant 1.4 免费开放：400 万上下文、多模态。
- 上周汇总：Tinsel Alpha、MiniMax-M4、GLM-5.4、Amazon Ergo、Beam 1.0 Contributor、Flint 1.1、Step 5、MOAT 折扣等。
- Tinsel Alpha 免费但地区受限；延续 GOAT 计划与模型折扣。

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

- **12-08 06:15** · [原帖](https://x.com/CommandCodeAI/status/2130063765387563129) · [视频] · [图]
> We've shipped major improvements to sub-agents in Command Code.
>
> - 𝚌𝚝𝚛𝚕 + 𝙱 to run sub-agents in parallel in background
> - Press ↓ to track live status, time, tokens, and turns
> - Auto-resume with results upon completion
>
> We'd love you try it!

Command Code 的子 Agent 大幅升级：Ctrl+B 可后台并行运行子 Agent；按 ↓ 跟踪实时状态、耗时、token 与轮次；完成后自动恢复并带回结果。欢迎试用。

- **12-07 15:37** · [原帖](https://x.com/CommandCodeAI/status/2129842659992977504)
> SubQ Savant 1.4 is now FREE in Command Code.
>
> - 4M token context
> - Multimodal (text, image)
> - Long context reasoning
>
> Available for all plans + MOAT members.

SubQ Savant 1.4 在 Command Code 中免费：400 万 token 上下文、多模态（文本/图像）、长上下文推理，所有套餐与 MOAT 会员可用。

- **12-07 12:03** · [原帖](https://x.com/CommandCodeAI/status/2129788873949794761) · [长帖全文（HTML）](long/2129788873949794761.html)
> 上周更新汇总：Tinsel Alpha、MiniMax-M4、GLM-5.4、SubQ Savant 1.4、Amazon Ergo、Beam 1.0 Contributor、Flint 1.1、Step 5、MOAT 折扣、DeepSeek V4.1 Flash 促销等。

- **12-07 12:03** · [原帖](https://x.com/CommandCodeAI/status/2129788875350622446)
> Tinsel Alpha is now live and free in Command Code.
>
> - 1M token context
> - Multimodal support
> - Good at code edits & tool calls
>
> Available for all plans but region limited.

Tinsel Alpha 在 Command Code 上线并免费：100 万 token 上下文、多模态、擅长代码编辑与工具调用；所有套餐可用，但有地区限制。

- **12-07 05:05** · [原帖](https://x.com/CommandCodeAI/status/2129683637813539298)
> V5 还是 V4.2

V5 还是 V4.2？

- **12-06 10:04** · [原帖](https://x.com/CommandCodeAI/status/2129396441714237945)
> MOAT members getting more cheaper tokens.
>
> $5/mo gives you access to wholesale price.
>
> Three new model discounts are now live:
> - GLM-5.4: 25% off
> - Amazon Ergo: 10% off
> - Inkling 2 Small: 40% off
>
> 🗿

MOAT 会员获得更便宜的 token：每月 5 美元即可使用批发价。三个新模型折扣上线：GLM-5.4 75 折、Amazon Ergo 9 折、Inkling 2 Small 6 折。

- **12-06 10:04** · [原帖](https://x.com/CommandCodeAI/status/2129396442913730598) · [卡片]
> Join today and become a MOAT member!

今天加入，成为 MOAT 会员！

- **12-05 23:09** · [原帖](https://x.com/CommandCodeAI/status/2129231752799695162)
> Tinsel Alpha is now live and free in Command Code.
>
> - 1M token context
> - Multimodal support
> - Good at code edits & tool calls
>
> Available for all plans but region limited.

Tinsel Alpha 已上线 Command Code 并免费：100 万 token 上下文、多模态，擅长代码编辑与工具调用。所有计划可用，但限部分地区。

- **12-05 10:15** · [原帖](https://x.com/CommandCodeAI/status/2129036883749732859)
> Flint 1.1 is now FREE in Command Code.
>
> - 1000 requests/day
> - 262K token context window
> - 39.8B total, 2.5B active params
>
> Available for all plans + MOAT members.

Flint 1.1 在 Command Code 免费：每天 1000 次请求、26.2 万 token 上下文、398 亿总参数/25 亿激活。所有计划与 MOAT 会员可用。

- **12-05 00:24** · [原帖](https://x.com/CommandCodeAI/status/2128888163498360845)
> GLM-5.4 now 25% off for all MOAT members.

GLM-5.4 面向所有 MOAT 会员 75 折。

### Anthropic（@AnthropicAI）

**作者总结**

- 与 OpenAI 发布联合声明，披露在主流加密算法中发现底层数学弱点；不影响后量子标准，对公众无现实威胁。
- 两家把后量子迁移期限提前到 2027 年上半年。
- 声明未公开具体算法与方法，称已向美国政府报告并协调披露。
- 延续预训练 loss 讨论与格密码、Siren 等研究。

- **12-06 01:21** · [原帖](https://x.com/AnthropicAI/status/2129264898932899987) · [卡片]
> Joint statement from Anthropic and OpenAI on recent advances in cryptography

Anthropic 与 OpenAI 关于近期密码学进展的联合声明。

- **12-05 03:21** · [原帖](https://x.com/AnthropicAI/status/2128932614069444731) · [图]
> OpenAI’s @merettm recently shared the pretraining loss trend for their models. Now our Chief Science Officer, Jared Kaplan, is sharing ours.
>
> Jared also discusses the advantages and drawbacks of loss as a measure for pacing the frontier:
> https://anthropic.com/research/measuring-capabilities-pacing-frontier

OpenAI 的 @merettm 最近分享了其模型的预训练 loss 趋势；现在我们的首席科学官 Jared Kaplan 分享我们的。Jared 也讨论了用 loss 衡量前沿进展的优点与局限：https://anthropic.com/research/measuring-capabilities-pacing-frontier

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

### ClaudeDevs（@ClaudeDevs）

**作者总结**

- Claude Code 桌面端多项小改进：Claude 可起草 CLAUDE.md，并可在应用内编辑 memory 与 settings.json。
- 设置 /goal 后会显示未达成原因；可在 subagent 运行时发消息引导。
- Cmd/Ctrl+Shift+J 可跳到下一个需要你的会话。
- 延续 Terraform provider、Bedrock Managed Agents 与日本黑客松内容。

- **12-05 03:29** · [原帖](https://x.com/ClaudeDevs/status/2128934718662172914) · [视频] · [图]
> We've shipped many small improvements to the Claude Code desktop app lately! Here's what's new.
>
> First, Claude can now draft your CLAUDE.md for you, and you can edit it right in the app, along with memory and settings.json. On paid plans, for local folders.

Claude Code 桌面端最近上线了许多小改进。首先，Claude 可以为你起草 CLAUDE.md，并可在应用内直接编辑它、memory 与 settings.json。付费计划的本地文件夹可用。

- **12-05 03:29** · [原帖](https://x.com/ClaudeDevs/status/2128934720297992587) · [视频] · [图]
> If you set a /goal, there's now a card that tells you why it isn't met yet. You can also message a subagent while it's running to steer it. Both are on paid plans in local sessions.
>
> Press Cmd+Shift+J (Ctrl+Shift+J on Windows) to jump to the next session that needs you.

设置 /goal 后，现在会有卡片告诉你为何目标尚未达成；还可以在 subagent 运行时发消息引导它。两者均面向付费计划的本地会话。按 Cmd+Shift+J（Windows 为 Ctrl+Shift+J）跳到下一个需要你的会话。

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

- 置顶更新为 Gemini 4 Neon 向 Google AI Pro/Ultra 订阅用户开放。
- 覆盖移动端、桌面端与网页，强调前沿推理与快速响应。
- 补充任务管理与可用范围的支持文档。
- 时间线其余为 Gemini 4 Neon、个性化图像与 Agent 模板等旧帖。

**置顶（不计入 10 条）** · [原帖](https://x.com/GeminiApp/status/2123168704662012079) · [视频] · [卡片]
> Starting today, Gemini 4 Neon is available to Google AI Pro and Ultra subscribers on mobile, desktop, and web.
>
> This new model excels at work that requires frontier-level reasoning and fast responses. 🧵

从今天起，Gemini 4 Neon 向 Google AI Pro 和 Ultra 订阅用户开放，覆盖移动端、桌面端和网页。这个新模型擅长需要前沿推理和快速响应的工作。

- **Tasks 免费扩容与功能月报**：12 月 3 日宣布将 Gemini 中的后台自动化功能 Tasks 免费扩展至 190 个国家和地区的数亿名符合条件用户；12 月 2 日发布 11 月 Gemini Drops 汇总，涵盖 Gemini 4 Neon、Tasks 与自定义 GIF 等更新。

- **12-03 03:00** · [原帖](https://x.com/GeminiApp/status/2128202754875441383) · [视频] · [卡片]
> We’re expanding Tasks in Gemini free of charge to hundreds of millions more eligible users across 190 countries and territories.
>
> With Tasks, Gemini can easily get things done in the background, under your direction, to help you find ways to save time and money.

我们正在将 Gemini 的 Tasks 功能免费扩展至 190 个国家和地区的数亿名更多符合条件的用户。借助 Tasks，Gemini 可以在你的指令下于后台完成任务，帮你省时省钱。

- **12-03 03:01** · [原帖](https://x.com/GeminiApp/status/2128202877047046287)
> Give it a try today and let us know how you’re using it in the replies.
>
> For more info on how to manage your tasks in Gemini and availability: https://support.google.com/gemini/answer/17094507

今天就试试，并在回复里告诉我们你是怎么用的。关于在 Gemini 中管理任务及可用范围的更多信息见支持文档。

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

### Google DeepMind（@GoogleDeepMind）

**作者总结**

- 公布 NeurIPS 2026 日程：Shane Legg 介绍 DeepMind Institute，基因组学、天气与机器人团队分享。
- 延续 Gemini 4 Live / Live Translate 与 MedGemma 2 的发布。
- 播客讨论 AI 技术扩散对生产率、增长、就业与分配的影响。
- 持续展示 CellGemma、量子电路与 Gemini 4 Neon 生成案例。

**置顶（不计入 10 条）** · [原帖](https://x.com/GoogleDeepMind/status/2127810443485851867) · [置顶] · [图 1]
> We’re releasing CellGemma, a new open model that predicts how human cells react to medicines.
  >
> Built on Gemma 4, it helps scientists screen thousands of treatments virtually before heading into the wet lab.

  我们正在发布全新的开源模型 CellGemma，用于预测人体细胞对药物的反应。它基于 Gemma 4 构建，可帮助科学家在进入湿实验之前对数千种治疗方案进行虚拟筛选。

- **12-05 04:27** · [原帖](https://x.com/GoogleDeepMind/status/2128949248779833491) · [视频] · [长帖全文（HTML）](long/2128949248779833491.html)
> Google DeepMind 在 NeurIPS 2026 的日程：Shane Legg 介绍 DeepMind Institute，基因组学、天气、机器人团队分享。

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

### Muse（@Muse）

**作者总结**

- 推出 Muse Charm：首款为个人 AI Agent 打造的钥匙扣设备，已在 meta.com 发售。
- Muse 登陆欧盟 27 国与瑞士，并上线 CarPlay 语音对话。
- 强调“钥匙扣上多点个性，待办清单少点负担”。
- 延续 Charm 的趣味宣传与猫相关视频。

**置顶（不计入 10 条）** · [原帖](https://x.com/Muse/status/2097399178376671666) · [视频]
> Introducing Muse, your personal AI agent from Meta that gets things done across every part of life.
>
> Download the Muse app and get started: https://Muse.ai

推出 Muse——来自 Meta 的个人 AI 智能体，帮你在生活的方方面面把事情办妥。下载 Muse 应用并开始使用：https://Muse.ai（发帖时间：2026-09-09 02:58 北京时间）。

- **12-08 03:00** · [原帖](https://x.com/Muse/status/2130014485817516528) · [视频] · [图]
> giving this a purrfect 10

给这个打满分 10 分。

- **12-08 01:59** · [原帖](https://x.com/Muse/status/2129999261874246006) · [视频] · [图]
> Keep your hands at 10 and 2 and let Muse handle the to-do. Now on CarPlay.

双手放在 10 点和 2 点方向，让 Muse 处理待办。现已登陆 CarPlay。

- **12-08 01:05** · [原帖](https://x.com/Muse/status/2129985640980746473) · [图]
> Arriving with Swiss precision.
> https://Muse.ai is here, Switzerland 🇨🇭

以瑞士精度抵达。Muse.ai 已登陆瑞士。

- **12-08 00:06** · [原帖](https://x.com/Muse/status/2129970816309739941) · [视频] · [图 5]
> Meet Charm. The most delightful way to use your Muse. More personality on your keychain. Less on your to-do list. Now available on https://meta.com

认识 Charm：使用 Muse 最愉快的方式。钥匙扣上多一点个性，待办清单上少一点负担。现已在 meta.com 发售。

- **12-07 23:04** · [原帖](https://x.com/Muse/status/2129955245694365777) · [视频] · [图]
> Introducing Muse Charm, the first device made for Muse, your personal AI agent.
>
> This changes everything. Including boot returns.
>
> Now available on https://meta.com

推出 Muse Charm——首款为个人 AI Agent Muse 打造的设备。这会改变一切，包括开机回报。现已在 meta.com 发售。

- **12-07 22:06** · [原帖](https://x.com/Muse/status/2129940740986098044) · [视频] · [图]
> 27 countries, 1 new agent.
>
> Muse is now available in the EU 🇪🇺
> https://muse.ai

27 个国家，1 个新 Agent。Muse 现已在欧盟上线。

- **12-05 05:58** · [原帖](https://x.com/Muse/status/2128972110894612590) · [图]
> Another week with a little more Charm. Let's catch you up 🧵

又一周，多一点 Charm。带你回顾一下。

- **12-05 05:58** · [原帖](https://x.com/Muse/status/2128972111225983178) · [视频] · [图]
> are you charmed yet?

你被 Charm 迷住了吗？

- **12-05 04:54** · [原帖](https://x.com/Muse/status/2128956124288127413) · [视频] · [图]
> is it cold in here or is it just me

这里有点冷，还是只有我感觉？

- **12-05 03:01** · [原帖](https://x.com/Muse/status/2128927567436734789) · [视频] · [图]
> Holiday shopping with Muse 🎁
>
> From gift ideas to price comparison, Muse can help ↓

用 Muse 做节日购物：从礼物灵感到比价，Muse 都能帮。

### 歸藏(guizang.ai)（@op7418）

**作者总结**

- 即梦上线阿里 HappyWan 视频模型。
- 介绍 MiniMax MFlashKV：KV Cache 从 HBM 下沉到 SSD，成本降 160 倍，国产方案降 99.4%，已适配昇腾 950DT。
- 用 Rex 的方法做 Codepilot 界面循环动画，并给出完整提示词。
- 延续个人网站、GEO 与 Fable 游戏等讨论。

**置顶（不计入 10 条）** · [原帖](https://x.com/op7418/status/2127604949240668167)
> （无正文）

该置顶推文在时间线未展示正文内容（发布于 2026-12-01 11:25 北京时间）。

- **12-08 00:28** · [原帖](https://x.com/op7418/status/2129976238332875052) · [图]
> 啊？即梦居然上线了阿里的 HappyWan 视频模型

啊？即梦居然上线了阿里的 HappyWan 视频模型。

- **12-08 00:21** · [原帖](https://x.com/op7418/status/2129974520618561947) · [图] · [长帖全文（HTML）](long/2129974520618561947.html)
> MiniMax MFlashKV 把 KV Cache 从 HBM 搬到 SSD，存储成本降 160 倍，国产 SSD 方案降 99.4%，生成速度不降，已适配昇腾 950DT。

- **12-08 00:21** · [原帖](https://x.com/op7418/status/2129974598976541098) · [卡片]
> 项目地址：

项目地址。

- **12-07 11:19** · [原帖](https://x.com/op7418/status/2129777767105618183) · [视频] · [图]
> 根据 Rex 产品动画演示做了一下 Codepilot 的界面演示动画
>
> 这种无限循环的，看着像拍摄的，而且有非常漂亮的虚焦效果的动画，还是挺好看的
>
> 总结了一个提示词，可以给你的产品做一下
>
> 方法来自 Rex 设计师 @almonk

根据 Rex 的产品动画演示，做了一个 Codepilot 界面演示动画。这种无限循环、看起来像实拍、带漂亮虚焦效果的动画挺好看。作者总结了提示词，可以给自己的产品做，方法来自 Rex 设计师 @almonk。

- **12-07 11:19** · [原帖](https://x.com/op7418/status/2129777851583070332) · [长帖全文（HTML）](long/2129777851583070332.html)
> 产品界面循环短片完整提示词：HTML twin + 逐帧截图 + WebGL 离线合成，12 秒循环、3–5 拍、单强调色、焦点跟随动作。

- **12-06 21:25** · [原帖](https://x.com/op7418/status/2129567914357588388) · [图]
> 外面还在下 老大了

外面还在下，老大了。

- **12-06 19:00** · [原帖](https://x.com/op7418/status/2129531486084927702) · [图]
> dhh 居然在给 玄戒 o3 芯片的小米 9Pro 平板做 Omarchy 的适配

DHH 居然在给搭载玄戒 O3 芯片的小米 9 Pro 平板做 Omarchy 适配。

- **12-06 15:10** · [原帖](https://x.com/op7418/status/2129473465493471252)
> 终于找时间重新做了一下自己的个人网站
> https://guizang.ai
>
> 主要用到的模型是 Fable 5.2、Google Neon 和 Opus 5.5，做素材用到了 即梦 CLI 和 Tripo CLI
>
> 信息和数据来自我的个人 Agent 记忆项目

终于找时间重做了个人网站 https://guizang.ai 。主要用 Fable 5.2、Google Neon 和 Opus 5.5，素材用即梦 CLI 与 Tripo CLI，信息与数据来自个人 Agent 记忆项目。

- **12-06 15:11** · [原帖](https://x.com/op7418/status/2129473871145582916)
> 我们最近在博客里反复聊到，个人网站是一个非常好的、能帮助 Agent 了解你并且非常适合去做 GEO 的东西。
>
> 而且你可以借此定义你在 AI 模型和 Agent 里的形象以及真实信息。
>
> 如果你的内容只停留在封闭平台里，未来其实很容易被模型幻觉或者其他的 GEO 曲解，从而造成一些问题

个人网站非常适合帮助 Agent 了解你，也适合做 GEO；你可以借此定义自己在 AI 模型和 Agent 中的形象与真实信息。如果内容只停留在封闭平台，未来很容易被模型幻觉或其他 GEO 曲解，造成问题。

- **12-06 12:06** · [原帖](https://x.com/op7418/status/2129427338484166963) · [视频] · [图]
> fable 做游戏真的厉害，这是一个用 fable 做的类银河城的平台跳跃游戏
>
> 跳跃动作 还有这个场景 我觉得都已经非常好了该有的系统都有
>
> 希望谷歌下个模型在这块能强点，或者可能下一个 Opus 模型就能达到类似的水平了

Fable 做游戏真的厉害：这是一个用 Fable 做的类银河城平台跳跃游戏，跳跃动作与场景都已经很好，该有的系统都有。希望谷歌下个模型在这块更强，或下一个 Opus 模型能达到类似水平。

### 宝玉（@dotey）

**作者总结**

- 长文分析 UXR：岗位不会消失，但招得更少、要得更资深；AI 降低试错成本与调研工具压缩人手。
- 认为 AI 时代大部分设计模式不重要甚至有害，系统边界与测试闭环比局部模式更重要。
- 梳理 MCP（工具标准）、Skill（专业技能）、Artifacts（所见即所得与人机协作）的分工，主张作品本地优先。
- 再谈“先跑起来，再跑对，再跑快”：反对过早优化，优化要度量驱动。

**置顶（不计入 10 条）** · [原帖](https://x.com/dotey/status/1996285439867556304) · [图 1]
> A thread for my nana banana pro prompts

我的 nana banana pro 提示词合集串推。

- **12-08 06:49** · [原帖](https://x.com/dotey/status/2130072345351987495) · [图 2] · [长帖全文（HTML）](long/2130072345351987495.html)
> UXR 岗位不会消失，只是公司招得更少、要的人更资深；AI 降低试错成本与调研工具压缩人手。

- **12-08 06:53** · [原帖](https://x.com/dotey/status/2130073315322581010)
> Jenny Wen 说 UXR 的推文

Jenny Wen 谈 UXR 的推文。

- **12-08 02:42** · [原帖](https://x.com/dotey/status/2130010175675179317) · [长帖全文（HTML）](long/2130010175675179317.html)
> AI 时代大部分设计模式不重要甚至有害：先有场景再有模式，抽象层过多会拖慢 Agent，系统边界与测试闭环比局部模式更重要。

- **12-07 23:34** · [原帖](https://x.com/dotey/status/2129962742786277793) · [视频] · [图 2] · [长帖全文（HTML）](long/2129962742786277793.html)
> MCP 统一工具调用，Skill 补专业领域技能，Artifacts 解决所见即所得编辑与人机协作；作品应 Agent 友好、本地优先。

- **12-07 23:46** · [原帖](https://x.com/dotey/status/2129965825423806904) · [长帖全文（HTML）](long/2129965825423806904.html)
> 再谈“先跑起来，再跑对，再跑快”：反对的是过早优化；先跑通为建立反馈 Loop；优化要度量驱动；AI 重构前提是懂架构。

- **12-07 00:29** · [原帖](https://x.com/dotey/status/2129614288151290064)
> 软件工程里面有两句名言我一直谨记：
>
> 1. "Premature optimization is the root of all evil."--Donald Knuth
> “过早优化是万恶之源”
>
> 2. "Make it work, make it right, make it fast." -- Kent Beck
> “先跑起来，然后让它跑对，再跑快”
>
> AI 时代也适用的。

软件工程里有两句名言一直谨记：1）Donald Knuth 的“过早优化是万恶之源”；2）Kent Beck 的“先跑起来，再跑对，再跑快”。AI 时代同样适用。

- **12-06 08:02** · [原帖](https://x.com/dotey/status/2129365734069329958) · [图] · [长帖全文（HTML）](long/2129365734069329958.html)
> 长文拆解 Anthropic 与 OpenAI 联合声明：AI 在当前加密算法中发现底层数学弱点，不影响后量子标准、无现实威胁，两家把迁移期限提前到 2027 上半年。

- **12-06 06:06** · [原帖](https://x.com/dotey/status/2129336736497139807)
> Gemini 又重置了👍

Gemini 又重置额度了。

- **12-06 05:31** · [原帖](https://x.com/dotey/status/2129327785533444505) · [视频] · [图 2] · [长帖全文（HTML）](long/2129327785533444505.html)
> Anthropic 的 AI 原生 SDLC：把计划、设计、构建、测试、部署、维护接成一个自动运转的环，Skill 承载规则、Hooks 强制验证，人负责方向/验收/把关。

- **12-05 16:35** · [原帖](https://x.com/dotey/status/2129132435556241641)
> 快手被老系统拖累了，要去为 AI 解决大量本不该存在的问题

快手被老系统拖累了，要去为 AI 解决大量本不该存在的问题。

### 小互（@xiaohu）

**作者总结**

- GPT Astra 6.3 开始灰度，预测 Opus 5.6 将至。
- MiniMax-M4 实测：审美与工程落地大幅提升，可自主搭建 15 文件、3500+ 行工程；速度慢、消耗大。
- 展示纯网页代码实时渲染的泳池橡皮鸭效果。
- 后悔买 MacBook 16 Pro，建议用 Mac Studio + Mac mini；并转述 Sam Altman 的“奇点前夜”与 AI 上限观点。

- **12-07 22:49** · [原帖](https://x.com/xiaohu/status/2129951520087232544) · [视频] · [图]
> GPT Astra 6.3开始灰度了
>
> 那么意味着Opus 5.6要来了
> 😎

GPT Astra 6.3 开始灰度了，那么意味着 Opus 5.6 要来了。

- **12-07 22:05** · [原帖](https://x.com/xiaohu/status/2129940435175190997) · [视频] · [长帖全文（HTML）](long/2129940435175190997.html)
> MiniMax-M4 实测：审美与工程落地能力大幅提升，可自主搭建 15 文件、3500+ 行工程；缺点是速度慢、消耗大。

- **12-07 22:05** · [原帖](https://x.com/xiaohu/status/2129940451692273941) · [视频] · [图]
> 午后泳池小鸭子：几只不同颜色的橡皮鸭在水波中各自错开节奏起伏漂流，每只鸭子周围都有真实的涟漪，水底有随波晃动的光斑，甚至连鸭子浸入水下部分因折射产生的颜色变淡都精准模拟了出来。
>
> 这种原本需要专业动画团队渲染的效果，它直接用纯网页代码实时算了出来。

午后泳池小鸭子：几只不同颜色的橡皮鸭在水波中各自错开节奏起伏漂流，每只周围都有真实涟漪，水底有随波晃动的光斑，连鸭子浸入水下部分因折射产生的颜色变淡都精准模拟。这种原本需要专业动画团队渲染的效果，它用纯网页代码实时算了出来。

- **12-07 17:34** · [原帖](https://x.com/xiaohu/status/2129872159195730309)
> 后悔买 MacBook 16 Pro
> 48G  M5 Max 触摸屏了
>
> 4 万多应该买个 Mac Studio，我现在大部分服务都跑在了 24G 的 Mac mini上
>
> MacBook 几乎变成了一个可移动显示器了😂
>
> 你们不要走我的弯路🤪

后悔买 MacBook 16 Pro 48G M5 Max 触摸屏了。4 万多应该买个 Mac Studio，现在大部分服务都跑在 24G 的 Mac mini 上，MacBook 几乎变成可移动显示器了。你们不要走我的弯路。

- **12-07 13:15** · [原帖](https://x.com/xiaohu/status/2129807041187422507) · [图]
> Sam Altman：
>
> 我们已站在奇点前夜
> AI 应该设一条「不能比人聪明太多」的共同上限
>
>
> https://xiaohu.ai

Sam Altman：我们已站在奇点前夜；AI 应该设一条“不能比人聪明太多”的共同上限。

- **12-06 20:02** · [原帖](https://x.com/xiaohu/status/2129546966757757047) · [图] · [长帖全文（HTML）](long/2129546966757757047.html)
> 已开发出通过打电话操控电脑与所有 Agent 的系统：具备屏幕视觉、可操作多个 App、紧急时主动呼叫，产物回传手机确认。

- **12-06 20:14** · [原帖](https://x.com/xiaohu/status/2129549995837931867) · [图]
> 😌

（配图）

- **12-06 15:19** · [原帖](https://x.com/xiaohu/status/2129475742211928469) · [图]
> 麻烦你们推荐博主的时候
> 认真点
> 好吗
>
> 😩

麻烦你们推荐博主的时候认真点，好吗。

- **12-06 10:25** · [原帖](https://x.com/xiaohu/status/2129401925938684333) · [视频] · [长帖全文（HTML）](long/2129401925938684333.html)
> OpenAI 研究员 Vie McCoy 离职做“人类与 AI 共同进化”项目；小互认为人机融合才是终局，人类可能只是硅基生命的启动代码。

- **12-05 21:57** · [原帖](https://x.com/xiaohu/status/2129213557707554976)
> 做了纯净版的 𝕏
>
> 也许有人喜欢，虽然很全了
> 但是还会继续补充
>
> https://xiaohu.ai/x/

做了一个纯净版 X，也许有人喜欢；虽然已经比较全，但还会继续补充：https://xiaohu.ai/x/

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

- 对信息流里的“软件工厂”概念表示困惑。
- 主张少谈概念，专注做出好东西。
- 延续 Antigravity 上下文/配额可视化与远程 Agent 更新。
- 继续关注开发者体验与透明度。

- **12-07 11:30** · [原帖](https://x.com/_mohansolo/status/2129780604824854696)
> My feed is filled with people talking about software factories. I have no clue what that is.
>
> Let's all just build great things 🙂

我的信息流里全是讨论“软件工厂”的人，我完全不知道那是什么。大家还是一起做出好东西吧。

- **12-07 04:16** · [原帖](https://x.com/_mohansolo/status/2129671417801441444) · [图]
> Small but highly requested feature - you can now go to settings and enable visualizing context window usage and quota in Antigravity!
>
> Larger context window doesn't mean better quality and can purely increase quota usage but we wanted to increase transparency in the app.

一个很小但呼声很高的功能：现在可以在设置中开启 Antigravity 的上下文窗口用量与配额可视化。更大的上下文不代表更高质量，也可能增加配额消耗，我们只是想让应用更透明。

- **12-06 06:05** · [原帖](https://x.com/_mohansolo/status/2129336314948681895)
> Antigravity is growing quickly, just hit 5 million weekly active users 🚀
>
> Resetting Gemini quota for everyone!
>
> Once again, thank you all for being users and keep the feedback coming, lots more to come!

Antigravity 增长很快，周活刚达到 500 万。为所有人重置 Gemini 配额！再次感谢所有用户，继续反馈，接下来还有更多。

- **12-05 09:11** · [原帖](https://x.com/_mohansolo/status/2129020812846125450) · [图]
> Large Antigravity release for the weekend. We’ve closed the gap between local agents and remote agents.
>
> Remote agents now have browser use, scheduled actions, /swarm, and much more!
>
> Go build something awesome this weekend with remote agents 🚀

周末 Antigravity 大版本：我们缩小了本地 agent 与远程 agent 的差距。远程 agent 现在支持浏览器使用、定时动作、/swarm 等更多能力！这个周末用远程 agent 做点厉害的东西吧。

- **12-05 08:31** · [原帖](https://x.com/_mohansolo/status/2129010838014943402)
> Neon and Antigravity 📈
>
> Very grateful to our new users who have come on this journey with us ❤️

Neon 与 Antigravity 在增长。非常感谢一路同行的新用户。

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

### Kevin Hou（@kevinhou22）

**作者总结**

- Antigravity 配额可视化上线。
- 延续远程 Agent 升级：/swarm 后可合上笔记本。
- 继续推广更丰富的模型列表与 Auto 模式改进。
- 关注开发者体验与透明度。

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

- **12-07 07:14** · [原帖](https://x.com/kevinhou22/status/2129716094382608864) · [视频] · [图]
> quota visualization now available in antigravity!

Antigravity 现在提供配额可视化。

- **12-05 09:23** · [原帖](https://x.com/kevinhou22/status/2129023844640035194) · [视频] · [图]
> Antigravity remote just got a huge upgrade ☁️
>
> Yes, you can now /swarm and shut that laptop lid

Antigravity 远程刚迎来大升级：现在可以跑 /swarm，然后合上笔记本盖子。

- **12-04 16:19** · [原帖](https://x.com/kevinhou22/status/2128766099240227161) · [图]
> sometimes it’s the little things 🤌
>
> love being able to provide a vibrant list of models in antigravity

有时候就是这些小细节。很喜欢能在 Antigravity 里提供丰富的模型列表。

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

### Alexandr Wang（@alexandr_wang）

**作者总结**

- 连续发布 Muse 上线提醒：欧盟、瑞士、Muse Charm、CarPlay。
- 强调 CarPlay 语音聊天与 Charm 的掌心体验。
- 用“EU 👀”预告欧洲上线。
- 延续 Muse 产品发布节奏与个人动态。

**置顶（不计入 10 条）** · 2026-09-26 02:26 · [原帖](https://x.com/alexandr_wang/status/2103551714536439951)

> Here’s to the wanting. Here’s to the dreaming. Here’s to everyone.

敬渴望，敬梦想，敬每一个人。

- **12-08 01:53** · [原帖](https://x.com/alexandr_wang/status/2129997830320509378) · [视频] · [图]
> 🚨 MUSE FEATURE ALERT!!! 🚨
>
> muse in carplay is live now. chat with muse voice on the go, just drive safe!!!

MUSE 功能提醒：Muse 已登陆 CarPlay。路上可以用语音和 Muse 聊天，注意安全驾驶。

- **12-08 01:52** · [原帖](https://x.com/alexandr_wang/status/2129997501201879448) · [视频] · [图]
> 🚨 MUSE CHARM ALERT 🚨
>
> now available on https://meta.com! check out the little sensation taking over people's palms!

MUSE CHARM 提醒：现已在 meta.com 发售！来看看这个席卷大家掌心的小玩意。

- **12-08 01:51** · [原帖](https://x.com/alexandr_wang/status/2129997283093798983) · [图]
> 🚨 MUSE LAUNCH ALERT 🚨
>
> switzerland is a go! maybe just don’t use muse WHILE you’re skiing… 🇨🇭

MUSE 上线提醒：瑞士开通了！不过滑雪时最好别用 Muse。

- **12-08 01:50** · [原帖](https://x.com/alexandr_wang/status/2129997081553371267) · [视频] · [图]
> 🚨 MUSE LAUNCH ALERT 🚨
>
> eu friends, your muse is officially here!!
> go say hi 🇪🇺

MUSE 上线提醒：欧盟的朋友们，你们的 Muse 正式来了！去打个招呼吧。

- **12-07 17:01** · [原帖](https://x.com/alexandr_wang/status/2129863766187930091)
> EU 👀

欧盟 👀

- **12-06 04:33** · [原帖](https://x.com/alexandr_wang/status/2129313212281839701) · [视频] · [图 3]
> the reception to the muse charm has been spectacular!!
>
> obviously this is a first device and there’s a lot to improve, but really excited to see everyone liking it!

muse charm 的反响非常热烈！这显然是第一代设备，还有很多要改进，但看到大家喜欢真的很兴奋。

- **12-05 01:08** · [原帖](https://x.com/alexandr_wang/status/2128899141518623106) · [图 2]
> you have got to be kidding me…

你是在跟我开玩笑吧……

- **12-05 00:32** · [原帖](https://x.com/alexandr_wang/status/2128890294150300148) · [视频] · [图]
> “all press is good press, alex”
>
> the press:

“所有报道都是好报道，Alex。”
媒体报道：（配图）

- **12-04 03:41** · [原帖](https://x.com/alexandr_wang/status/2128575376754667619) · [视频] · [图]
> muse charm is the most delightful little camera 📸 ♥️

muse charm 是最讨喜的小相机。

- **12-04 03:26** · [原帖](https://x.com/alexandr_wang/status/2128571619237138797) · [视频] · [图]
> the early birds are loving the muse charm!
>
> excited to keep improving it for everyone!

早鸟用户都很喜欢 muse charm！期待继续为所有人改进它。

### Google Antigravity（@antigravity）

**作者总结**

- 上线冬季主题（Winter theme unlocked）。
- 延续远程 Agent 大版本：终端、Git、插件、浏览器、自定义 Skill、定时自动化与 /swarm。
- 科学文献插件、Settings Search 与 Mustache Protocol 继续传播。
- 强调本地与远程体验一致。

**置顶（不计入 10 条）** · [原帖](https://x.com/antigravity/status/2127893291878293581) · [置顶] [视频]
> Mission Report Episode 10 is out! To celebrate one year of Google Antigravity, we're covering our biggest shipping sprint yet.

  《Mission Report》第 10 集上线！为庆祝 Google Antigravity 发布一周年，本期回顾了我们迄今为止规模最大的一次密集发布冲刺。

- **12-06 02:00** · [原帖](https://x.com/antigravity/status/2129274607651692890) · [视频] · [图]
> Winter theme unlocked

冬季主题解锁。

- **12-05 09:03** · [原帖](https://x.com/antigravity/status/2129018695574077667) · [长帖全文（HTML）](long/2129018695574077667.html)
> Antigravity 远程 Agent 大版本：终端、Git 集成、setup script、80+ 插件、自带凭证、浏览器使用、自定义 Skill、定时自动化与 /swarm。

- **12-05 09:03** · [原帖](https://x.com/antigravity/status/2129018728604135872) · [视频] · [图]
> Terminal: Drop straight into an interactive shell inside your running cloud sandbox to run commands, inspect files, and check dev servers right alongside the agent.

Terminal：直接进入运行中的云沙箱，在交互式 shell 里运行命令、查看文件，并在 agent 旁边检查开发服务器。

- **12-05 04:30** · [原帖](https://x.com/antigravity/status/2128950191965266342) · [视频] · [图]
> With Chrome DevTools for agents and Modern Web Guidance in Antigravity, your agent can trace your live site in Chrome, diagnose real bottlenecks, optimize your code, and re-test until all Core Web Vitals pass.

借助 Antigravity 中的 Chrome DevTools for agents 与 Modern Web Guidance，agent 可以在 Chrome 中追踪线上站点、诊断真实瓶颈、优化代码，并反复测试直到所有 Core Web Vitals 通过。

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

### 向阳乔木（@vista8）

**作者总结**

- 称赞 MyGo 框架开发编译效率高。
- Joka 画布工具将支持 Mermaid、Emoji、图形与图文混排。
- 用阿里新模型生成视频，并给“省凳”做宣传片。
- 测出 Qwen4-35B-A3B 的本地组合 Splash 1.7.7 + UD-Q4_K_M + DFlash2，并给出一键部署提示词。

- **12-08 01:57** · [原帖](https://x.com/vista8/status/2129998756758405268) · [视频] · [图]
> 牛逼，最近越来越喜欢 MyGo 这个框架，开发编译效率太高了。

厉害，最近越来越喜欢 MyGo 这个框架，开发编译效率太高了。

- **12-08 01:01** · [原帖](https://x.com/vista8/status/2129984676110741775) · [图]
> 最近开发的画布工具 Joka，即将得到史诗级增强。
>
> 除了美化边框，还支持插入 Mermaid 图表、Emoji、各种图形、图文混排等。
>
> 选中任意文字、图片，按快捷键就到画布上，任意组合。

最近开发的画布工具 Joka 即将获得史诗级增强：除美化边框外，还支持插入 Mermaid 图表、Emoji、各种图形、图文混排；选中任意文字或图片，按快捷键就到画布上，任意组合。

- **12-07 17:37** · [原帖](https://x.com/vista8/status/2129872930733748275) · [视频] · [图]
> 参考生成提示词没写好，秦红缨前半段在练武耍帅，最后才开始杀敌...
>
> 本应该用红缨枪的，复刻含亮老师的视频换成三把剑。

参考生成的提示词没写好，秦红缨前半段在练武耍帅，最后才开始杀敌……本来应该用红缨枪，复刻含亮老师的视频却换成了三把剑。

- **12-07 17:30** · [原帖](https://x.com/vista8/status/2129871080806662307) · [视频] · [图]
> 前段时间在深圳办 GEO 大会，大排档常能看到一种红色凳子，当地朋友介绍说这是广东省的“省凳”。
>
> 从淘宝找到一个常见品牌商品，没想到历史还挺悠久，1961 年就有了。
>
> 虽然看起来这凳子跟深圳的繁华格格不入，但这就是深圳发展速度的象征之一。
>
> 给它生成个宣传片，让它也变得高级一点。

前段时间在深圳办 GEO 大会，大排档常能看到一种红色凳子，当地朋友说这是广东省的“省凳”。从淘宝找到常见品牌商品，没想到 1961 年就有了。虽然看起来跟深圳的繁华格格不入，但这也是深圳发展速度的象征之一。给它生成个宣传片，让它也高级一点。

- **12-07 16:14** · [原帖](https://x.com/vista8/status/2129852097843859869) · [视频] · [图]
> 都在用阿里新模型玩视频生成，我也试试。
>
> 有竞争是好事儿啊，百花齐放。

都在用阿里新模型玩视频生成，我也试试。有竞争是好事，百花齐放。

- **12-07 10:18** · [原帖](https://x.com/vista8/status/2129762449935192224) · [图] · [长帖全文（HTML）](long/2129762449935192224.html)
> 测了多种引擎后，最匹配的 Qwen4-35B-A3B 组合是 Splash 1.7.7 + UD-Q4_K_M + DFlash2，并给出一键部署提示词。

- **12-07 07:27** · [原帖](https://x.com/vista8/status/2129719382154867012) · [图 2]
> 现在开发 Mac App 会习惯性加上 CLI 。
>
> 这样任意 Agent 都能调用，不用打开软件，方便跟各种 Workflow 打通。
>
> 例如我说
> “用 Rockshot cli 截图 Antigravity 的操作使用，加上美化边框”
>
> 自动截图标注，适合做教程。

现在开发 Mac App 会习惯性加上 CLI，这样任意 Agent 都能调用、无需打开软件，方便与各种 Workflow 打通。例如“用 Rockshot CLI 截图 Antigravity 的操作，加上美化边框”，就能自动截图标注，适合做教程。

- **12-07 07:27** · [原帖](https://x.com/vista8/status/2129719510638919714) · [卡片]
> Cleanshot X 平替截图工具 Rockshot 下载：

CleanShot X 平替截图工具 Rockshot 下载。

- **12-06 22:12** · [原帖](https://x.com/vista8/status/2129579696610595117) · [图]
> 刚换笔记本两个月，2T 硬盘就满了。
>
> 大家没有骗人，用 Rust 开发编译实在太吓人了。
>
> 开发 Capwise 的文件夹竟然占了 600G ...
>
> Subcast 占了 100G...
>
> 以后打算都换成 Mygo 框架开发。

刚换笔记本两个月，2T 硬盘就满了。用 Rust 开发编译实在太吓人：Capwise 文件夹占了 600G，Subcast 占了 100G。以后打算都换成 Mygo 框架开发。

- **12-06 21:54** · [原帖](https://x.com/vista8/status/2129575217475584046) · [图]
> 一周前让 Gemini 开发的选文本生成图片的小工具：墨卡
>
> 写完后来了灵感，改造成 Mac 客户端 Joka 和 iOS 应用。
>
> 有些朋友不喜欢安装软件，那可以试试 Chrome 版。

一周前让 Gemini 开发的“选中文本生成图片”小工具墨卡，后来改造成 Mac 客户端 Joka 和 iOS 应用；不喜欢安装软件可以试 Chrome 版。

### Addy Osmani（@addyosmani）

**作者总结**

- 强调形成自己的观点，并给思考留空间。
- 提醒观点来源包括 Agent，别沉迷他人强观点的舒适。
- 呼吁保持批判性思维。
- 延续 Agent Hooks、Chrome 新特性与工程效率内容。

**置顶（不计入 10 条）** · [原帖](https://x.com/addyosmani/status/2114604912520921136)
> （无正文）

- **12-07 15:27** · [原帖](https://x.com/addyosmani/status/2129840104697135426)
> It's healthy to form your own opinions.
>
> Make space for it. Opinions come from many places today, including agents. It's easy to become addicted to the comfort of others strong opinions and allergic to the friction of actual thought.
>
> Don't forget to apply critical thinking.

形成自己的观点是健康的，要给它留空间。今天的观点来自很多地方，包括 Agent。人很容易沉迷于他人强烈观点带来的舒适，而对真正思考的摩擦过敏。别忘了运用批判性思维。

- **12-05 15:04** · [原帖](https://x.com/addyosmani/status/2129109534765703570) · [视频] · [图]
> https://claude.com/changelog is our new home for updates across Claude, Claude Code & the Claude Platform! Bookmark it.

https://claude.com/changelog 是 Claude、Claude Code 与 Claude Platform 更新的新主页，建议收藏。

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

- 认为持续学习让生活更好：头脑更敏锐、想法更多、更容易发现机会。
- 建议每天留出不可动摇的 30 分钟专门学习。
- 延续“恐惧平庸胜过害怕出丑”等成长主题。
- 关注写作、创造者经济与自我提升。

**置顶（不计入 10 条）** · [原帖](https://x.com/thedankoe/status/2010751592346030461)
> （无正文）

（置顶帖无正文）

- **12-08 03:03** · [原帖](https://x.com/thedankoe/status/2130015396832940334)
> My life is simply better when I'm learning something new like a skill, a difficult subject, or a random interest. My mind feels sharp. I have more ideas. I notice more opportunities. I think everyone should attempt to set aside a non-negotiable 30 minutes dedicated to learning.

当我在学新东西——一项技能、一个难学科目或随便一个兴趣——生活就是更好。头脑更敏锐，想法更多，也更能注意到机会。我认为每个人都应该留出不可动摇的 30 分钟专门学习。

- **12-05 01:58** · [原帖](https://x.com/thedankoe/status/2128911886167023722)
> It sounds so simple it seems stupid, but you have to do something new if you want to grow. You can't just repeat the same day every day for the rest of your life and expect good to come of it. You need to take on more than you can handle and become the person who can handle it.

听起来简单到有点蠢，但想成长就必须做点新的事。你不能余生每天都重复同一天，却期待好事发生。你需要承担超出自己能力的事，然后成为能承担它的人。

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

## 抓取失败

无。22 个账号均成功抓取。
