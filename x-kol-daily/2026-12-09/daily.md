# X KOL 日报 · 2026-12-09

> 抓取范围：每位作者最近 10 条推文 · 覆盖 22 个账号 · 共 220 条（置顶另注）

## 全局总结

今天几乎被 Nano Banana 3 刷屏：Google 发布这款“最精准”的图像模型，主打单物体编辑、3–6 层拆分、透明背景、精确色号与字体，Gemini App 免费开放，API 价格不变并新增 8K；Antigravity、Muse、Gemini 多端同步接入。围绕它，宝玉连发三篇长文，分别拆解发布细节、SAM 对比与 Gemini Decisions API 的批量决策玩法。Agent 基础设施同样热闹：Anthropic 与 OpenAI 等推动 WAG 开放标准，让每个 Agent 用自己的短期身份访问系统；Command Code 免费上线 Crux-Alpha；Muse Ember 1.1 以更高效率把长上下文成本打下来。中文圈还有生数开源 Vidu S3 实时数字人、阿里 HappyWan 45 秒直出，以及向阳乔木整理的 Instinct/Devin CEO 访谈。

- 图像模型：Nano Banana 3 发布，单物体编辑、拆图层、透明背景、8K；Gemini/Antigravity/Muse 同步接入。
- Agent 身份：Anthropic 与 OpenAI 等推出 WAG 开放标准，每个 Agent 使用独立短期凭证。
- 模型供给：Command Code 免费 Crux-Alpha；OpenCode 上线 Muse Ember 1.1（12/15 前免费）。
- 效率与价格：Muse Ember 1.1 的 256K 上下文成本约等于上一代 48K，输入/输出降 30%。
- 视频与数字人：生数开源 Vidu S3，1080p 实时、对话中换装换景；阿里 HappyWan 45 秒直出。
- 长文与访谈：宝玉拆解 NB3/SAM/Decisions API；向阳乔木整理 Instinct、Devin CEO 观点；Addy Osmani 谈“好写作只能来自你”。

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

- Muse Ember 1.1 上线 OpenCode，面向 Agent 编程的轻量模型。
- 12 月 15 日午夜前免费。
- 延续 Step5 促销与 SubQ Savant 1.4 免费。
- 持续补充多模型选择。

**置顶（不计入 10 条）** · [原帖](https://x.com/opencode/status/2129350779769348567) · [视频]
> mr deepseeks

mr deepseeks（配视频）

- **12-09 01:31** · [原帖](https://x.com/opencode/status/2130354508513657010)
> Muse Ember 1.1 from Meta is now available in OpenCode.
>
> A lightweight model built for agentic coding tasks. Free until midnight December 15

Meta 的 Muse Ember 1.1 已上线 OpenCode。这是一个为 Agent 编程任务打造的轻量模型，12 月 15 日午夜前免费。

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

### Command Code（@CommandCodeAI）

**作者总结**

- 上线并免费提供 Crux-Alpha：新隐身模型家族，100 万上下文、多模态、长周期编程与业务任务。
- 预告“新的开放模型家族”明天发布。
- 延续子 Agent 后台并行、SubQ Savant 1.4 免费与 Tinsel Alpha。
- 所有套餐与 MOAT 会员可用，API anywhere。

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

- **12-08 23:51** · [原帖](https://x.com/CommandCodeAI/status/2130329522214187352)
> Launching Crux-Alpha (new stealth model) live and free in Command Code.
>
> • New model family
> • 1M token context • Multimodal
> • Long-horizon coding & business tasks
>
> Available on all plans + MOAT members (API use anywhere).

在 Command Code 上线并免费提供 Crux-Alpha（新隐身模型）：新模型家族、100 万 token 上下文、多模态、长周期编程与业务任务；所有套餐与 MOAT 会员可用，并可在任何地方通过 API 使用。

- **12-08 10:38** · [原帖](https://x.com/CommandCodeAI/status/2130129916960399833)
> new open model family launching tomorrow, exciting!! (free?)

新的开放模型家族明天发布，激动！（免费？）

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

### Anthropic（@AnthropicAI）

**作者总结**

- 博士生 Nolan Koblischke 用 Claude Fable 5.2 在公开望远镜数据中发现新的矮行星候选体。
- Claude 自己写软件叠加多张天文图像，让暗弱天体显现。
- 延续 Claude Opus 5.5、IPO 与加密联合声明。
- 强调 AI 在科学研究中的实际发现能力。

- **12-09 03:15** · [原帖](https://x.com/AnthropicAI/status/2130380794904317956) · [视频] · [图]
> Astronomers have found thousands of planets around other stars, but only a few dozen large bodies in our solar system beyond Neptune. Using Claude, Nolan Koblischke, a PhD student who studies galaxies, has found a new dwarf planet candidate hidden in public telescope data.

天文学家已发现数千颗系外行星，但太阳系海王星之外只找到几十个大天体。研究星系的博士生 Nolan Koblischke 用 Claude，在公开望远镜数据中发现了一个新的矮行星候选体。

- **12-09 03:15** · [原帖](https://x.com/AnthropicAI/status/2130380798281068685)
> @astro_nolan asked Claude Fable 5.2 to look for a possible ninth planet in our solar system. To do so, Claude wrote its own software to add many astronomical images together so that a faint object will show up.

@astro_nolan 让 Claude Fable 5.2 寻找太阳系可能的第九行星。为此，Claude 自己写软件把多张天文图像叠加，让暗弱天体显现出来。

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

### ClaudeDevs（@ClaudeDevs）

**作者总结**

- 新博客梳理 Agent harness 常见反模式，并分享用于发现和修复的 skill。
- Claude Managed Agents 与 Claude Tag 支持 WAG（Workload Authorization Grants）测试版。
- WAG 让每个 Agent 使用自己的短期凭证，系统可追踪并最小授权。
- 延续 Claude Code 桌面端与 Haiku 额度。

- **12-09 03:04** · [原帖](https://x.com/ClaudeDevs/status/2130377920824877172) · [卡片]
> Our new blog post covers common agent harness anti-patterns that can limit Claude's performance. We also share a skill to help you find and fix them.

新博客文章介绍常见的 Agent harness 反模式——它们会限制 Claude 的表现；同时分享一个帮助发现并修复这些问题的 skill。

- **12-09 01:50** · [原帖](https://x.com/ClaudeDevs/status/2130359349377986909) · [图]
> Claude Managed Agents and Claude Tag now support Workload Authorization Grants (WAG) in beta.
>
> WAG is an open standard, initiated and co-authored by Anthropic, that lets agents securely access systems with their own identity.
>
> https://claude.com/blog/workload-authorization-grant

Claude Managed Agents 与 Claude Tag 现已支持 Workload Authorization Grants（WAG）测试版。WAG 是由 Anthropic 发起并共同编写的开放标准，让 Agent 用自己的身份安全访问系统。

- **12-09 01:50** · [原帖](https://x.com/ClaudeDevs/status/2130359352934773075)
> WAG gives each agent its own short-lived credential instead of a shared API key or service account.
>
> Systems can see exactly which agent is calling, trace its actions, and grant only the access it needs.

WAG 给每个 Agent 自己的短期凭证，而不是共享 API key 或服务账号。系统能准确看到是哪个 Agent 在调用、追踪其行为，并只授予它需要的权限。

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

### Claude（@claudeai）

**作者总结**

- QuickBooks 接入 Claude：可分类交易、对账、管理账单，保存前需用户审核。
- 支持连接银行/卡，并导入 Shopify、PayPal、Stripe、Square 销售数据。
- 美国所有 Claude 套餐可用。
- 延续 ZDR/EFS 与企业合规模块。

- **12-08 21:16** · [原帖](https://x.com/claudeai/status/2130290328305565878) · [视频] · [图]
> With QuickBooks in Claude, you can now categorize your business's transactions, reconcile your accounts, and manage your bills. You review and approve changes before they're saved.
>
> Available on all Claude plans in the US.

通过 Claude 中的 QuickBooks，你现在可以分类企业交易、对账和管理账单；所有更改在保存前都会由你审核批准。美国所有 Claude 套餐可用。

- **12-08 21:16** · [原帖](https://x.com/claudeai/status/2130290330486337765) · [卡片]
> Set up your QuickBooks account, connect your banks and cards, and bring in your sales from Shopify, PayPal, Stripe, and Square.
>
> Learn more:

设置 QuickBooks 账户，连接银行和银行卡，并导入来自 Shopify、PayPal、Stripe 和 Square 的销售数据。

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

### Google Gemini（@GeminiApp）

**作者总结**

- 发布 Nano Banana 3 与全新图像体验：精准编辑、风格模板、全球免费推出。
- 支持点选/描述隔离物体，只改目标；可拆图层、出透明背景、精确色号与字体。
- 上线艺术家共创风格库，首批覆盖版画、字体、3D 雕塑等。
- App 18+ 可用，免费额度较少；API 价格不变并新增 8K。

**置顶（不计入 10 条）** · [原帖](https://x.com/GeminiApp/status/2130354931924148633) · [视频] · [卡片]
> Introducing Nano Banana 3 and a fresh new image experience in Gemini.
>
> → Precision editing
> → New styles and templates
> → Rolling out free of charge for all users globally
> → And our best image model yet
>
> Try it today in Gemini.

推出 Nano Banana 3 与 Gemini 全新图像体验：精准编辑、新风格与模板、面向全球所有用户免费推出，以及我们迄今最好的图像模型。今天就在 Gemini 试试。

- **12-09 05:06** · [原帖](https://x.com/GeminiApp/status/2130408817766944946) · [视频] · [图] · [长帖全文（HTML）](long/2130408817766944946.html)
> 与艺术家共创风格：Gemini 上线艺术家创作风格库，首批覆盖版画、字体、3D 雕塑等领域。

- **12-09 05:17** · [原帖](https://x.com/GeminiApp/status/2130411470953623664)
> The first rollout features:
>
> @PabloRochat
> Ju Lee
> @shawnax
> Seongjin Yoon
> Katharine T. Jacobs
> Studio Brasch
> @JoeMelhuish
> @antonitudisco
> Paphakorn Srikunrayakorn (NEWYEAR)
> @nouraneOwais
> Risabae
> Bruna Bismara
> Mateus Conde
> and more

首批艺术家包括 @PabloRochat、Ju Lee、@shawnax、Seongjin Yoon、Katharine T. Jacobs、Studio Brasch、@JoeMelhuish、@antonitudisco、Paphakorn Srikunrayakorn（NEWYEAR）、@nouraneOwais、Risabae、Bruna Bismara、Mateus Conde 等。

- **12-09 01:48** · [原帖](https://x.com/GeminiApp/status/2130358851186958754) · [视频] · [卡片]
> Nano Banana 3 is rolling out in the Gemini app today, alongside a redesigned image creation and editing experience 🍌
>
> Here’s what’s new:

Nano Banana 3 今天在 Gemini App 上线，同时带来重新设计的图像创建与编辑体验。以下是新变化。

- **12-09 01:50** · [原帖](https://x.com/GeminiApp/status/2130359363357573338) · [视频] · [图]
> Pinpoint and edit individual elements on your canvas, so you can select, recolor, resize, or erase details while keeping the rest of your image intact.

在画布上精准定位并编辑单个元素：可选择、改色、缩放或擦除细节，同时保持图像其余部分不变。

- **12-08 19:33** · [原帖](https://x.com/GeminiApp/status/2130264389769183472)
> What's better than two bananas

什么比两根香蕉更好？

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

### Google DeepMind（@GoogleDeepMind）

**作者总结**

- 置顶更新为 Nano Banana 3：可隔离物体、拆场景图层、生成透明背景。
- 与学术伙伴用 AI 找到让耐药肿瘤对 CAR T 敏感的候选化合物，从模拟走到实验验证。
- 成果以 Apache 2.0 开源在 Hugging Face、Colab、AI Studio。
- 延续 Gemini 4 与机器人研究。

**置顶（不计入 10 条）** · [原帖](https://x.com/GoogleDeepMind/status/2130347348953845824) · [视频] · [图]
> Nano Banana 3 is here. 🍌
>
> Our most precise image model yet is built for step-by-step editing - letting you isolate objects, split scenes into layers, and create transparent backgrounds.

Nano Banana 3 来了。我们迄今最精准的图像模型，为逐步编辑而打造：可隔离物体、把场景拆成图层、创建透明背景。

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

- **12-02 01:01** · [原帖](https://x.com/GoogleDeepMind/status/2127810443485851867) · [图]
> We’re releasing CellGemma, a new open model that predicts how human cells react to medicines.
>
> Built on Gemma 4, it helps scientists screen thousands of treatments virtually before heading into the wet lab.

我们发布全新的开源模型 CellGemma，用于预测人体细胞对药物的反应。它基于 Gemma 4 构建，可帮助科学家在进入湿实验前对数千种治疗方案进行虚拟筛选。

- **12-02 01:01** · [原帖](https://x.com/GoogleDeepMind/status/2127810446451421617) · [图] · [长帖全文（HTML）](long/2127810446451421617.html)
> 用 AI 找到让耐药肿瘤细胞对 CAR T 免疫疗法产生反应的候选化合物，从数字模拟推进到实验验证，成果以 Apache 2.0 开源。

- **11-26 04:52** · [原帖](https://x.com/GoogleDeepMind/status/2125694207197110560) · [视频]
  > Gemini 4 Neon coded a Rube Goldberg machine inside a 1980s arcade.
  >
  > Built in @Antigravity with simulated physics and a Lyria 3.5 synth track, it runs through pinball bumpers before lighting up glass tubes.

  Gemini 4 Neon 用代码编写了一台置身 1980 年代街机厅的鲁布·戈德堡机械。该作品在 @Antigravity 中构建，具备物理模拟效果和 Lyria 3.5 合成器配乐，机关在穿过弹珠台缓冲器后最终点亮玻璃灯管。

### Muse（@Muse）

**作者总结**

- 与 DoorDash、Grubhub 合作，用 Muse 按喜好和日程安排晚餐。
- 推出购物返现：首单满 100 美元用 Link/Shop Pay 返 25 美元。
- 发布 NYC、桌面音乐会、Charm 穿搭等生活方式内容。
- 延续 Charm 硬件与 CarPlay 热度。

**置顶（不计入 10 条）** · [原帖](https://x.com/Muse/status/2097399178376671666) · [视频]
> Introducing Muse, your personal AI agent from Meta that gets things done across every part of life.
>
> Download the Muse app and get started: https://Muse.ai

推出 Muse——来自 Meta 的个人 AI 智能体，帮你在生活的方方面面把事情办妥。下载 Muse 应用并开始使用：https://Muse.ai（发帖时间：2026-09-09 02:58 北京时间）。

- **12-09 04:43** · [原帖](https://x.com/Muse/status/2130403033607479667) · [图]
> （配图）

（配图）

- **12-09 02:19** · [原帖](https://x.com/Muse/status/2130366586347471240)
> dinner, but hold the cooking

晚餐，但不用做饭。

- **12-09 02:06** · [原帖](https://x.com/Muse/status/2130363440116170887) · [视频] · [图]
> Charmed and (a)mused by a day in NYC with @MISTERMORT

和 @MISTERMORT 在纽约的一天，被 Charm 迷住也被逗乐。

- **12-09 02:00** · [原帖](https://x.com/Muse/status/2130361776160252345) · [视频] · [图]
> anyone down for an even tinier desk concert?

有人想来一场更迷你的桌面音乐会吗？

- **12-09 00:44** · [原帖](https://x.com/Muse/status/2130342713832669537) · [图]
> @DoorDash and @Grubhub are now on Muse 🍽️
>
> you’ve made enough decisions today. let Muse help with your dinner cravings, all based on your favorites and your schedule.

@DoorDash 和 @Grubhub 现已接入 Muse。你今天已经做了够多决定，让 Muse 根据你的喜好和日程来安排晚餐吧。

- **12-08 23:00** · [原帖](https://x.com/Muse/status/2130316470185812001) · [视频] · [图]
> A little extra cash deserves a little extra time.
>
> Shop with Muse and get $25 back on your first eligible purchase over $100 using @Link, built by Stripe, or Shop Pay from @shopify.
>
> After your purchase, you’ll get an email with a link. Follow it to claim your $25 back.

多一点现金，值得多一点时间。用 Muse 购物，首次满 100 美元并使用 Stripe 的 @Link 或 Shopify 的 Shop Pay，可返 25 美元。购买后会收到含链接的邮件，点击即可领取。

- **12-08 22:36** · [原帖](https://x.com/Muse/status/2130310647313543648) · [图 2]
> dressed to assist

盛装待命。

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

### 歸藏(guizang.ai)（@op7418）

**作者总结**

- Nano Banana 3 发布：点选/提示词隔离物体、精确颜色字体、透明 PNG、可编辑 SVG 图层。
- 可在 Gemini App、Flow、Antigravity、NotebookLM 使用。
- 用 Opus 5.5 + Neon + Three.js + GLSL 生成像素风 3D 仙侠场景。
- 提前爆料 NB3 发布节奏与霓虹灯线索。

**置顶（不计入 10 条）** · [原帖](https://x.com/op7418/status/2127604949240668167)
> （无正文）

该置顶推文在时间线未展示正文内容（发布于 2026-12-01 11:25 北京时间）。

- **12-09 01:11** · [原帖](https://x.com/op7418/status/2130349507137482899) · [视频] · [图]
> Nano banana 3 正式发布了！
>
> 这次的新版本在图像的可控性上有了非常大的提升。
>
> 支持通过点选或者是提示词隔离物体
> 支持颜色和字体的精确控制
> 支持直接输出透明 PNG
> 支持直接输出可以编辑的 SVG 图层
>
> 而且 SVG 拖动的时候还会根据背景图片的纹理进行变化。

Nano Banana 3 正式发布，图像可控性大幅提升：支持点选或提示词隔离物体、精确控制颜色和字体、直接输出透明 PNG、直接输出可编辑 SVG 图层；SVG 拖动时还会根据背景图片纹理变化。

- **12-09 01:15** · [原帖](https://x.com/op7418/status/2130350661913194774)
> 在 Gemini APP、flow、antigravity、Notebooklm 上都能使用

可在 Gemini App、Flow、Antigravity、NotebookLM 上使用。

- **12-09 00:38** · [原帖](https://x.com/op7418/status/2130341213752770814) · [图]
> Nano banana 3 已经向部分 Gemini app 用户推出了，感觉肯定是今晚发布了

Nano Banana 3 已向部分 Gemini App 用户推出，感觉今晚肯定发布。

- **12-08 21:27** · [原帖](https://x.com/op7418/status/2130293078938534047) · [视频] · [图]
> Opus 5.5 + Neon + @threejs + GLSL
>
> 纯代码生成的像素风 3D 仙侠场景

Opus 5.5 + Neon + @threejs + GLSL，纯代码生成的像素风 3D 仙侠场景。

- **12-08 09:26** · [原帖](https://x.com/op7418/status/2130111755582115942) · [视频] · [图]
> 看来又有新的 Nano Banana 模型要发布了

看来又有新的 Nano Banana 模型要发布了。

- **12-08 09:57** · [原帖](https://x.com/op7418/status/2130119499357868435)
> 还是霓虹灯，看起来跟 Neon 还有点关系

还是霓虹灯，看起来跟 Neon 还有点关系。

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

### 宝玉（@dotey）

**作者总结**

- 长文分析 NB3 的视觉感知能力：分割、深度、法线零样本完成，多项分割测试领先 SAM，但绝对深度与成本速度仍有短板。
- 详解 Gemini Decisions API：1.5 美分完成 160 段视频 1440 次判断，全量打标仅 1–6 美元。
- 长文拆解 NB3 发布：单物体编辑、3–6 层拆分、透明背景、SVG、App 与 API 价格。
- 认为 Agent 剪视频应走代码/命令行而非 Timeline；并讨论 AI 的“无条件执行”与敢于反对。

**置顶（不计入 10 条）** · [原帖](https://x.com/dotey/status/1996285439867556304) · [图 1]
> A thread for my nana banana pro prompts

我的 nana banana pro 提示词合集串推。

- **12-09 08:25** · [原帖](https://x.com/dotey/status/2130458764897828934) · [图]
> 让 Agent 通过 Timeline 剪辑视频是一条歪路，是人操作视频剪辑软件的惯性思维。
>
> Agent 用代码和命令行直接剪辑视频才是正道。
>
> 人也不需要用 Timeline 编辑器去审查编辑结果，视频播放器加标记工具就足够了。

让 Agent 通过 Timeline 剪辑视频是歪路，是人操作剪辑软件的惯性思维。Agent 用代码和命令行直接剪才是正道。人也不需要 Timeline 编辑器审查结果，视频播放器加标记工具就够了。

- **12-09 08:26** · [原帖](https://x.com/dotey/status/2130459081110638697)
> 关于如何尽早让人可以评估确认视频结果，我在做 BaoCut 时的经验是：
>
> 1. 第一级确认是脚本（可选）
>
> 先写Script，确认 Script 是否满足要求，不过文本的 Script 这个不太直观，而且需要人有耐心。
>
> 其实有改进优化的余地，就是生成可视化的 HTML

关于如何尽早让人评估确认视频结果，做 BaoCut 的经验是：第一级确认是脚本（可选）。先写 Script 确认是否满足要求，但纯文本脚本不直观、需要耐心；可以改进为生成可视化 HTML。

- **12-09 08:18** · [原帖](https://x.com/dotey/status/2130457127546433845)
> Antigravity 里面可以生成 Nano banana 3 图片

Antigravity 里面可以生成 Nano Banana 3 图片。

- **12-09 07:03** · [原帖](https://x.com/dotey/status/2130438265517830420) · [视频] · [图] · [长帖全文（HTML）](long/2130438265517830420.html)
> Nano Banana 3 一句话就能抠图、算深度、算法线，分割测试多项领先 SAM，但成本更高、速度更慢。

- **12-09 04:13** · [原帖](https://x.com/dotey/status/2130395451685851206) · [视频] · [图] · [长帖全文（HTML）](long/2130395451685851206.html)
> Gemini Decisions API 案例：1.5 美分看完 160 段视频、做 1440 次判断，选出 7 段；全量打标约 1–6 美元。

- **12-09 02:30** · [原帖](https://x.com/dotey/status/2130369392919900410) · [长帖全文（HTML）](long/2130369392919900410.html)
> Nano Banana 3 发布：单物体精准编辑、拆 3–6 层、透明背景、SVG；App 免费可用，API 价格不变并新增 8K。

- **12-08 14:17** · [原帖](https://x.com/dotey/status/2130185003959021891)
> 这类本地知识库检索，推荐使用 Google 的 EmbeddingGemma 2，速度快，支持多模态，资源消耗也不大，普通 Mac 就能跑。
>
> https://blog.google/innovation-and-ai/technology/developers-tools/embeddinggemma-2/

这类本地知识库检索推荐 Google 的 EmbeddingGemma 2：速度快、支持多模态、资源消耗不大，普通 Mac 就能跑。

- **12-08 14:18** · [原帖](https://x.com/dotey/status/2130185239683293664)
> DigUp 这个项目可以作为一个参考，不过好久没更新了

DigUp 这个项目可以参考，不过好久没更新了。

- **12-08 10:44** · [原帖](https://x.com/dotey/status/2130131316016554356) · [图]
> AI 就是老板最喜欢的员工：无条件执行，不质疑，不反对，任劳任怨。
>
> 你让它清理一半代码，不会考虑这要求是不是合理，让清理就清理，哪怕搞出其他问题，反正出问题又不用它背锅，它只管这清理一半代码的目标是达成了。

AI 就是老板最喜欢的员工：无条件执行、不质疑、不反对、任劳任怨。让它清理一半代码，它不会考虑要求是否合理，让清理就清理，哪怕搞出其他问题也不用背锅，只管达成“清理一半代码”的目标。

- **12-08 11:21** · [原帖](https://x.com/dotey/status/2130140717276438916) · [图 2]
> 如果 AI 能提出反对的意见相对就靠谱多了

如果 AI 能提出反对意见，相对就靠谱多了。

### 小互（@xiaohu）

**作者总结**

- 报道 Nano Banana 3：原生透明底、可拆图层、最高 8K、API 未涨价，并附提示词指南。
- 替字节辟谣“二选一”，指出即梦自己也上线了 HappyWan。
- 生数开源 Vidu S3 实时数字人：1080p、消费级多卡、对话中换装换景。
- 实测 HappyWan 一次直出 45 秒视频，并展示运镜。

- **12-09 08:56** · [原帖](https://x.com/xiaohu/status/2130466619738759446) · [视频] · [图]
> 一大早
> 雄起了...

一大早，雄起了……

- **12-09 08:31** · [原帖](https://x.com/xiaohu/status/2130460308007469369) · [图]
> Google 发布 Nano Banana 3：
> 原生透明底、可拆图层、最高放大到 8K，API 还没涨价
>
> https://xiaohu.ai/article/nano-banana-3/
>
> Nano Banana 3 官方提示词指南：
> https://xiaohu.ai/article/nano-banana-prompting-guide/

Google 发布 Nano Banana 3：原生透明底、可拆图层、最高放大到 8K，API 还没涨价。附官方提示词指南。

- **12-08 13:04** · [原帖](https://x.com/xiaohu/status/2130166700859597068) · [图 2]
> 替字节辟个谣
> 并没有什么二选一
>
> 因为他妈的字节旗下的即梦AI自己都上线了Happywan
>
> 搞个P二选一啊😂
>
> 而且国内包括LibTV、TapNow、OiiOii都首发了Happywan 模型
>
> 好在原推已经删帖了，避免了律师函...

替字节辟谣：并没有什么“二选一”，因为字节旗下的即梦 AI 自己都上线了 HappyWan；国内 LibTV、TapNow、OiiOii 也都首发了 HappyWan。好在原推已删，避免律师函。

- **12-08 09:57** · [原帖](https://x.com/xiaohu/status/2130119556287131985) · [视频] · [图]
> Neon Banana 3 is coming...
>
> 🍌

Neon Banana 3 要来了……

- **12-08 09:23** · [原帖](https://x.com/xiaohu/status/2130111095570661686) · [视频] · [长帖全文（HTML）](long/2130111095570661686.html)
> 生数开源实时数字人模型 Vidu S3：1080p 实时、消费级多卡可跑，支持对话中换装/换景/加特效，权重与客户端全开源。

- **12-08 09:23** · [原帖](https://x.com/xiaohu/status/2130111097638359105)
> 详细介绍：
> https://xiaohu.ai/article/vidu-s3-open-source/
>
> 模型权重：
> https://huggingface.co/GensPI/Vidu-S3

详细介绍与模型权重链接。

- **12-08 08:38** · [原帖](https://x.com/xiaohu/status/2130099611427799091) · [视频] · [图]
> 阿里支棱起来了
>
> 这个 HappyWan 模型确实很强
>
> 一次直出，没有抽卡，直接生成 45 秒的视频⬇️

阿里支棱起来了。HappyWan 模型确实很强：一次直出、不用抽卡，直接生成 45 秒视频。

- **12-08 08:38** · [原帖](https://x.com/xiaohu/status/2130099613503979706) · [视频] · [图]
> 运镜测试

运镜测试。

- **12-07 22:49** · [原帖](https://x.com/xiaohu/status/2129951520087232544) · [视频] · [图]
> GPT Astra 6.3开始灰度了
>
> 那么意味着Opus 5.6要来了
> 😎

GPT Astra 6.3 开始灰度了，那么意味着 Opus 5.6 要来了。

- **12-07 22:05** · [原帖](https://x.com/xiaohu/status/2129940435175190997) · [视频] · [长帖全文（HTML）](long/2129940435175190997.html)
> MiniMax-M4 实测：审美与工程落地能力大幅提升，可自主搭建 15 文件、3500+ 行工程；缺点是速度慢、消耗大。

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

- Nano Banana 3 向 Antigravity 所有套餐推出，并带彩蛋。
- 称其为阶跃式提升，适合生成图像与设计。
- 延续上下文/配额可视化与远程 Agent。
- 关注 Antigravity 的模型与体验更新。

- **12-09 01:11** · [原帖](https://x.com/_mohansolo/status/2130349590910218556)
> Nano banana 3 is rolling out to all plans of Antigravity with a nice easter egg 🍌
>
> Enjoy generating some great images and designs, truly a step function improvement!

Nano Banana 3 正向 Antigravity 所有套餐推出，还带了个不错的彩蛋。享受生成优秀图像和设计吧，确实是阶跃式提升。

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

### Kevin Hou（@kevinhou22）

**作者总结**

- Antigravity 的游戏开发体验因 Nano Banana 3 大幅提升。
- 欢迎 NB3 加入 Antigravity。
- 延续配额可视化与远程 Agent 升级。
- 关注开发者工作流与模型供给。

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

- **12-09 08:40** · [原帖](https://x.com/kevinhou22/status/2130462517659041851) · [视频] · [图]
> game development just got a whole lot better in antigravity
>
> warm welcome to nano banana 3! 🍌

Antigravity 的游戏开发体验大幅提升，热烈欢迎 Nano Banana 3。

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

### Alexandr Wang（@alexandr_wang）

**作者总结**

- 发布 Muse Ember 1.1：更小、更聪明，单任务成本约减半。
- 效率大幅提升：256K 上下文成本约等于上一代 48K，输入/输出降 30%、缓存输入降 50%，取消长上下文溢价。
- Muse 登陆德国、法国，欧洲首秀表现强劲。
- DoorDash/Grubhub 接入 Muse，强调小模型让 Muse 扩展到更多地区。

**置顶（不计入 10 条）** · 2026-09-26 02:26 · [原帖](https://x.com/alexandr_wang/status/2103551714536439951)

> Here’s to the wanting. Here’s to the dreaming. Here’s to everyone.

敬渴望，敬梦想，敬每一个人。

- **12-09 05:32** · [原帖](https://x.com/alexandr_wang/status/2130415262721794129) · [图]
> ember 1.1 is the best small model out there 🔥
>
> check it out and let us know what you think!

Ember 1.1 是市面上最好的小模型。试试看，告诉我们你的想法。

- **12-09 03:46** · [原帖](https://x.com/alexandr_wang/status/2130388469025559009) · [图]
> we really like pushing the pareto curve 🙃
>
> if you use any of the models in the purple box, you should probably give muse ember 1.1 🔥 a try!

我们真的很喜欢推动帕累托曲线。如果你在用紫框里的任何模型，应该试试 Muse Ember 1.1。

- **12-09 03:29** · [原帖](https://x.com/alexandr_wang/status/2130384406401749478) · [图]
> I don’t know what’s going on in Denmark
>
> but huge debut for muse in Europe! 🇪🇺

不知道丹麦发生了什么，但 Muse 在欧洲的首秀非常成功。

- **12-09 03:29** · [原帖](https://x.com/alexandr_wang/status/2130384203753902232) · [图]
> that’s the quadrant you wanna be in
>
> muse ember 1.1!

这就是你想处在的那个象限：Muse Ember 1.1。

- **12-09 00:36** · [原帖](https://x.com/alexandr_wang/status/2130340696439783771) · [视频] · [图]
> 🚨 MUSE CONNECTOR ALERT 🚨
>
> @grubhub and @DoorDash are now available in Muse.
>
> everything you need right at your door. there is nothing muse cant do!!

MUSE 连接器提醒：@Grubhub 和 @DoorDash 现已接入 Muse。你需要的一切都能送到门口，Muse 无所不能。

- **12-09 00:24** · [原帖](https://x.com/alexandr_wang/status/2130337790332457430)
> amazing efficient models like muse ember 1.1 enable us to scale muse to more of the world 🌎

像 Muse Ember 1.1 这样高效的好模型，让我们能把 Muse 扩展到世界更多地方。

- **12-09 00:02** · [原帖](https://x.com/alexandr_wang/status/2130332213539639763) · [视频] · [图 2]
> 1/ muse ember 1.1 is here 🔥
>
> just a month after muse ember 1.0, our smallest model got smarter at agents, coding and multimodal tasks, and it costs about half as much per task

1/ Muse Ember 1.1 来了。距离 1.0 仅一个月，我们最小的模型在 Agent、编程和多模态任务上更聪明，每个任务成本约为原来的一半。

- **12-09 00:02** · [原帖](https://x.com/alexandr_wang/status/2130332216169537717) · [视频] · [长帖全文（HTML）](long/2130332216169537717.html)
> 2/ 效率大幅提升：256K 上下文成本约等于上一代 48K；输入/输出降 30%、缓存输入降 50%，取消长上下文溢价。

- **12-08 23:48** · [原帖](https://x.com/alexandr_wang/status/2130328548770828582) · [视频] · [图]
> 你好，法国。muse 来了 🇫🇷
>
> 以防你错过了，muse 现已在法国上线 🥐

你好，法国。Muse 来了。以防你错过，Muse 现已在法国上线。

- **12-08 23:41** · [原帖](https://x.com/alexandr_wang/status/2130326898362425455) · [视频] · [图]
> 你好，德国 🇩🇪 muse 来了。
>
> muse 现已在德国上线 ✨

你好，德国。Muse 来了，现已在德国上线。

### Google Antigravity（@antigravity）

**作者总结**

- Nano Banana 3 登陆 Antigravity，内置图像生成子 Agent。
- 支持精确色号、字体、透明背景、清晰文字与多轮编辑一致性。
- 上下文窗口可视化可在设置中开启。
- 延续 Orchestrator 与远程 Agent。

**置顶（不计入 10 条）** · [原帖](https://x.com/antigravity/status/2127893291878293581) · [置顶] [视频]
> Mission Report Episode 10 is out! To celebrate one year of Google Antigravity, we're covering our biggest shipping sprint yet.

  《Mission Report》第 10 集上线！为庆祝 Google Antigravity 发布一周年，本期回顾了我们迄今为止规模最大的一次密集发布冲刺。

- **12-09 03:26** · [原帖](https://x.com/antigravity/status/2130383646628417612) · [卡片] · [长帖全文（HTML）](long/2130383646628417612.html)
> Nano Banana 3 登陆 Antigravity：内置图像生成子 Agent，支持精确色号、字体、透明背景、清晰文字与多轮编辑一致性。

- **12-09 03:27** · [原帖](https://x.com/antigravity/status/2130383675955073035) · [视频] · [图]
> Reply 1: Create high-fidelity assets with the ability to specify exact hex codes and font faces.

回复 1：可指定精确十六进制色号和字体，创建高保真素材。

- **12-08 08:58** · [原帖](https://x.com/antigravity/status/2130104762607484967) · [视频] · [图]
> Context window visibility is in Antigravity. Turn it on anytime under Settings > Appearance > Advanced Settings to see how full your context window is and click for a full breakdown.

Antigravity 已支持上下文窗口可视化。可在 Settings > Appearance > Advanced Settings 中随时开启，查看上下文占用并点击查看完整明细。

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

### 向阳乔木（@vista8）

**作者总结**

- 整理 Instinct CEO 访谈：卖点是体验、按扫屏重排信息、复用入口、信任飞轮。
- 整理 Devin CEO 访谈：劳动力丰富后稀缺性转向资本、收购创始人型员工、AI 产出难度量。
- 推荐 Renoise 的 Agent 优先多模型体验与 HappyWan 45 秒直出。
- 用 Gemini 4 Neon 十多分钟把 Swift 改成 QMreader 安卓版，并上架 iOS 免费应用。

- **12-09 00:20** · [原帖](https://x.com/vista8/status/2130336602576859380) · [图 8] · [长帖全文（HTML）](long/2130336602576859380.html)
> Instinct CEO 辛恩访谈：卖点是体验而非功能；按扫屏习惯重排信息；复用已有入口；信任靠一次次兑现；掌握意图后还要掌握履约信任。

- **12-09 00:11** · [原帖](https://x.com/vista8/status/2130334425061982231) · [图 9] · [长帖全文（HTML）](long/2130334425061982231.html)
> Devin CEO Scott Wu 访谈：AI 让劳动力丰富后稀缺性转向资本；通过收购获取创始人型员工；AI 价值难在产出度量。

- **12-08 23:36** · [原帖](https://x.com/vista8/status/2130325704911024452)
> 这个有点厉害， M5 Pro 上测试， 1 小时音频 9 秒转完。
>
> 就是把词级时间戳去掉了...
>
> 好像也没看到热词注入
>
> 等社区继续迭代完善，感觉可以用上。
>
> 有人说中文识别还是 Qwen 0.6B 稳当。

这个有点厉害：M5 Pro 上测试，1 小时音频 9 秒转完，只是去掉了词级时间戳，也没看到热词注入。等社区继续完善，感觉可以用上；有人说中文识别还是 Qwen 0.6B 稳。

- **12-08 21:04** · [原帖](https://x.com/vista8/status/2130287477000995311) · [视频] · [图 2]
> 怎么说呢，HappyWan 跟 Seedance 2.5 比还有差距。
>
> 但价格确实有竞争力，SD2.5、Magi-2 加上 HappyWan，国内前三的视频生成模型。
>
> 中国在 AI 视频领域有供应链优势，一点没错。

怎么说呢，HappyWan 跟 Seedance 2.5 比还有差距，但价格确实有竞争力。SD2.5、Magi-2 加 HappyWan 是国内前三的视频生成模型。中国在 AI 视频领域有供应链优势，一点没错。

- **12-08 21:02** · [原帖](https://x.com/vista8/status/2130287019628671338) · [视频] · [长帖全文（HTML）](long/2130287019628671338.html)
> 阿里 Qwen4-35B-A3B 与 HappyWan 都很强；推荐 Renoise 的 Agent 优先体验：多模型聚合、2.1 折、提示词直连 MCP。

- **12-08 21:03** · [原帖](https://x.com/vista8/status/2130287024355905920) · [视频] · [图]
> Renoise 限时打折购买：
>
> https://renoise.onelink.me/Gxyb?pid=xcom&c=vista8-livia-202612
>
> Renoise 除了视频模型，还接入Suno 这个世界上最好的音乐生成模型，生成一首只需10 积分，相当便宜。
>
> 一句话生成一首极端金属音乐，让 Agent 根据歌词设计 HappyWan 分镜提示词。
>
> 再要求加上双语字幕，一首完全贴合画面和歌词的 MV 就做好了。

Renoise 限时打折购买。除视频模型外还接入 Suno，生成一首歌仅 10 积分；一句话生成极端金属音乐，让 Agent 根据歌词设计 HappyWan 分镜提示词，再加双语字幕，就能做出贴合画面和歌词的 MV。

- **12-08 18:06** · [原帖](https://x.com/vista8/status/2130242702126272738) · [图]
> 据说kaze非常好用，最近忙的还没顾上测试。

据说 Kaze 非常好用，最近忙得还没顾上测试。

- **12-08 17:02** · [原帖](https://x.com/vista8/status/2130226617800872370)
> 刚才的安卓应用就用了这个提示词，效果非常好。

刚才的安卓应用就用了这个提示词，效果非常好。

- **12-08 16:09** · [原帖](https://x.com/vista8/status/2130213242823999893) · [图 3]
> 很多人想要安卓版，提出要求 Gemini 4 Neon 花了 10 多分钟就把 Swift 改成了QMreader安卓版！
>
> 第一版有点丑，让它美化并加上自动更新...
>
> 我都震惊了，改造已有软件是可以这么快的吗？
>
> iOS 和安卓下载
>
> https://airss.qiaomu.ai

很多人想要安卓版，提出要求后 Gemini 4 Neon 花了 10 多分钟就把 Swift 改成了 QMreader 安卓版。第一版有点丑，又让它美化并加自动更新。作者震惊：改造已有软件可以这么快？附 iOS/安卓下载。

- **12-08 14:52** · [原帖](https://x.com/vista8/status/2130193714769506401) · [图]
> 开发的第一款免费iOS应用上架了，国内最最新AI资讯合计，让你信息上不落伍。
>
> https://apps.apple.com/us/app/qmreader/id6809315860?l=zh-Hans-CN
>
> 注意，需要海外 apple id，国内AIGC备案太烦，只上架到了美国等其他国家地区。

开发的第一款免费 iOS 应用上架：QMreader，聚合最新 AI 资讯。需要海外 Apple ID，因国内 AIGC 备案麻烦，只上架美国等地区。

### Addy Osmani（@addyosmani）

**作者总结**

- 长文《好写作，无论有没有 Agent》：好写作只能来自个人视角、经历与热情。
- Agent 擅长机械润色，但独特经历、实测数字、公开立场无法替代。
- 好文章要有用、清晰、属于你：写给具体的人、一句话主张、删废话、具体表达。
- 重写是重组而非抹平；发布前朗读；口述有助保留个人声音；AI 检测工具只作参考。

**置顶（不计入 10 条）** · [原帖](https://x.com/addyosmani/status/2114604912520921136)
> （无正文）

- **12-08 15:12** · [原帖](https://x.com/addyosmani/status/2130198795678015606) · [图 2] · [长帖全文（HTML）](long/2130198795678015606.html)
> 长文《好写作，无论有没有 Agent》：Agent 能帮构思、审稿和润色，但独特视角、经历与判断只能来自作者；好文章要有用、清晰、属于你。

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

### Katelyn Lesse（@katelyn_lesse）

**作者总结**

- 兴奋介绍 WAG：Agent 身份是让 Agent 安全行动的关键问题。
- 团队与 OpenAI 等合作把 WAG 做成开放标准，需要社区对齐与广泛采用。
- 延续 Claude 平台、Agent 与企业安全。
- 关注 Agent 身份与权限基础设施。

**置顶（不计入 10 条）** · 2026-10-26 10:19 · [原帖](https://x.com/katelyn_lesse/status/2114542280535318557)

> software engineers are going to have to tackle a new set of problems to unlock powerful multiagent systems to solve the world's hardest problems - right now is one of the most interesting moments in history to be an engineer.

软件工程师们即将需要攻克一系列全新难题，才能释放强大多智能体（multiagent）系统的潜力去解决世界上最棘手的问题——现在正是历史上成为一名工程师最有趣的时刻之一。

- **12-09 08:10** · [原帖](https://x.com/katelyn_lesse/status/2130454919081754809) · [图]
> im excited about wag! agent identity is one of the most important problems to solve so that agents can take action securely
>
> our team created wag as an open standard with openai and others because truly solving this requires alignment and broad adoption throughout the community

我很期待 WAG！Agent 身份是让 Agent 安全行动的最重要问题之一。我们团队与 OpenAI 等一起把 WAG 做成开放标准，因为真正解决这个问题需要社区对齐和广泛采用。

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

### Dan Koe（@thedankoe）

**作者总结**

- 想记住更多所学就开始写作，更好的是公开发布。
- 把社交媒体当公开笔记本：最坏被叫白痴，最好建立杠杆、受众与全职研究兴趣的方式。
- 发布《一千万美元一人企业》案例研究，覆盖个人品牌、内容与变现。
- 延续每天 30 分钟学习与创作者经济主题。

**置顶（不计入 10 条）** · [原帖](https://x.com/thedankoe/status/2010751592346030461)
> （无正文）

（置顶帖无正文）

- **12-08 22:00** · [原帖](https://x.com/thedankoe/status/2130301382867509615)
> If you want to remember more of what you learn, start writing. Even better, start posting. Treat your social media account as your public notebook. At worst, someone calls you an idiot. At best, you build leverage, an audience, and a way to study your interests full time.

想记住更多所学，就开始写作；更好的是开始发布。把社交媒体账号当成公开笔记本。最坏不过是有人叫你白痴，最好则能建立杠杆、受众，以及全职研究兴趣的方式。

- **12-09 01:16** · [原帖](https://x.com/thedankoe/status/2130350694678864380) · [卡片]
> I wrote a case study called The Anatomy of a $10 Million One Person Business where I put everything (the important things) I've learned about personal branding, content, and monetization. It's free, but I'll send you emails about Eden in exchange:

我写了一份案例研究《一千万美元一人企业的解剖》，把个人品牌、内容和变现方面学到的重要东西都放进去了。免费，但会交换发送关于 Eden 的邮件。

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

## 抓取失败

无。22 个账号均成功抓取。
