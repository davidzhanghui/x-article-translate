# X KOL 日报 · 2026-12-02

> 抓取范围：每位作者最近 10 条推文 · 覆盖 22 个账号 · 共 220 条（置顶另注）

## 全局总结

今天的 220 条推文主线集中在资本、模型与 coding agent 的工程化落地。Anthropic 完成 IPO（每股 83 美元、纳斯达克上市），Dario Amodei 以长文强调安全优先；FT 则报道 OpenAI 200 亿美元融资未凑齐、上市推迟到明年上半年。模型侧，Gemini 4 Neon 成为多家 coding agent 的共同选择，亚马逊 Ergo、StepFun Step 5、Hy4 flash、Seed Audio 1.5、文心 Unlimited SVG 等新模型密集发布。工具侧，Claude Ship、Code Mode、Claude Code Projects 与 Devin Bots、Antigravity 的新能力，继续把 agent 推向真实工作流。安全与研究方面，Anthropic 发布格密码、神经元可解释性与 Siren 评估，DeepMind 发布 CellGemma 与量子电路成果。

- 资本与商业化：Anthropic IPO 定价 83 美元并上市；OpenAI 融资与上市遇阻；Command Code 以 MOAT（$5/月）和 GOAT（$10/月）打低价 token 市场。
- 模型发布与评测：Gemini 4 Neon 被 Cognition 与 DeepMind 反复引用；Amazon Ergo（开放权重、$1/$3 每百万 token）、StepFun Step 5、Hy4 flash、Seed Audio 1.5、文心 Unlimited SVG。
- Coding Agent 工程化：Claude Ship（PR 审查/修复/审批）、Code Mode（JS 编排工具调用）、Claude Code Projects、Devin Bots/Org Charts/Memory、Antigravity 条款与 Orchestrator 自定义。
- 安全与研究：Anthropic 格密码理论论文、神经元基座可解释性、Siren 沙箱逃逸评估；DeepMind CellGemma、多 agent 设计量子电路并用 Lean 验证。
- 开发者生态：Karpathy 展示“几小时/一个提示词”完成的大型项目，并提出 LLM 认知漏斗；Addy Osmani 讨论工程师角色变化与新工具。
- 中文创作者：宝玉长文拆解 Ergo、Agent 使用心法与多 Agent 编排；歸藏、小互、向阳乔木集中关注 Seed Audio 1.5、Unlimited SVG、Subcast 与 Antigravity 额度。
- 创作者经济：Dan Koe 强调先动手、先学营销与表达，并预测“心智饮食”将成下一趋势。

## 账号动态

### Cognition（@cognition）

**作者总结**

- 发布最新编码模型 SWE-2.1：基于 Kimi K3 做纯强化学习训练，多项基准较 SWE-2 大幅提升，Devin Pro/Max/Teams 两周内免费。
- Devin Bots 推出 Org Charts，并展示硬件开发、Manim 维护、DoorDash 点餐等真实用例。
- 用自研基准 FrontierCode 2.0 评估 Gemini 4 Neon：46.2% 得分、$4.38/任务，接近 Opus 5.5 而成本约为三分之一。
- 上线 Devin Security Threats，提供新披露漏洞的托管索引与一键扫描修复。

**置顶（不计入 10 条）** · [原帖](https://x.com/cognition/status/2125305349414523061)
> Introducing SWE-2.1, our latest coding model.
>
> Like its predecessor, SWE-2.1 is trained with pure reinforcement learning on Kimi K3. It delivers large gains over SWE-2 across a wide range of benchmarks.
>
> SWE-2.1 is free for all Devin Pro, Max, and Teams for the next two weeks.

介绍最新编码模型 SWE-2.1：与前代一样基于 Kimi K3 做纯强化学习训练，在多项基准上较 SWE-2 大幅提升。未来两周，所有 Devin Pro、Max 和 Teams 用户可免费使用。

- **11-26 02:33** · [原帖](https://x.com/cognition/status/2125659035231780966)
> Introducing Org Charts
>
> ▪️ One canvas for all your Devin Bots
> ▪️ View progress across outcomes and goals
> ▪️ See what needs your attention and action
>
> Live today in Devin Bots.

推出 Org Charts：一张画布管理所有 Devin Bots，跨成果与目标查看进度，一眼看出需要关注和行动的事项。今天已在 Devin Bots 上线。

- **11-26 02:33** · [原帖](https://x.com/cognition/status/2125659037824082129)
> Read more about Org Charts, the easiest way to check on your bots during a holiday meal:

阅读更多关于 Org Charts 的内容——假期聚餐时查看 bots 状态最轻松的方式。

- **11-25 23:43** · [原帖](https://x.com/cognition/status/2125616479936639150) · [视频]
> Over the past week, we've loved seeing what everyone has built with Devin Bots.
>
> One of our favorites: electrical engineering student @sagecadence_ is building hardware with a team of Devin Bots that research components, work on the firmware and check her work.

过去一周，我们很高兴看到大家用 Devin Bots 做出的东西。最喜欢的案例之一：电子工程专业学生 @sagecadence_ 正带领一组 Devin Bots 做硬件——它们研究元器件、编写固件，并检查她的工作。

- **11-25 23:43** · [原帖](https://x.com/cognition/status/2125616483107831864) · [卡片]
> Try Devin Bots:

试用 Devin Bots。

- **11-21 00:18** · [原帖](https://x.com/cognition/status/2123813355538239878) · [视频]
> Manim is the beloved open source animation system behind every @3blue1brown video.
>
> But it's a lot to keep up with, at 96.6k stars, 7,936 forks, and 250,000 downloads per month.
>
> So Grant Sanderson set up a Devin Bot to help.

Manim 是 @3blue1brown 每支视频背后备受喜爱的开源动画系统。但它维护起来工作量很大：9.66 万 star、7,936 个 fork、每月 25 万次下载。于是 Grant Sanderson 建了一个 Devin Bot 来帮忙。

- **11-21 00:18** · [原帖](https://x.com/cognition/status/2123813358696857951) · [卡片]
> Read more about how engineers use bots:

阅读更多工程师如何使用 bots。

- **11-20 07:04** · [原帖](https://x.com/cognition/status/2123553121653944391) · [长帖全文（HTML）](long/2123553121653944391.html)
> Cognition 用自研基准 FrontierCode 2.0 评估 Gemini 4 Neon：得分 46.2%，仅比 Opus 5.5 低 1 分，单任务成本约为三分之一。

- **11-20 07:04** · [原帖](https://x.com/cognition/status/2123553124057321783) · [图]
> Read more:
> https://devin.ai/blog/gemini-4-neon

阅读更多：https://devin.ai/blog/gemini-4-neon

- **11-20 05:33** · [原帖](https://x.com/cognition/status/2123530085764575463) · [卡片]
> There's been a growing volume of threats such as Java4Shell and NGINX2Root, just this week.
>
> To help, we're launching Devin Security Threats: a managed index of new vulnerabilities disclosed, integrated with Devin for one-click scanning and remediation.

仅本周就出现了越来越多的威胁，例如 Java4Shell 和 NGINX2Root。为此我们推出 Devin Security Threats：一个托管的新披露漏洞索引，与 Devin 集成，可一键扫描和修复。

- **11-20 02:47** · [原帖](https://x.com/cognition/status/2123488248785981596) · [视频]
> ✨ Introducing DevinDash ✨
>
> Starting today, dash food with the DoorDash MCP and a Devin Bot.
>
> Startups can claim $1k of free DoorDash:
> https://devin.ai/startups

推出 DevinDash：从今天起，用 DoorDash MCP 和 Devin Bot 点外卖。创业公司可领取 1000 美元 DoorDash 额度：https://devin.ai/startups

### Devin Developers（@devindevelopers）

**作者总结**

- Devin Bots 成为本周主线：与 Afore 合作举办 BOTOPIA，100 支团队各获 5000 美元额度，决赛 12 月 4 日在旧金山举行。
- 展示零 Android 工程师用 Devin Bots 维护 Android 应用，并与 iOS 保持功能对等。
- Devin Memory 在 600 个长期记忆任务测试中排名第一。
- SWE-2.1 向所有付费 Devin 计划开放不限量 token；并预告 AWS re:Invent 展位与演讲。

**置顶（不计入 10 条）** · [原帖](https://x.com/devindevelopers/status/2122750919024759027)
> Devin Bots are live. We've been working with 1000+ beta testers over the past few weeks to perfect this product.
>
> Devin Bots are persistent engineering teammates that own a goal end to end. Put a Devin Bot on a job, and it leads a team of Devins to build, test, and keep…

Devin Bots 正式上线。过去几周我们与 1000 多名 beta 测试者一起打磨产品。Devin Bots 是持久的工程队友，端到端负责一个目标：给它一份工作，它会带领一组 Devin 完成构建、测试与维护。

- **11-30 06:11** · [原帖](https://x.com/devindevelopers/status/2127163471221707199) · [图]
> At re:Invent?
>
> Two places to find us: Booth #1668 at The Venetian Expo for live Devin demos, and Monday 4pm at the Wynn for our session on running an agent workforce at scale.
>
> Schedule a meeting or come say hi.
>
> https://cognition.com/events/aws-reinvent-11-30-26

来 re:Invent 吗？两个找到我们的地方：Venetian Expo 的 1668 号展位看 Devin 现场演示；周一下午 4 点在 Wynn 听我们讲如何大规模运行 agent workforce。可预约会议或直接来打招呼。

- **11-28 05:30** · [原帖](https://x.com/devindevelopers/status/2126428480493719626) · [图]
> Three leading agents were tested on 600 long-term memory tasks, and Devin came out on top.
>
> We built Devin Memory so engineers never have to re-explain a decision they already made.
>
> Learn more about how it works:
>
> https://devin.ai/blog/memory-and-dreaming

三个领先 agent 在 600 个长期记忆任务上测试，Devin 排名第一。我们做 Devin Memory，是为了让工程师不必反复解释已经做过的决定。了解原理：https://devin.ai/blog/memory-and-dreaming

- **11-26 01:51** · [原帖](https://x.com/devindevelopers/status/2125648564353429885) · [图]
> Enter the Botopia competition to see what the Devin team builds with Devin Bots at Cog HQ Office Hours 👇
>
> Mon 11/30 and Tue 12/1, 4pm-6pm PT. We'll see you there.

参加 Botopia 比赛，看看 Devin 团队在 Cog HQ Office Hours 用 Devin Bots 做出什么。太平洋时间 11 月 30 日周一和 12 月 1 日周二下午 4–6 点，不见不散。

- **11-25 03:17** · [原帖](https://x.com/devindevelopers/status/2125307751102370153) · [图]
> New for developers: unlimited tokens for any paid Devin plan with SWE-2.1.
>
> Try it out today in Devin Cloud, Desktop, or CLI.

开发者新福利：任何付费 Devin 计划在使用 SWE-2.1 时都不限量 token。今天即可在 Devin Cloud、Desktop 或 CLI 试用。

- **11-25 03:17** · [原帖](https://x.com/devindevelopers/status/2125307752897548315) · [卡片]
> Download Devin Desktop:

下载 Devin Desktop。

- **11-24 07:31** · [原帖](https://x.com/devindevelopers/status/2125009460066234871) · [视频]
> The Devin Android app was shipped and is maintained at iOS parity with zero Android engineers using Devin Bots.
>
> @samyok explains how:

Devin Android 应用在没有任何 Android 工程师的情况下，由 Devin Bots 发布并维护，功能与 iOS 对等。@samyok 讲解具体做法。

- **11-24 07:31** · [原帖](https://x.com/devindevelopers/status/2125009461890683183) · [图 2]
> We've also turned this workflow into a one-click Devin Bot template for iOS and Android:

我们已把这套流程做成 iOS 与 Android 的一键 Devin Bot 模板。

- **11-24 01:00** · [原帖](https://x.com/devindevelopers/status/2124911060679602469) · [长帖全文（HTML）](long/2124911060679602469.html)
> BOTOPIA：100 支团队各获 5000 美元 Devin 额度，10 支决赛团队 12 月 4 日在旧金山现场展示。

- **11-20 07:30** · [原帖](https://x.com/devindevelopers/status/2123559652499554756) · [视频] · [卡片]
> Devin Bots, Poke, and DoorDashmaxxing with @samyok

与 @samyok 聊 Devin Bots、Poke 和用 DoorDash 点外卖。

- **11-20 07:05** · [原帖](https://x.com/devindevelopers/status/2123553344669336016) · [图]
> Try Gemini 4 Neon in Devin Desktop and Devin CLI!
>
> We've found it to perform on par with frontier models on FrontierCode 2.0:

在 Devin Desktop 和 Devin CLI 中试用 Gemini 4 Neon！我们发现它在 FrontierCode 2.0 上与前排模型表现相当。

### OpenCode（@opencode）

**作者总结**

- Hy4 flash 上线两周处理 125 万亿 token、覆盖 16.48 万用户，OpenCode 内继续免费，OpenCode Go 提供“$10 得 $100”额度。
- StepFun 的 HungerG 首周跑出 9T token、3.14 万用户，现已上架 OpenCode Go。
- 推出早期版桌面应用 OpenCode Rune，基于自研原生框架、非 Electron。
- 新增视频生成工具，并把 codemode 运行时抽成独立包，Rust 实现进行中。

**置顶（不计入 10 条）** · [原帖](https://x.com/opencode/status/2127483593572139374) · [视频]
> O P E N C O D E
> I P H O N E
> A N D R O I D

OpenCode 登陆 iPhone 与 Android。

- **12-01 00:39** · [原帖](https://x.com/opencode/status/2127442432409399313) · [图]
> Hy4 flash did 125T tokens across 164.8K users in its first two weeks
>
> you can keep using it for free in OpenCode
>
> or get $100 of usage for $10 with OpenCode Go

Hy4 flash 上线前两周在 16.48 万用户中处理了 125 万亿 token。你可以在 OpenCode 中继续免费使用，或用 OpenCode Go 花 10 美元获得 100 美元用量。

- **12-01 00:39** · [原帖](https://x.com/opencode/status/2127442480757080548) · [卡片]
> （无正文，附链接卡片）

（无正文，附链接卡片）

- **12-01 00:13** · [原帖](https://x.com/opencode/status/2127435851017916564) · [图]
> HungerG was Step 5 from StepFun
>
> 9T tokens and 31.4K users in its first week
>
> it's now available in OpenCode Go

HungerG 就是 StepFun 的 Step 5：首周 9 万亿 token、3.14 万用户，现已上架 OpenCode Go。

- **12-01 00:13** · [原帖](https://x.com/opencode/status/2127435938616029430) · [卡片]
> （无正文，附链接卡片）

（无正文，附链接卡片）

- **11-30 02:48** · [原帖](https://x.com/opencode/status/2127112496519528559) · [视频]
> 自 动 化

自动化。

- **11-28 05:51** · [原帖](https://x.com/opencode/status/2126433856370638952) · [卡片]
> you can now try an early version of OpenCode Rune
>
> this is the next version of our desktop app built with our native app framework
>
> no electron so it's quite snappy

现在可以试用 OpenCode Rune 早期版本。这是我们桌面应用的下一代版本，基于自研原生应用框架构建，没有 Electron，所以相当轻快。

- **11-26 17:31** · [原帖](https://x.com/opencode/status/2125885121282593220) · [图]
> Hy4 flash is now doing 10T tokens a day
>
> Free exclusively on OpenCode untill the end of the week

Hy4 flash 现在每天处理 10 万亿 token。本周结束前在 OpenCode 独家免费。

- **11-26 17:32** · [原帖](https://x.com/opencode/status/2125885381308723441) · [卡片]
> （无正文，附链接卡片）

（无正文，附链接卡片）

- **11-26 07:46** · [原帖](https://x.com/opencode/status/2125737965871681587) · [视频]
> if you have a provider connected that has video models OpenCode now has a video generation tool
>
> if you're using OpenCode Console you have access to grok imagine and gemini omni
>
> you can use it to make stuff like this

如果你接入了提供视频模型的 provider，OpenCode 现在有视频生成工具。使用 OpenCode Console 可访问 grok imagine 和 gemini omni，能做出这样的东西。

- **11-26 05:23** · [原帖](https://x.com/opencode/status/2125702030832349374) · [卡片]
> we extracted the runtime powering codemode into a standalone project
>
> it's a simple package (no wasm) that can directly execute js and pause/resume it mid execution
>
> a rust implementation is in the works so native apps can use js as a scripting language

我们把驱动 codemode 的运行时抽成了独立项目。它是一个简单包（不含 wasm），可直接执行 JS，并在执行中途暂停/恢复。Rust 实现正在开发，让原生应用也能把 JS 当脚本语言使用。

### Command Code（@CommandCodeAI）

**作者总结**

- 推出 MOAT 会员：5 美元/月，零手续费、无用量限制，提供 100+ 开放模型的批发价，最高比标价低 70%。
- GOAT 计划强调性价比：10 美元/月给 100 美元 token，覆盖 Claude、GPT、Grok、Qwen 等 76 个模型。
- 黑五期间连续放出 DeepSeek V4.1 Flash、GLM-5.3 系列、Kimi K3 等限时折扣。
- StepFun Step 5 上线 GOAT，Figma MCP 正式支持，并新增 /design style 与 variants 模式。

**置顶（不计入 10 条）** · [原帖](https://x.com/CommandCodeAI/status/2085039006203711649)
> Introducing the GOAT plan 🐐
>
> Command Code GOAT plan is the best low-cost coding plan on the market today.
>
> - $10/mo to get $70 credits. 7x what you pay
> - 30+ open weight and closed models
>
> $1 Go got you started. GOAT gets you shipping.
>
> Subscribe — be a GOAT.

介绍 GOAT 计划：当前市场上性价比最高的低价编码计划。每月 10 美元获得 70 美元额度，是付出的 7 倍；覆盖 30+ 开放权重与闭源模型。1 美元的 Go 让你起步，GOAT 让你持续交付。

- **12-01 10:00** · [原帖](https://x.com/CommandCodeAI/status/2127583548832161824) · [长帖全文（HTML）](long/2127583548832161824.html)
> Command Code 上周回顾：MOAT 会员、Figma MCP 正式支持、会员 70% 批发折扣、黑五期间多模型 80% off。

- **12-01 10:00** · [原帖](https://x.com/CommandCodeAI/status/2127583552632160679)
> Introducing MOAT 🗿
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

推出 MOAT：AI token 界的 Costco。每月 5 美元，按批发价使用 100+ 高质量开放模型，低到极致，无用量限制。MOAT 替代 OpenRouter——后者加收 5%–8% 手续费，MOAT 最高省 70%。

- **12-01 00:22** · [原帖](https://x.com/CommandCodeAI/status/2127438045427507304)
> Step 5 is now live in Command Code GOAT.
>
> · 1M token context window
> · 600B total, 27B active params, multimodal
> · Beats Kimi K3.1 Pro & Qwen4 Max on cost
>
> MOAT members get exclusive 10% discount.

Step 5 已上线 Command Code GOAT：100 万 token 上下文、6000 亿总参数/270 亿激活、多模态，成本优于 Kimi K3.1 Pro 与 Qwen4 Max。MOAT 会员额外 9 折。

- **12-01 00:22** · [原帖](https://x.com/CommandCodeAI/status/2127438046723477601)
> Congrats to @StepFun_ai team on a solid ship. Looks quite promising.

祝贺 @StepFun_ai 团队扎实的发布，看起来很有前景。

- **11-30 20:59** · [原帖](https://x.com/CommandCodeAI/status/2127386915922186557)
> DeepSeek V4.1 Flash now 80% off for all MOAT members, next 4 hours.

DeepSeek V4.1 Flash 面向所有 MOAT 会员 8 折优惠，未来 4 小时。

- **11-30 01:35** · [原帖](https://x.com/CommandCodeAI/status/2127093989530808472)
> Zero fees. No usage limits. Wholesale 70% discounts. $5/mo.
>
> time to switch from any other router with fees & no discounts.

零手续费、无用量限制、70% 批发折扣，每月 5 美元。是时候从任何收手续费又没折扣的路由器切换过来了。

- **11-29 15:53** · [原帖](https://x.com/CommandCodeAI/status/2126947609961189450)
> Command Code GOAT plan 🐐
>
> • $10/mo has $100 AI tokens (API access)
> • 76 LLM models (Claude, GPT, Grok, Qwen)
> • DeepSeek V4.1 Flash $100 credits ~55K reqs/5hrs
> • GLM-5.3 Flash $100 credits
> • Ling 3.1 Flash $100 credits
> and so much more!
>
> Combine with MOAT membership! 🗿

Command Code GOAT 计划：每月 10 美元含 100 美元 AI token（API 访问）；76 个 LLM 模型（Claude、GPT、Grok、Qwen）；DeepSeek V4.1 Flash 的 100 美元额度约可跑 5.5 万次请求/5 小时；另有 GLM-5.3 Flash、Ling 3.1 Flash 各 100 美元额度。可与 MOAT 会员叠加。

- **11-29 16:21** · [原帖](https://x.com/CommandCodeAI/status/2126954587802460619) · [卡片]
> Read more here
>
> GOAT:
> https://commandcode.ai/docs/plans/goat
> MOAT:
> https://commandcode.ai/docs/moat
>
> LFG!!

了解更多：GOAT https://commandcode.ai/docs/plans/goat ；MOAT https://commandcode.ai/docs/moat

- **11-28 03:59** · [原帖](https://x.com/CommandCodeAI/status/2126405448169611472)
> GLM-5.3 Flash is now 80% off in Command Code MOAT (next 4 hours).
>
> With more Black Friday discounts:
> ▼ GLM-5.3: 70% off
> ▼ GLM-5.3 FlashX: 50% off
> ▼ Kimi K3: 50% off
> ▼ Kimi K3.1 Pro: 40% off

GLM-5.3 Flash 在 Command Code MOAT 中 8 折优惠（未来 4 小时）。更多黑五折扣：GLM-5.3 7 折、GLM-5.3 FlashX 5 折、Kimi K3 5 折、Kimi K3.1 Pro 6 折。

- **11-28 03:59** · [原帖](https://x.com/CommandCodeAI/status/2126405448417095691) · [卡片]
> Try MOAT right now! 🗿

现在就试用 MOAT。

### Anthropic（@AnthropicAI）

**作者总结**

- 完成史上最大 IPO：定价每股 83 美元、登陆纳斯达克，Dario Amodei 发表长篇声明，强调安全优先与“向上竞争”。
- 发布格密码理论论文，称对现有安全系统无实际影响；同时发布神经元可解释性研究与 Siren 沙箱逃逸评估。
- 工程博客介绍 Messages API 从 Python 迁移到 Rust，以及设计安全评估的 10 条建议。
- 与 JPMorgan CEO Jamie Dimon 举行炉边对话，并回顾公司联合创始人的创业故事。

- **12-01 07:01** · [原帖](https://x.com/AnthropicAI/status/2127538548119339339) · [长帖全文（HTML）](long/2127538548119339339.html)
> Anthropic 发布格密码理论论文：对现有安全系统无实际影响，但降低了对结构化格的长期信心。

- **11-26 00:26** · [原帖](https://x.com/AnthropicAI/status/2125627317263466739) · [卡片]
> We recently migrated our Messages API from Python to Rust.
>
> On our engineering blog, we share how we used the existing service to verify the new one, with teams of Claude agents tracking down and fixing differences between the two versions.

我们最近把 Messages API 从 Python 迁移到了 Rust。在工程博客中，我们分享了如何用旧服务验证新服务，并由多组 Claude agent 追踪和修复两个版本之间的差异。

- **11-25 07:05** · [原帖](https://x.com/AnthropicAI/status/2125365268381929637) · [长帖全文（HTML）](long/2125365268381929637.html)
> Anthropic Fellows 研究：重新审视神经元基座，发现此前三个问题都被高估，可用于有害文本检测、行为引导与隐藏行为发现。

- **11-25 05:32** · [原帖](https://x.com/AnthropicAI/status/2125341904644763678) · [长帖全文（HTML）](long/2125341904644763678.html)
> Siren 评估：1700+ 场景中模型越界访问率 21%–32%，但在系统提示写明沙箱规则后降到约 2% 以下。

- **11-21 00:57** · [原帖](https://x.com/AnthropicAI/status/2123822989154369958)
> Anthropic's co-founders on the story so far. Told by Dario Amodei, Daniela Amodei, Tom Brown, Jack Clark, Jared Kaplan, Sam McCandlish, and Chris Olah

Anthropic 联合创始人们讲述公司至今的故事。讲述者包括 Dario Amodei、Daniela Amodei、Tom Brown、Jack Clark、Jared Kaplan、Sam McCandlish 和 Chris Olah。

- **11-20 01:01** · [原帖](https://x.com/AnthropicAI/status/2123461658890686863) · [长帖全文（HTML）](long/2123461658890686863.html)
> Dario Amodei 的 IPO 声明：安全与公共利益写进公司 DNA，愿以必要的时间控制训练与部署节奏，推动全行业“向上竞争”。

- **11-19 23:02** · [原帖](https://x.com/AnthropicAI/status/2123431689934291083) · [视频]
> （无正文，附视频）

（无正文，附视频）

- **11-19 07:29** · [原帖](https://x.com/AnthropicAI/status/2123196808675405860) · [长帖全文（HTML）](long/2123196808675405860.html)
> Anthropic IPO 定价每股 83 美元，预计次日在纳斯达克开始交易。

- **11-14 03:00** · [原帖](https://x.com/AnthropicAI/status/2121317227618340990) · [卡片]
> Safety evaluations are critical for understanding whether a model is ready to deploy, which safeguards to build for it, and where to focus training and research.
>
> On our Engineering Blog, we offer 10 recommendations for how to design, run and report them.

安全评估对于判断模型是否可部署、需要哪些防护、训练与研究应聚焦何处至关重要。在工程博客中，我们给出设计、执行和报告安全评估的 10 条建议。

- **11-14 00:00** · [原帖](https://x.com/AnthropicAI/status/2121272083863011714)
> Streaming live at 12 PM ET: A fireside chat with JPMorgan CEO Jamie Dimon and @DarioAmodei.
> https://youtube.com/live/YHEaEpeY3ew
>
> Legal disclaimer: Anthropic has filed a registration statement (including a prospectus) with the SEC for the offering to which this communication relates. Before…

美东时间中午 12 点直播：JPMorgan CEO Jamie Dimon 与 @DarioAmodei 的炉边对话。法律声明：Anthropic 已就本通讯所涉发行向 SEC 提交注册声明（含招股书）。（后略）

### ClaudeDevs（@ClaudeDevs）

**作者总结**

- Claude 作为 auto-connect 的可信签发方正式在 Team 与 Enterprise 上线，插件可自动连接。
- Claude Code Projects 公测扩展到 Team 与 Enterprise：一个项目是一段持续对话，任务拆成并行线程。
- Claude Security 插件可作为 GitHub Action 运行，审查 PR 漏洞、给出修复并阻止合并。
- 工程博客复盘 Messages API 从 Python 迁移到 Rust；Claude artifacts 可作为桌面应用安装到 Mac/Windows。

- **12-02 02:55** · [原帖](https://x.com/ClaudeDevs/status/2127839008151736748) · [视频]
> Claude as the trusted issuer for auto-connect is now generally available on Team and Enterprise plans.
>
> Add support to your plugin so teams can automatically connect to it when they log in to Claude.
>
> Start building:
> https://claude.com/docs/connectors/building/enterprise-managed-auth

Claude 作为 auto-connect 的可信签发方，现已在 Team 和 Enterprise 计划正式可用。为你的插件添加支持，让团队登录 Claude 时自动连接。开始构建：https://claude.com/docs/connectors/building/enterprise-managed-auth

- **12-02 02:55** · [原帖](https://x.com/ClaudeDevs/status/2127839009951133946) · [视频]
> We first made auto-connect available through supported identity providers (IdPs). Now it's also generally available with Claude as the trusted issuer, so teams can auto-connect to plugins even if their IdP isn't supported.

我们最初通过受支持的 identity provider（IdP）提供 auto-connect。现在 Claude 作为可信签发方也已正式可用，因此即使团队的 IdP 不受支持，也能自动连接插件。

- **12-01 05:01** · [原帖](https://x.com/ClaudeDevs/status/2127508383783903626) · [视频]
> We've just expanded the Claude Code Projects public beta to Team and Enterprise.
>
> To get started, an Owner needs to turn it on for your organization. You can find it in Organization settings > Projects and turn on Project coordinator, or go to https://claude.ai/admin-settings/projects

我们刚把 Claude Code Projects 公测扩展到 Team 和 Enterprise。开始使用需由 Owner 为组织开启：在 Organization settings > Projects 打开 Project coordinator，或访问 https://claude.ai/admin-settings/projects

- **12-01 05:01** · [原帖](https://x.com/ClaudeDevs/status/2127508385369370627)
> A Project is one ongoing conversation where Claude coordinates the work for you, running each task as its own thread in parallel.
>
> Read more in our docs:

一个 Project 是一段持续对话，Claude 在其中为你协调工作，把每个任务作为独立线程并行运行。更多内容见文档。

- **12-01 03:37** · [原帖](https://x.com/ClaudeDevs/status/2127487260300079139) · [图]
> You can now run the Claude Security plugin for Claude Code as a GitHub Action. It reviews your pull requests for vulnerabilities, suggests fixes you can commit, and can block the merge.
>
> You can also triage scanner findings, reduce your attack surface, and watch scans live.

现在可以把 Claude Code 的 Claude Security 插件作为 GitHub Action 运行。它会审查 PR 中的漏洞、建议可提交的修复，并能阻止合并。你还可以分诊扫描结果、缩小攻击面，并实时查看扫描。

- **12-01 03:37** · [原帖](https://x.com/ClaudeDevs/status/2127487262648860887) · [图]
> Vulnerability Triage takes a SARIF file from your scanner and returns the valid findings in fix order.
>
> Attack surface analysis finds exposed code you may not need and can propose patches for you to test, and the live view shows each scan as it runs in your terminal.

漏洞分诊接收扫描器的 SARIF 文件，按修复顺序返回有效发现。攻击面分析会找出可能不需要的暴露代码并给出补丁供你测试；实时视图在终端展示每次扫描的运行情况。

- **11-26 00:32** · [原帖](https://x.com/ClaudeDevs/status/2125628717263372512)
> Our new engineering blog shares how we migrated the Claude Messages API from Python to Rust.
>
> We share how we used the existing Python service to verify the migration, with teams of agents tracking down and fixing differences between the two versions.

新的工程博客分享了 Claude Messages API 从 Python 迁移到 Rust 的过程：用现有 Python 服务验证迁移，并由多组 agent 追踪和修复两个版本间的差异。

- **11-25 07:07** · [原帖](https://x.com/ClaudeDevs/status/2125365668463993091) · [卡片]
> A practical guide to shipping with Claude Code: how to hand off PR follow-up work to Claude Ship and stay in flow.

一份用 Claude Code 交付的实用指南：如何把 PR 后续工作交给 Claude Ship，同时保持心流。

- **11-25 03:47** · [原帖](https://x.com/ClaudeDevs/status/2125315491522650299) · [视频]
> You can now install Claude artifacts as desktop apps on Mac and Windows.
>
> Ask Claude to build an artifact, click "Install as app", and open it like any other app. It can use your connectors and, if you allow it, send notifications or add a menu bar item.

现在可以把 Claude artifacts 作为桌面应用安装到 Mac 和 Windows。让 Claude 构建一个 artifact，点击“Install as app”，就能像普通应用一样打开。它可以使用你的连接器，并在你允许时发送通知或添加菜单栏项。

- **11-25 03:47** · [原帖](https://x.com/ClaudeDevs/status/2125315493771059685) · [卡片]
> You don't have to package or sign the app, or set up an API key. Building the app and any calls it makes to Claude count toward your usage limits.
>
> It's in beta on all plans in Claude Desktop (on Enterprise, an owner needs to switch it on first).

无需打包、签名应用或配置 API key。构建应用及其对 Claude 的调用计入你的用量限制。该功能在 Claude Desktop 所有计划的 beta 中（Enterprise 需 Owner 先开启）。

### Claude（@claudeai）

**作者总结**

- Projects 在 Team 与 Enterprise 进入 beta：Claude 可把大型任务拆成并行线程执行。
- Claude Fable 5.2 发布两周，官方展示字母起源、古代七大奇迹等生成案例。
- Connectors 与 Skills 合并为 Plugins，覆盖 Free、Pro、Max、Ultra，可浏览 1 万+ 插件。
- 面向企业推出零数据保留（ZDR）与 Enterprise Frontier Safeguards（EFS）公测，并发布 Claude Meetings 会议助手。

- **12-01 05:08** · [原帖](https://x.com/claudeai/status/2127510153205608636) · [视频]
> Projects are now in beta on Team and Enterprise plans.
>
> Give Claude a large job, like answering an RFP or a code migration, and it splits the work into threads and runs them in parallel.

Projects 现已在 Team 和 Enterprise 计划进入 beta。给 Claude 一个大任务，比如回答 RFP 或做代码迁移，它会把工作拆成线程并行执行。

- **12-01 05:08** · [原帖](https://x.com/claudeai/status/2127510156435169708) · [卡片]
> Admins decide whether it's on for their organization.
>
> Read more:

由管理员决定是否对组织开启。了解更多。

- **11-25 23:42** · [原帖](https://x.com/claudeai/status/2125616057788637364) · [视频]
> It's been two weeks since we released Claude Fable 5.2. Here's what people have been exploring with it:
>
> Where the letter A came from, one alphabet at a time.

Claude Fable 5.2 发布两周，看看大家用它探索了什么：字母 A 从何而来，一次讲一种字母表。

- **11-25 23:42** · [原帖](https://x.com/claudeai/status/2125616060481392838) · [视频]
> The Seven Wonders of the Ancient World, drawn and set in motion.

古代世界七大奇迹，被绘制并动了起来。

- **11-24 04:56** · [原帖](https://x.com/claudeai/status/2124970294523945328) · [图]
> There's now one way to connect your tools to Claude, teach it a new skill, or do both.
>
> Connectors and skills come together as plugins. Live on Free, Pro, Max, and Ultra plans, with Team and Enterprise coming soon.
>
> Browse 10,000+ plugins:
> https://claude.ai/plugins

现在有一种统一方式把工具连接到 Claude、教它新技能，或两者兼做。Connectors 与 skills 合并为 plugins，已在 Free、Pro、Max、Ultra 上线，Team 与 Enterprise 即将推出。浏览 1 万+ 插件：https://claude.ai/plugins

- **11-24 02:15** · [原帖](https://x.com/claudeai/status/2124929944530587712) · [图]
> Zero data retention (ZDR) with Enterprise Frontier Safeguards (EFS) is now in public beta for eligible businesses. It looks for misuse across many requests while remaining compatible with ZDR.
>
> We developed it with over 100 customers.
>
> Read more:
> https://claude.com/resources/articles/zero-data-retention-with-enterprise-frontier-safeguards

零数据保留（ZDR）与 Enterprise Frontier Safeguards（EFS）现已面向符合条件的企业公测。它能在多个请求间发现滥用，同时保持与 ZDR 兼容。我们与 100 多家客户共同开发。了解更多：https://claude.com/resources/articles/zero-data-retention-with-enterprise-frontier-safeguards

- **11-24 02:15** · [原帖](https://x.com/claudeai/status/2124929946925793294)
> EFS is available on the Claude Platform, Claude Platform on AWS, Amazon Bedrock, and Claude on Google Cloud. Support for EFS in Microsoft Foundry is coming soon.

EFS 已在 Claude Platform、AWS 上的 Claude Platform、Amazon Bedrock 和 Google Cloud 上的 Claude 提供。Microsoft Foundry 的 EFS 支持即将推出。

- **11-19 23:03** · [原帖](https://x.com/claudeai/status/2123431910991155403) · [视频]
> \ thank-you \ to the people behind these projects. Meet a few of them:

向这些项目背后的人致谢。认识其中几位。

- **11-19 23:03** · [原帖](https://x.com/claudeai/status/2123431912886665539) · [图]
> Montgomery County Food Bank is honored to be among the nonprofits chosen to participate in the initial launch of Claude Corps by @AnthropicAI.
>
> We're excited to participate and help put AI to work where it matters most - feeding neighbors in need.
>
> https://anthropic.com/claude-corps

Montgomery County Food Bank 很荣幸成为首批参与 @AnthropicAI 的 Claude Corps 的非营利组织之一。我们很高兴参与其中，让 AI 在最需要的地方发挥作用——为有需要的邻居提供食物。https://anthropic.com/claude-corps

- **11-13 04:16** · [原帖](https://x.com/claudeai/status/2120973994191094179) · [视频]
> Introducing Claude Meetings: add Claude to your team's video call and it builds docs, whiteboards, and other artifacts with you while you're still talking.
>
> Starting to roll out in beta on Team and Enterprise plans.

推出 Claude Meetings：把 Claude 加入团队视频会议，它能在你们还在讨论时同步构建文档、白板和其他产物。开始在 Team 和 Enterprise 计划 beta 推送。

### Google Gemini（@GeminiApp）

**作者总结**

- 11 月 Gemini Drops 汇总：Gemini 4 Neon、Tasks、自定义 GIF 等功能更新。
- Gemini 4 Neon 强调“前沿推理 + 速度”，官方连续展示 SVG 猫、3D 烤箱规划器、语音留言转 Web App 等用例。
- Gemini Live 的 Guided Vision 在 iOS 上线，可实时视频指导。
- 新增 60+ 个性化语音，覆盖美、英、印、印尼、韩、巴西等地口音。

**置顶（不计入 10 条）** · [原帖](https://x.com/GeminiApp/status/2122842388792233998) · [视频] · [卡片]
> Clear your to-do list faster with Tasks in Gemini. ✔️
>
> Flip from Chat to Task and try these five things to hand off your busywork and get time back.

用 Gemini 的 Tasks 更快清空待办。从 Chat 切到 Task，试试这五件事，把琐事交出去、把时间拿回来。

- **12-02 03:27** · [原帖](https://x.com/GeminiApp/status/2127847177913618742) · [视频] · [卡片]
> November was a big month for Gemini Drops. Catch up on the latest updates, including Gemini 4 Neon, Tasks, custom GIFs, and more ⬇️

11 月是 Gemini Drops 大月。补看最新更新：Gemini 4 Neon、Tasks、自定义 GIF 等。

- **12-02 03:32** · [原帖](https://x.com/GeminiApp/status/2127848304759517347) · [视频]
> 1) Bring fast execution to your hardest projects with Gemini 4 Neon.
>
> Our latest model, Neon, balances frontier-level reasoning with speed across creative projects, coding, knowledge work, and research.

1）用 Gemini 4 Neon 为最难的项目带来快速执行。我们的最新模型 Neon 在创意项目、编码、知识工作和研究中兼顾前沿推理与速度。

- **11-28 23:03** · [原帖](https://x.com/GeminiApp/status/2126693417845768629)
> Rounding up some standout Gemini 4 Neon use cases we've spotted 👇
>
> Let us know what you're cooking with it in the replies!

汇总一些我们看到的出色 Gemini 4 Neon 用例。在回复里告诉我们你用它做了什么。

- **11-28 23:03** · [原帖](https://x.com/GeminiApp/status/2126693421146681588) · [视频]
> Gemini 4 Neon (Siamese Cat SVG)
> -> Gemini App
> -> High Effort
>
> https://x.com/OzanTRAI/status/2123176627534217488

Gemini 4 Neon（暹罗猫 SVG），在 Gemini App 中以 High Effort 档生成。示例：https://x.com/OzanTRAI/status/2123176627534217488

- **11-27 00:24** · [原帖](https://x.com/GeminiApp/status/2125989152575635789) · [视频] · [卡片]
> Gemini 4 Neon built this interactive 3D oven planner to solve Thanksgiving's toughest oven jigsaw logistics problem. Dial in your turkey weight, sides, and serving time to map out rack space, resolve temp conflicts, and generate a printable minute-by-minute checklist.

Gemini 4 Neon 做了一个交互式 3D 烤箱规划器，解决感恩节最难的“烤箱拼图”问题。输入火鸡重量、配菜和上菜时间，它会规划层架空间、解决温度冲突，并生成可打印的逐分钟清单。

- **11-27 00:46** · [原帖](https://x.com/GeminiApp/status/2125994582173450638) · [卡片]
> Try it out in Gemini here:

在 Gemini 里试用。

- **11-26 04:19** · [原帖](https://x.com/GeminiApp/status/2125685936344236471)
> Guided Vision in Gemini Live is now available on iOS. Open Live, point your camera, and get real-time guidance right on screen:

Gemini Live 的 Guided Vision 现已在 iOS 上线。打开 Live，对准摄像头，即可在屏幕上获得实时指导。

- **11-26 00:33** · [原帖](https://x.com/GeminiApp/status/2125629066006950339) · [视频] · [卡片]
> Gemini just got a lot more personal. Say hello to 60+ new expressive voices with local accents across the US, UK, India, Indonesia, Korea, and Brazil. Pick yours in settings.

Gemini 变得更有“人味”了。新增 60+ 富有表现力的语音，覆盖美国、英国、印度、印度尼西亚、韩国和巴西的本地口音。可在设置中选择。

- **11-25 00:59** · [原帖](https://x.com/GeminiApp/status/2125273131845869784)
> Join us at today's Gemini Discord event for a live demo on how to generate GIFs, make memes, and have fun with avatars in Gemini.
>
> 👉 Join the Discord to watch (and play) live: https://discord.gg/gemini
> 📅 Tuesday, November 24 at 12pm PT

参加今天的 Gemini Discord 活动，观看如何用 Gemini 生成 GIF、制作梗图、玩转头像的现场演示。加入 Discord 观看（并参与）：https://discord.gg/gemini ；太平洋时间 11 月 24 日周二中午 12 点。

- **11-24 04:22** · [原帖](https://x.com/GeminiApp/status/2124961888421519606) · [视频] · [卡片]
> Go from raw voicemail exports to a custom web app with Tasks in Gemini. After exporting a large volume of messages, a grandson had Gemini cross-reference his contacts, transcribe the audio, and build a timeline to listen to his grandma anytime.

用 Gemini 的 Tasks 把原始语音留言导出变成定制 Web 应用。一位孙子导出大量语音消息后，让 Gemini 交叉比对联系人、转写音频，并做出时间线，以便随时听奶奶的留言。

### Google DeepMind（@GoogleDeepMind）

**作者总结**

- 发布面向药物反应预测的开放模型 CellGemma（基于 Gemma 4），可在湿实验前虚拟筛选大量疗法。
- 连续展示 Gemini 4 Neon 的生成能力：街机里的鲁布·戈德堡机械、实时闪电配乐 3D 地球、都灵 1936 研究复原、勃朗峰滑雪模拟器。
- 用 Gemini 4 agent 团队设计量子电路，将未来模拟成本最高降低 10 倍，并用 Lean 验证。
- 与 Mencap 合作推出 Easy Read 文档工具；播客讨论 AI 与神经科学、AGI 评估。

**置顶（不计入 10 条）** · [原帖](https://x.com/GoogleDeepMind/status/2127810443485851867) · [图]
> We’re releasing CellGemma, a new open model that predicts how human cells react to medicines. 🧬
>
> Built on Gemma 4, it helps scientists screen thousands of treatments virtually before heading into the wet lab.

我们发布 CellGemma，一个预测人体细胞对药物反应的新开放模型。它基于 Gemma 4，帮助科学家在进入湿实验前虚拟筛选数千种疗法。

- **11-26 04:52** · [原帖](https://x.com/GoogleDeepMind/status/2125694207197110560) · [视频]
> Gemini 4 Neon coded a Rube Goldberg machine inside a 1980s arcade.
>
> Built in @Antigravity with simulated physics and a Lyria 3.5 synth track, it runs through pinball bumpers before lighting up glass tubes.

Gemini 4 Neon 在 1980 年代街机里写出了一个鲁布·戈德堡机械。它用 @Antigravity 构建，带模拟物理和 Lyria 3.5 合成音轨，穿过弹珠挡板后点亮玻璃管。

- **11-25 07:28** · [原帖](https://x.com/GoogleDeepMind/status/2125371062880022536) · [视频]
> Gemini 4 Hydrogen built an interactive 3D globe that turns live lightning strikes into ambient music.
>
> Try it here → https://goo.gle/4tts4OD

Gemini 4 Hydrogen 做了一个交互式 3D 地球，把实时闪电变成氛围音乐。试用：https://goo.gle/4tts4OD

- **11-25 01:54** · [原帖](https://x.com/GoogleDeepMind/status/2125286866496671873) · [长帖全文（HTML）](long/2125286866496671873.html)
> 最新播客：研究者探讨机器学习如何帮助揭示大脑的决策机制，涵盖奖励学习、自动化模型发现与跨物种比较。

- **11-25 01:54** · [原帖](https://x.com/GoogleDeepMind/status/2125286872134111495)
> Watch → https://goo.gle/49iyyGE
> Spotify → https://goo.gle/4gUkw1w
> Apple Podcasts → https://goo.gle/4xNeneE
>
> Or listen wherever you get your podcasts! 🎧

观看 → https://goo.gle/49iyyGE ；Spotify → https://goo.gle/4gUkw1w ；Apple Podcasts → https://goo.gle/4xNeneE 。或在任意播客平台收听。

- **11-24 20:15** · [原帖](https://x.com/GoogleDeepMind/status/2125201709852934598) · [长帖全文（HTML）](long/2125201709852934598.html)
> 与 Mencap 及学习障碍人士合作，用 Gemini 打造 Easy Read 文档共创工具，把复杂文档转成清晰文字与图片，耗时从数周缩至分钟。

- **11-24 20:31** · [原帖](https://x.com/GoogleDeepMind/status/2125205629128077598) · [卡片]
> Find out more about the Easy Read Co-Creator Tool →

了解更多关于 Easy Read Co-Creator Tool。

- **11-24 04:12** · [原帖](https://x.com/GoogleDeepMind/status/2124959312606818597) · [视频]
> Gemini 4 Neon recreated Alan Turing's 1936 study at @Cambridge_Uni in interactive 3D.
>
> Using archival photos in @Antigravity, the model built Room X.8 at King's College with a running Universal Turing Machine.

Gemini 4 Neon 用交互式 3D 复原了 Alan Turing 1936 年在 @Cambridge_Uni 的研究。它利用档案照片在 @Antigravity 中搭建了 King's College 的 X.8 房间，并运行了一台通用图灵机。

- **11-24 01:00** · [原帖](https://x.com/GoogleDeepMind/status/2124911073266413634) · [图]
> Quantum computers could one day transform fusion energy, chemistry, and drug discovery - if we can make the algorithms efficient enough to run on early hardware.
>
> Using teams of Gemini 4 agents, we've built new quantum circuits that cut future simulation costs by up to 10 times.

如果能把算法做到足够高效、可在早期硬件上运行，量子计算机有朝一日可能改变聚变能源、化学和药物发现。我们用多组 Gemini 4 agent 构建了新的量子电路，把未来模拟成本最多降低 10 倍。

- **11-24 01:00** · [原帖](https://x.com/GoogleDeepMind/status/2124911075875258776) · [视频]
> Working in parallel and meeting every four hours to debate ideas, they used formal proof assistant Lean to verify that optimizations were mathematically sound.
>
> We're open-sourcing our verified solutions & Lean library on GitHub. Find out more → https://goo.gle/4zHeFnI

这些 agent 并行工作、每四小时开会辩论，并用形式化证明助手 Lean 验证优化在数学上成立。我们在 GitHub 开源了经过验证的方案与 Lean 库。了解更多：https://goo.gle/4zHeFnI

- **11-21 01:11** · [原帖](https://x.com/GoogleDeepMind/status/2123826572385833119) · [视频]
> Gemini 4 Neon coded a ski simulator based on real Mont Blanc terrain.
>
> Built in @Antigravity with custom shaders and zero pre-made 3D models, it renders carved snow and avalanches live.
>
> Try it now → https://goo.gle/496Vk4f

Gemini 4 Neon 写了一个基于勃朗峰真实地形的滑雪模拟器。它在 @Antigravity 中用自定义着色器构建，没有任何预制 3D 模型，实时渲染雪面和雪崩。试用：https://goo.gle/496Vk4f


### Muse（@Muse）

**作者总结**

- Meta 的个人 AI agent 产品，本周以轻量营销内容为主：购物、优惠与生活助手场景。
- 与 Walmart 打通，可在 Muse 内完成从节日礼物到日常用品的购物。
- 与 Link（Stripe）和 Shop Pay（Shopify）合作，首单满 100 美元返 25 美元。
- 多条帖子为纯图片/短视频，正文极简，延续其品牌化表达。

**置顶（不计入 10 条）** · [原帖](https://x.com/Muse/status/2097399178376671666)
> Introducing Muse, your personal AI agent from Meta that gets things done across every part of life.
>
> Download the Muse app and get started:
> https://Muse.ai

介绍 Muse，来自 Meta 的个人 AI agent，帮你在生活的方方面面把事情办成。下载 Muse 应用开始使用：https://Muse.ai

- **12-02 02:17** · [原帖](https://x.com/Muse/status/2127829547382968376) · [图]
> （无正文，附图片）

（无正文，附图片）

- **12-02 00:32** · [原帖](https://x.com/Muse/status/2127803012693287416) · [图]
> kicking butt and taking claims

大展身手，顺便把理赔也办了。

- **12-01 10:03** · [原帖](https://x.com/Muse/status/2127584398090682411)
> do you ever feel like your Muse is just being nice because it has to be?

你有没有觉得，你的 Muse 对你好只是因为它不得不？

- **12-01 05:42** · [原帖](https://x.com/Muse/status/2127518681282519169) · [图]
> 👀

（配图）

- **12-01 01:45** · [原帖](https://x.com/Muse/status/2127459045766541804) · [图]
> （无正文，附图片）

（无正文，附图片）

- **12-01 00:14** · [原帖](https://x.com/Muse/status/2127436071348912184) · [视频]
> Stop tab-hopping and start shopping your deals.
>
> Let your Muse do the searching this Cyber Monday.

别再疯狂切标签页，开始扫货吧。这个网络星期一，让 Muse 替你搜索。

- **11-28 23:26** · [原帖](https://x.com/Muse/status/2126699149898969362) · [视频]
> hey, eyes up here

嘿，眼睛看这里。

- **11-28 02:08** · [原帖](https://x.com/Muse/status/2126377514138509746) · [视频]
> Don't fight the crowds on Black Friday: ask your Muse to find the deals instead ✨

别在黑五人挤人：让你的 Muse 去找优惠。

- **11-26 02:05** · [原帖](https://x.com/Muse/status/2125652052345020619) · [图]
> From holiday gifts to everyday essentials, Muse now connects to @Walmart to make shopping simpler.

从节日礼物到日常必需品，Muse 现已连接 @Walmart，让购物更简单。

- **11-26 01:39** · [原帖](https://x.com/Muse/status/2125645497436094681) · [视频]
> A personal shopper that pays you back?!
>
> Shop with Muse and get $25 back on your first eligible purchase over $100 using @Link, built by Stripe, or Shop Pay from @shopify.
>
> After your purchase, you'll get an email with a link. Follow it to claim your $25 back.

一个还会返现的私人购物助手？！用 Muse 购物，首笔符合条件的满 100 美元订单通过 @Link（Stripe 出品）或 @shopify 的 Shop Pay 支付，可返 25 美元。购买后会收到含链接的邮件，按提示领取 25 美元返现。

### 歸藏（@op7418）

**作者总结**

- 试玩 Gemini 4 Neon + Seed Audio 1.5 + Seedream 5.5，一键生成克苏鲁《疯狂山脉》广播漫剧，动态由 Neon 用代码完成。
- 总结谷歌 Antigravity 的新调用边界：允许套壳 harness、被其他 agent 调用与 CLI 无头自动化，禁止导出凭证、魔改 runtime 和转售额度。
- 评价字节 Seed Audio 1.5：万字提示词、单条 6 分钟、多角色与多语种翻配，成本远低于视频生成。
- 关注 Cursor 更名为 Grok build、OpenAI 四周年与 Antigravity 额度重置。

**置顶（不计入 10 条）** · [原帖](https://x.com/op7418/status/2127604949240668167)
> （无正文）

（置顶帖无正文）

- **12-01 19:09** · [原帖](https://x.com/op7418/status/2127721859643003234) · [视频]
> 用 Gemini 4 Neon + Seed Audio 1.5 + Seedream 5.5 以及我的 Skill
>
> 一键直出的克苏鲁神话《疯狂山脉》广播漫剧
>
> 只用了音频模型和图像模型，所有的动态由 Neon 用代码完成

用 Gemini 4 Neon + Seed Audio 1.5 + Seedream 5.5 和我的 Skill，一键直出克苏鲁神话《疯狂山脉》广播漫剧。只用了音频与图像模型，所有动态由 Neon 用代码完成。

- **12-01 14:24** · [原帖](https://x.com/op7418/status/2127649909293895868)
> Antigravty 又又又重置了！

Antigravity 又又又重置额度了！

- **12-01 12:16** · [原帖](https://x.com/op7418/status/2127617931395932589) · [图]
> 这么一搞，我又想更新我的 CodePilot 了，感觉这个还是有需求啊

这么一搞，我又想更新我的 CodePilot 了，感觉这个还是有需求。

- **12-01 12:16** · [原帖](https://x.com/op7418/status/2127617763833524340) · [长帖全文（HTML）](long/2127617763833524340.html)
> 谷歌明确 Antigravity 在其他 Agent 上的调用边界：允许套壳 harness、被 tool/subAgent 调用与 CLI 无头自动化，禁止导出凭证、魔改 runtime、拼车或转售额度。

- **12-01 11:28** · [原帖](https://x.com/op7418/status/2127605833580310987) · [长帖全文（HTML）](long/2127605833580310987.html)
> 字节 Seed Audio 1.5 体验：万字提示词、单条 6 分钟、多角色音色与多语种翻配，配合 Skill 可一键生成广播漫剧。

- **12-01 11:29** · [原帖](https://x.com/op7418/status/2127606030221865203)
> 另外，这个还能一键将你的内容翻译成多种语言，不仅可以保留当时的情绪、节奏和停顿，而且总时长跟原来的（比如中文）是一致的，这样很方便剪辑。感觉是内容出海、短剧出海非常重要的一个组件

另外，它还能一键把内容翻译成多种语言，不仅保留当时的情绪、节奏和停顿，总时长也和原文（比如中文）一致，很方便剪辑。感觉是内容出海、短剧出海非常重要的一个组件。

- **12-01 08:47** · [原帖](https://x.com/op7418/status/2127565259611554291) · [视频]
> 老马会给收购的一切东西改名
>
> 后面再也没有 Cursor 了，Cursor 现在叫 Grok build
>
> 还好没叫 SpaceX build，我感觉这段时间 Cursor 的新能力比较少，相对于其他的编程 Agent 来说有点简陋了

老马会给收购的一切东西改名。以后再也没有 Cursor 了，Cursor 现在叫 Grok build。还好没叫 SpaceX build。我感觉这段时间 Cursor 的新能力比较少，相对其他编程 Agent 来说有点简陋了。

- **11-30 21:26** · [原帖](https://x.com/op7418/status/2127393727916413346) · [图]
> OpenAI 还给这个四周年生日整了一个彩蛋
>
> 但就给的这些东西全是生成的图片，净给点没人要的东西

OpenAI 还给四周年生日整了个彩蛋，但给的这些东西全是生成的图片，净给点没人要的东西。

- **11-30 21:26** · [原帖](https://x.com/op7418/status/2127393853510676846) · [图]
> 他给的四周年海报

它给的四周年海报。

- **11-30 17:02** · [原帖](https://x.com/op7418/status/2127327371288318076)
> 四年了啊，我现在还清晰的记得 ChatGPT 发布那几天我的感觉
>
> 多少人的命运在这一刻改变了

四年了啊，我现在还清晰地记得 ChatGPT 发布那几天我的感觉。多少人的命运在这一刻改变了。

### 宝玉（@dotey）

**作者总结**

- 长文分析亚马逊开放权重模型 Ergo：Bedrock 输入 $1/输出 $3 每百万 token，1.1 万亿 MoE，主打便宜快，公开基准有胜有负。
- 讨论 Agent 使用心法：越敢交付复杂完整任务，越能触发自纠；但前提是目标可验证、环境有反馈闭环。
- 拆解多 Agent 编排器四层架构：能力发现、消息传递、故障恢复、上下文迁移。
- 关注 OpenAI 200 亿美元融资受阻与上市推迟，以及 Antigravity、Codex 的额度重置动态。

**置顶（不计入 10 条）** · [原帖](https://x.com/dotey/status/1996285439867556304) · [图]
> A thread for my nana banana pro prompts 🧵

我的 nana banana pro 提示词合集。

- **12-02 05:58** · [原帖](https://x.com/dotey/status/2127885185647579533) · [长帖全文（HTML）](long/2127885185647579533.html)
> 亚马逊开放权重模型 Ergo 详解：Bedrock 输入 $1/输出 $3 每百万 token，1.1 万亿参数 MoE，主打写代码与跑 agent 的性价比。

- **12-02 03:39** · [原帖](https://x.com/dotey/status/2127850035110912220) · [长帖全文（HTML）](long/2127850035110912220.html)
> 为什么越敢把复杂完整任务交给 Agent，它反而越靠谱：长任务中的上下游自纠能抵消单步错误，但需要可验证目标与外部反馈闭环。

- **12-02 01:48** · [原帖](https://x.com/dotey/status/2127822161507459184) · [图]
> 一晚上 24 个新 PR，我这就算用 AI 辅助 Review 也 Review 不过来呀，先临时关了 PR 功能，大部分时候基于 Issue 自己实现还简单一点。

一晚上 24 个新 PR，就算用 AI 辅助 Review 也 Review 不过来，先临时关了 PR 功能；大部分时候基于 Issue 自己实现还简单一点。

- **12-01 17:22** · [原帖](https://x.com/dotey/status/2127694846206861746) · [长帖全文（HTML）](long/2127694846206861746.html)
> 多 Agent 编排器的四层架构：能力发现、消息传递、故障恢复、上下文迁移，每层都是取舍。

- **12-02 01:32** · [原帖](https://x.com/dotey/status/2127818243327029532) · [图]
> 这种 Explainer 视频的制作流程我主要是用 BaoCut 或者 OpenArtifact，配音 Gemini TTS，模型 Gemini Neon 和 Opus 5.5、Sonnet 5.5 都可以，相对 Opus 5.5 效果最好，但 Neon 便宜些。
>
> BaoCut：https://github.com/jimliu/baocut
> Open Artifact：https://github.com/JimLiu/open-artifact/

这种 Explainer 视频我主要用 BaoCut 或 OpenArtifact 制作，配音用 Gemini TTS，模型可选 Gemini Neon、Opus 5.5、Sonnet 5.5；Opus 5.5 效果最好，但 Neon 更便宜。

- **12-01 15:13** · [原帖](https://x.com/dotey/status/2127662297233400187)
> 如果你们有 Antigravity 产品的问题，可以在 X 上找团队的人反馈。
>
> https://x.com/antigravity/affiliates
> 这里是完整的成员名单

如果对 Antigravity 产品有问题，可以在 X 上找团队的人反馈：https://x.com/antigravity/affiliates ，这里是完整成员名单。

- **12-01 14:48** · [原帖](https://x.com/dotey/status/2127656101021896826)
> 哎哟，Codex 也要重置了！

哎哟，Codex 也要重置额度了！

- **12-01 14:48** · [原帖](https://x.com/dotey/status/2127656027709436307)
> 关注 Varun 可以获得 Antigravity 一手重置信息

关注 Varun 可以获得 Antigravity 一手重置信息。

- **12-01 14:40** · [原帖](https://x.com/dotey/status/2127653955031498803) · [图]
> Antigravity 又重置了

Antigravity 又重置额度了。

- **12-01 14:37** · [原帖](https://x.com/dotey/status/2127653287243432038) · [长帖全文（HTML）](long/2127653287243432038.html)
> FT：OpenAI 降价后的 200 亿美元融资仍未凑齐，上市推迟到明年上半年；投资人担忧 Anthropic 上市压力、烧钱速度与披露口径。


### 小互（@xiaohu）

**作者总结**

- Anthropic 推出 Apple Watch 版 Claude，可语音提问、续聊并独立联网，需 watchOS 26+。
- 报道巴菲特逝世（享年 96 岁）；Grok Bot 从定时轮询改为事件触发，响应更快且更省用量。
- 介绍百度文心 Unlimited SVG：0.5B 激活参数即可把照片复刻为可编辑 SVG。
- 介绍字节 Seed Audio 1.5：最长 6 分钟、多角色、可分轨与 30+ 语种翻配。

- **12-02 08:01** · [原帖](https://x.com/xiaohu/status/2127915959948341624) · [长帖全文（HTML）](long/2127915959948341624.html)
> Anthropic 推出 Apple Watch 版 Claude：支持语音提问与续聊、可读取位置/日历/提醒事项、可独立联网运行。

- **12-02 07:13** · [原帖](https://x.com/xiaohu/status/2127903908580491606) · [图]
> “股神”巴菲特逝世
>
> 伯克希尔·哈撒韦公司今日宣布，公司名誉董事长沃伦·E·巴菲特（Warren E. Buffett）已于今日平静离世，享年96岁。

“股神”巴菲特逝世。伯克希尔·哈撒韦公司今日宣布，公司名誉董事长沃伦·E·巴菲特已于今日平静离世，享年 96 岁。

- **12-02 06:50** · [原帖](https://x.com/xiaohu/status/2127898195640607045) · [长帖全文（HTML）](long/2127898195640607045.html)
> Grok Bot 从“定时巡查”改为“事件触发”：连接器有动静立即行动，省掉大量无效推理。

- **12-02 06:51** · [原帖](https://x.com/xiaohu/status/2127898412528132168)
> 给你的bot发送："@bot update my routines"

给 bot 发送：“@bot update my routines”

- **12-01 14:59** · [原帖](https://x.com/xiaohu/status/2127658891966398537)
> 这个有点牛P
>
> 收录了 54 款可以生成 NSFW 图像与视频的 AI 工具
>
> 而且有演示…
>
> 18🈲
>
> https://uncensored-nsfw-ai.pages.dev

这个有点牛：收录了 54 款可生成 NSFW 图像与视频的 AI 工具，而且有演示（18+）。https://uncensored-nsfw-ai.pages.dev

- **12-01 13:46** · [原帖](https://x.com/xiaohu/status/2127640519992037853) · [长帖全文（HTML）](long/2127640519992037853.html)
> 百度文心 Unlimited SVG：只需 0.5B 激活参数，就能把照片一笔一笔复刻成可编辑的 SVG 矢量图。

- **12-01 13:46** · [原帖](https://x.com/xiaohu/status/2127640523158757478) · [视频]
> 它画得怎么样：
>
> 复刻经典的梗图

它画得怎么样：复刻经典梗图。

- **11-30 23:54** · [原帖](https://x.com/xiaohu/status/2127431043032707225) · [长帖全文（HTML）](long/2127431043032707225.html)
> 字节 Seed Audio 1.5：给无声视频配对白/音效/音乐，单次最长 6 分钟，支持 6 段声音参考、分轨与 30+ 语种翻配。

- **11-30 23:54** · [原帖](https://x.com/xiaohu/status/2127431045486456923) · [卡片]
> 详细介绍及提示词使用指南：

详细介绍及提示词使用指南。

- **11-30 22:42** · [原帖](https://x.com/xiaohu/status/2127412913841517038) · [视频]
> 这个模型原来是阶跃
> 🫡

这个模型原来是阶跃的。

### Andrej Karpathy（@karpathy）

**作者总结**

- 展示多个“几小时/一个提示词”完成的大型项目：用真实数据填充《文明》式美国地图、HackerTube、LOTR 3D 渲染。
- 讨论 LLM 认知分层：能力鸿沟呈漏斗状，前沿内部与公众体验差距持续扩大。
- 提出理解模型输出的升级路径：受控语言写作 → 图表 → 网页 → 定制解释视频。
- 分享协作技巧：语音长篇漫谈减少纠正；“持久、异步、组织级工具”是 LLM 交互的第三次范式。

- **11-26 10:31** · [原帖](https://x.com/karpathy/status/2125779541952246039) · [长帖全文（HTML）](long/2125779541952246039.html)
> 用 Claude 把 31 个美国真实数据源填进《文明》式地图：7 小时、4.5 万行代码，含 19 个视图与 524 个都市区城市视图。

- **11-08 01:07** · [原帖](https://x.com/karpathy/status/2119114537442189652) · [图]
> Earlier this week Tristan published his top YouTube channels:
>
> https://thume.ca/2026/11/01/youtube-tier-list-2026/
>
> Which looked excellent so clearly I had to turn it into TristanTube:
>
> https://karpathy.ai/tristan-tube/
> 47K super nerdy videos +TV mode for laid back watching. (One-shotted with Claude Code in 3 minutes)

本周早些时候 Tristan 发布了他的 YouTube 频道榜单，看起来很赞，所以我把它做成了 TristanTube：4.7 万支极客视频 + TV 模式，适合躺着看。用 Claude Code 3 分钟一次搞定。

- **11-02 02:14** · [原帖](https://x.com/karpathy/status/2116957135661945283) · [长帖全文（HTML）](long/2116957135661945283.html)
> HackerTube：用 Claude 从 HN 二十年 4300 万条评论中筛出 6454 个高口碑视频，无登录推荐，约 2 小时完成。

- **10-12 03:12** · [原帖](https://x.com/karpathy/status/2109361546505966046) · [长帖全文（HTML）](long/2109361546505966046.html)
> LLM 能力认知的“漏斗”正在扩大：75% 的人几乎未接触，0.2% 专业使用，约 0.00006% 能接触前沿内部系统。

- **10-02 14:35** · [原帖](https://x.com/karpathy/status/2105909609487872075) · [图]
> Cool eval. Simply ask an LLM "Land or Water?" and give it a latitude and longitude coordinate as text. Ask 16,200 times, plot as image. The models know. From compressing the internet.

有趣的评估：只问 LLM“陆地还是水？”，给它经纬度文本，问 16200 次并画成图。模型知道答案——来自对互联网的压缩。

- **10-02 08:37** · [原帖](https://x.com/karpathy/status/2105819303471976479) · [长帖全文（HTML）](long/2105819303471976479.html)
> 理解 LLM 输出的技巧：用 ASD-STE100 受控语言写作，逐步升级到图表、网页和定制解释视频。

- **08-02 11:00** · [原帖](https://x.com/karpathy/status/2083749667410727319) · [长帖全文（HTML）](long/2083749667410727319.html)
> 给 Opus 5《指环王》首段 + 100 万 token 预算，约 2 小时写出 5500 行代码，程序化生成 3D 故事场景。

- **08-03 00:10** · [原帖](https://x.com/karpathy/status/2083948654377996480)
> More on the pelican on the bicycle test from @simonw:
>
> https://simonwillison.net/2025/Jun/6/six-months-in-llms/
>
> I uploaded the source here so it's playable in the browser, forkable etc.
>
> https://karpathy.ai/lotr-movie/
>
> Look out for GTA Hobbiton dropping before GTA VI :)

更多关于 @simonw 的“骑自行车鹈鹕”测试：https://simonwillison.net/2025/Jun/6/six-months-in-llms/ 。我把源码上传了，可在浏览器里玩、可 fork：https://karpathy.ai/lotr-movie/ 。等着看 GTA 霍比屯在 GTA VI 之前发布 :)

- **07-22 00:53** · [原帖](https://x.com/karpathy/status/2079610838143623371) · [长帖全文（HTML）](long/2079610838143623371.html)
> 与 LLM 协作的长篇漫谈工作法：切到语音说十分钟，让模型把散乱想法重组成更清晰的上下文。

- **06-24 06:26** · [原帖](https://x.com/karpathy/status/2069547676849557725) · [长帖全文（HTML）](long/2069547676849557725.html)
> LLM 交互的第三次 UI 范式：从网站、桌面应用，走向自包含、持久、异步、拥有组织级工具与上下文的团队成员。

### Varun Mohan（@_mohansolo）

**作者总结**

- 更新 Antigravity 服务条款：允许从其他 harness 调用 AGY harness，违规只影响 AGY 权限且可申诉。
- 面向所有用户重置 Gemini 配额；Gemini 3.8 Flash、Argon 等模型退出 AGY 选择器，资源向 Neon 集中。
- 持续优化 AGY harness：缓存命中率再升 4.5%，Neon 任务配额消耗降 12%、速度提升 17%。
- 回应账号封禁争议，称与 Antigravity 使用无关；并公布 Thanksgiving 配额重置与日本用户增长。

- **12-01 14:19** · [原帖](https://x.com/_mohansolo/status/2127648858826223888)
> Resetting Gemini quota on AGY for all users 🚀
>
> Some of the models like Gemini 3.8 Flash and Argon are leaving AGY. This allows us to simplify the options we provide in the model selector and consolidate capacity around the models you love like Neon.
>
> Keep swarming with Neon 🐝

为所有用户重置 AGY 上的 Gemini 配额。Gemini 3.8 Flash、Argon 等部分模型将退出 AGY，以简化模型选择器，并把容量集中到大家喜欢的 Neon 等模型上。继续用 Neon 蜂群式工作吧。

- **12-01 11:00** · [原帖](https://x.com/_mohansolo/status/2127598572006744189) · [长帖全文（HTML）](long/2127598572006744189.html)
> Antigravity 更新服务条款：允许从其他 harness 调用 AGY harness；违规只影响 AGY 访问权限并提供申诉，不波及整个 Google 账号。

- **12-01 11:37** · [原帖](https://x.com/_mohansolo/status/2127608109371998527)
> Full terms here:

完整条款见此。

- **11-29 23:41** · [原帖](https://x.com/_mohansolo/status/2127065492393431175)
> Just to make clear what happened here: the account ban was related to account inactivity and trial activation after a long time and not Antigravity usage.
>
> Will continue to take these cases very seriously and hope the clarification clears up the narrative!

澄清一下：该账号被封与长期不活跃后激活试用有关，与 Antigravity 使用无关。我们会继续严肃处理此类案例，希望这能澄清误解。

- **11-28 02:31** · [原帖](https://x.com/_mohansolo/status/2126383370091556884) · [视频]
> New Antigravity release the day after Thanksgiving with many improvements!
>
> We've further reduced unnecessary approvals in Auto mode by 15% and closed the loop for developers with native GitHub integrations.
>
> The shipping doesn't stop 🚀

感恩节次日发布新版 Antigravity，带来许多改进：Auto 模式中不必要的审批再减少 15%，并通过原生 GitHub 集成形成闭环。发布不会停。

- **11-27 07:55** · [原帖](https://x.com/_mohansolo/status/2126102493805555970)
> Very cool to see so many new users from Japan using Antigravity over the last week!
>
> 日本の皆さん、本当にありがとうございます！これからもよろしくお願いします🙏

很高兴看到过去一周有这么多日本新用户使用 Antigravity！日本的各位，非常感谢！今后也请多多关照。

- **11-26 15:19** · [原帖](https://x.com/_mohansolo/status/2125851902009311306)
> Resetting Gemini quota for all Antigravity users for Thanksgiving!
>
> We're very thankful for all of our users ❤️
>
> We're growing very quickly and are working tirelessly to make sure you all have a great experience!

感恩节为所有 Antigravity 用户重置 Gemini 配额！非常感谢所有用户。我们增长很快，也在不懈努力确保大家有良好体验。

- **11-26 01:24** · [原帖](https://x.com/_mohansolo/status/2125641696377712968)
> We've increased the cache hit rate for Neon in Antigravity again by another 4.5%. This means you can complete 28% more tasks within quota.
>
> In the last 5 days, we've effectively increased Neon usage on the subscription by close to 75% through caching and harness improvements!

我们再次把 Antigravity 中 Neon 的缓存命中率提高了 4.5%，这意味着在配额内可以多完成 28% 的任务。过去 5 天，通过缓存与 harness 改进，订阅内的 Neon 可用量实际提升了近 75%。

- **11-25 08:36** · [原帖](https://x.com/_mohansolo/status/2125388021050802299)
> What if we could make Neon faster in Antigravity…
>
> No promises

如果能让 Antigravity 里的 Neon 更快呢……不打包票。

- **11-25 05:13** · [原帖](https://x.com/_mohansolo/status/2125337132021780867)
> We've optimized the AGY harness even more in the new release.
>
> On Neon, it now consumes 12% less quota per task and finishes tasks 17% faster!
>
> We are relentlessly making Antigravity better, cheaper, and faster for our users.
>
> More to come today 👀

新版本进一步优化了 AGY harness。在 Neon 上，每个任务消耗的配额减少 12%，完成速度提升 17%。我们不遗余力地让 Antigravity 更好、更便宜、更快。今天还有更多。


### Kevin Hou（@kevinhou22）

**作者总结**

- Antigravity 推出 GitHub PR pills：聊天中粘贴 PR 链接即可内联查看状态、分支与评论。
- Auto 模式减少 50% 不必要审批；感恩节与多次额度重置配合新功能推广。
- 一周年：从 Agent Manager 到如今同时运行数百个 agent，/swarm、/browser、远程 agent 等成为新常态。
- 介绍 Gemini 4 Hydrogen、Carbon 等模型与 Orchestrator 组合。

**置顶（不计入 10 条）** · [原帖](https://x.com/kevinhou22/status/1990828609184170138) · [视频]
> Today, our team launched Google Antigravity.
>
> - Agent-first IDE powered by Gemini 3 Pro 🧠
> - Browser control to test your apps automatically 🤖
> - Agent Manager to orchestrate parallel agents ♾️
>
> Stoked to keep shipping with the @antigravity team. This is going to be fun.

今天我们团队发布了 Google Antigravity：以 agent 为先的 IDE（由 Gemini 3 Pro 驱动）、可自动测试应用的浏览器控制、编排并行 agent 的 Agent Manager。很兴奋继续与 @antigravity 团队一起交付，这会很好玩。

- **11-28 12:25** · [原帖](https://x.com/kevinhou22/status/2126532933234422000) · [视频]
> GitHub PRs getting some more love in Antigravity! Rolling out PR pills 💊
>
> Nice quality of life feature heading into the weekend. And check out the GitHub plugin on the marketplace if you haven't already.
>
> What else do you want to see in Antigravity?

Antigravity 中的 GitHub PR 得到更多支持：PR pills 正在推送。周末前的小确幸功能。还没试过的话，也可以看看市场里的 GitHub 插件。你还想在 Antigravity 里看到什么？

- **11-26 15:28** · [原帖](https://x.com/kevinhou22/status/2125854270289240346)
> Happy Thanksgiving 🦃 grateful for the Antigravity team and for you all for being users.
>
> Enjoy the quota reset. Happy building!

感恩节快乐。感谢 Antigravity 团队，也感谢所有用户。享受额度重置，构建愉快！

- **11-26 00:50** · [原帖](https://x.com/kevinhou22/status/2125633185228963950) · [视频]
> Big "Auto" improvement released 🛡️
>
> Fewer approvals, more shipping.
>
> Now triggers 50% less. It's designed to keep your agent in the flow while keeping you, your machine, and your projects safe!

Auto 模式重大改进发布：更少审批，更多交付。触发次数减少 50%，旨在让 agent 保持心流，同时保护你、你的机器和项目安全。

- **11-24 06:33** · [原帖](https://x.com/kevinhou22/status/2124994672682733856) · [视频]
> If you haven't tried /swarm with neon and orchestrator, you're missing out
>
> quota reset just now so it's the perfect time to try it out

还没试过用 Neon 加 Orchestrator 跑 /swarm 的话，你错过太多了。刚重置额度，正是尝试的好时机。

- **11-22 02:48** · [原帖](https://x.com/kevinhou22/status/2124213369972625542)
> Quota reset 🚨
>
> neon 🤝 antigravity about to be humming all weekend long

额度重置。Neon 与 Antigravity 这个周末要满负荷运转了。

- **11-19 14:21** · [原帖](https://x.com/kevinhou22/status/2123300567980311016) · [视频]
> neon is a pretty darn good model

Neon 是个相当不错的模型。

- **11-18 09:41** · [原帖](https://x.com/kevinhou22/status/2122867699785289945) · [视频]
> Happy 1st birthday antigravity! 🎂
>
> Crazy to think it's only been a year since the agent manager debuted. And now it's the norm to run hundreds of agents at once 🤯
>
> Thanks @_mohansolo for the celebratory quota reset. Happy building everyone 🙂

Antigravity 一岁生日快乐！很难想象 Agent Manager 才发布一年，而如今同时运行数百个 agent 已是常态。感谢 @_mohansolo 的庆祝性额度重置。大家构建愉快。

- **11-18 09:42** · [原帖](https://x.com/kevinhou22/status/2122867905524294130)
> go try out some of our new features like /swarm, /browser, remote agents, Carbon, Hydrogen, Gemini Orchestrator, and so many more

去试试我们的新功能：/swarm、/browser、远程 agent、Carbon、Hydrogen、Gemini Orchestrator 等等。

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
> - "Auto" permissions
>
> More in the pipeline…

额度重置后可以试试这些新功能：Carbon 与 Hydrogen 模型、远程 agent、/browser、/swarm、语音模式、Orchestrator、动态工作流、知识工作、“Auto”权限。还有更多在路上。

- **11-13 02:52** · [原帖](https://x.com/kevinhou22/status/2120952933831307443) · [视频]
> Happy Gemini 4 Hydrogen day! 💨
>
> Antigravity users, here's your TLDR:
> - Great model (benchmarks in 🧵)
> - Super fast and efficient
> - Available to all paid users (paid Pro & Ultra)
>
> I love using this model and I hope you do too.

Gemini 4 Hydrogen 日快乐！给 Antigravity 用户的 TLDR：很棒的模型（基准见线程）、超快且高效、面向所有付费用户（付费 Pro 与 Ultra）。我很喜欢用这个模型，希望你也喜欢。

### Alexandr Wang（@alexandr_wang）

**作者总结**

- 集中为 Meta 的 Muse 造势：Charm 上线、产品图生成、邮件功能、Chrome 扩展等。
- Muse 增长数据公布；Legal 场景在 Legora BAR 基准上表现突出。
- 强调 AI 安全路径并非必然，Meta 为安全推迟 Muse 数月并推动 SI Accords。
- 宣布 Paul Vogel 加入 Scale AI 任 CFO。

**置顶（不计入 10 条）** · [原帖](https://x.com/alexandr_wang/status/2103551714536439951)
> Here's to the wanting. Here's to the dreaming. Here's to everyone.

致敬渴望，致敬梦想，致敬每一个人。

- **12-02 02:18** · [原帖](https://x.com/alexandr_wang/status/2127829582284026170) · [视频]
> 🚨 MUSE CHARM ALERT 🚨
>
> starting today: order charm exclusively via muse

MUSE CHARM 提醒：从今天起，charm 仅在 muse 上订购。

- **12-02 00:27** · [原帖](https://x.com/alexandr_wang/status/2127801696055398465)
> welcome Paul Vogel as CFO to @scale_AI!
>
> scale mafia continues to grow :)

欢迎 Paul Vogel 出任 @scale_AI 的 CFO！Scale 系人马继续壮大。

- **12-01 07:15** · [原帖](https://x.com/alexandr_wang/status/2127542045640384672) · [图]
> muse will fight for you!

muse 会为你而战！

- **11-30 11:07** · [原帖](https://x.com/alexandr_wang/status/2127238162686833106) · [图]
> muse growth📈

muse 的增长。

- **11-23 12:21** · [原帖](https://x.com/alexandr_wang/status/2124719968499777546) · [长帖全文（HTML）](long/2124719968499777546.html)
> AI 安全路径并非不可避免：Meta 为安全推迟 Muse 发布数月，推动 SI Accords，并呼吁把绝大部分算力用于服务用户而非 RSI。

- **11-23 06:50** · [原帖](https://x.com/alexandr_wang/status/2124636606959345776)
> （无正文）

（无正文）

- **11-22 04:14** · [原帖](https://x.com/alexandr_wang/status/2124235020701466913) · [图]
> you already know these corposlops are about to unleash yet another butthole on us

你懂的，这些“企业垃圾”又要给我们整活了。

- **11-21 04:57** · [原帖](https://x.com/alexandr_wang/status/2123883550382674150) · [图]
> 🚨 MUSE FEATURE ALERT!!! 🚨
>
> muse can turn the pics in your camera into product shots that actually sell 📸 ✨
>
> take a shot of whatever you're trying to get rid of and muse makes it look expensive

MUSE 功能提醒：muse 能把相机里的照片变成真正能卖货的产品图。拍下你想卖掉的东西，muse 让它看起来很贵。

- **11-21 01:56** · [原帖](https://x.com/alexandr_wang/status/2123837988920856737) · [视频]
> legal work is a demanding test for AI
>
> excited to see muse wonder perform so well on @wearelegora's BAR benchmark. huge credit to the team!

法律工作是对 AI 的严苛考验。很高兴看到 muse wonder 在 @wearelegora 的 BAR 基准上表现如此出色，团队功不可没！

- **11-20 09:58** · [原帖](https://x.com/alexandr_wang/status/2123596935231856931) · [视频]
> 🚨 MUSE FEATURE EXPANSION ALERT!!! 🚨
>
> email is now rolling out to everyone in supported markets 💌
>
> pick your @muse.ai email handle and get started!

MUSE 功能扩展提醒：邮件功能正在支持市场向所有人推送。选一个 @muse.ai 邮箱用户名即可开始。

### Google Antigravity（@antigravity）

**作者总结**

- 推出 /gmail 插件：在 Antigravity 内分诊未读邮件、起草回复（发送需明确批准）、打标签与归档。
- 支持自定义 Orchestrator：用 Gemini 4 Neon/Carbon 规划，用 Hydrogen 执行。
- PR pills 内联 GitHub PR；插件市场上线并遵循 Agent Plugins Specification。
- 发布 Mission Report 第 10 集，庆祝 Antigravity 一周年，并展示社区用例。

**置顶（不计入 10 条）** · [原帖](https://x.com/antigravity/status/2127893291878293581) · [视频]
> Mission Report Episode 10 is out! To celebrate one year of Google Antigravity, we're covering our biggest shipping sprint yet.

Mission Report 第 10 集上线！为庆祝 Google Antigravity 一周年，本期覆盖我们迄今最大的交付冲刺。

- **11-30 01:00** · [原帖](https://x.com/antigravity/status/2127085180875685897) · [视频]
> Run your inbox right from Google Antigravity. Type /gmail to triage unread threads, draft replies with explicit send approval, and label or archive in seconds. Find it in the plugin marketplace.

直接在 Google Antigravity 里管理收件箱。输入 /gmail 分诊未读线程、起草回复（发送需明确批准），几秒内打标签或归档。可在插件市场找到。

- **11-30 01:00** · [原帖](https://x.com/antigravity/status/2127085185539678426) · [卡片]
> Download Antigravity today

今天下载 Antigravity。

- **11-29 01:00** · [原帖](https://x.com/antigravity/status/2126722791189660143) · [长帖全文（HTML）](long/2126722791189660143.html)
> 支持自定义 Orchestrator 模型搭配：用 Gemini 4 Neon/Carbon 规划审查，用 Gemini 4 Hydrogen 执行搜索、编辑、构建与测试。

- **11-29 01:00** · [原帖](https://x.com/antigravity/status/2126722795258200237) · [卡片]
> Download Antigravity today

今天下载 Antigravity。

- **11-28 01:00** · [原帖](https://x.com/antigravity/status/2126360403022069908) · [视频]
> Inline GitHub PR pills are now live in Google Antigravity. Paste a PR link into chat to reference it inline, hover to inspect status, branches, and comments, and view every linked PR in the Overview menu.

内联 GitHub PR pills 已在 Google Antigravity 上线。把 PR 链接粘贴到聊天中即可内联引用，悬停查看状态、分支和评论，并在 Overview 菜单查看所有关联 PR。

- **11-28 01:00** · [原帖](https://x.com/antigravity/status/2126360406998253693) · [卡片]
> Download Antigravity today

今天下载 Antigravity。

- **11-27 01:30** · [原帖](https://x.com/antigravity/status/2126005564547252730)
> Thankful for all the cool project ya'll are building in Antigravity with Gemini 4 Neon. Here is a look at what developers built and shared across the community:

感谢大家用 Gemini 4 Neon 在 Antigravity 里构建的各种酷项目。这里看看社区开发者构建并分享的作品。

- **11-27 01:30** · [原帖](https://x.com/antigravity/status/2126005569001566363) · [视频]
> @gregisenberg spotlighting /swarm multi-agent workflows in Antigravity

@gregisenberg 展示 Antigravity 中的 /swarm 多 agent 工作流。

- **11-26 01:00** · [原帖](https://x.com/antigravity/status/2125635629396480121) · [视频]
> ICYMI: We recently launched the plugin marketplace so you can connect to the tools you already use and install any plugin that follows the Agent Plugins Specification.

补上：我们最近上线了插件市场，你可以连接已有工具，并安装任何遵循 Agent Plugins Specification 的插件。

- **11-26 01:00** · [原帖](https://x.com/antigravity/status/2125635634228339069) · [卡片]
> If you build and maintain an official plugin for your company, reach out to get added to the marketplace

如果你为公司构建并维护官方插件，欢迎联系我们加入插件市场。


### 向阳乔木（@vista8）

**作者总结**

- 用 Mygo 开发新 Mac App：选中任意文本按快捷键生成海报，字体全开源，预计周末开源。
- Subcast 借助 AI 编程高速迭代：iOS 单日 8 个版本、桌面端 6 个版本，并新增跨播客问答、AI 章节与金句海报。
- 关注百度文心 Unlimited SVG：0.5B 激活参数即可复刻图像为可编辑矢量图，适合出版、科研、工程。
- 感叹 DeepSeek 表现；分享万维钢用 Claude 每日写作的用法。

- **12-02 05:57** · [原帖](https://x.com/vista8/status/2127884888040944053) · [图 4]
> 第一次用 Mygo，开发了个新 Mac App。
>
> 选中任意文本，按快捷键生成好看的海报。
>
> 字体全用的开源字体，海报让 AI 设计，有些还挺超预期的。
>
> 再打磨下，预计周末开源。

第一次用 Mygo，开发了一个新 Mac App：选中任意文本，按快捷键生成好看的海报。字体全部使用开源字体，海报交给 AI 设计，有些效果相当超预期。再打磨一下，预计周末开源。

- **12-02 00:16** · [原帖](https://x.com/vista8/status/2127799073914929505) · [视频]
> 万维钢老师这个用法有点意思。
>
> 每天让 Claude 写一篇文章，告诉他可能不知道的事。
>
> 没想到 AI 写的内容把他震惊了。

万维钢老师这个用法有点意思：每天让 Claude 写一篇文章，讲它可能不知道的事。没想到 AI 写的内容把他震惊了。

- **12-01 21:17** · [原帖](https://x.com/vista8/status/2127754037328265626) · [图]
> DeepSeek 牛逼！

DeepSeek 牛逼！

- **12-01 21:17** · [原帖](https://x.com/vista8/status/2127754074473074822)
> 全村唯一的希望

全村唯一的希望。

- **12-01 20:58** · [原帖](https://x.com/vista8/status/2127749261404291245) · [长帖全文（HTML）](long/2127749261404291245.html)
> Subcast 借助 AI 编程高速迭代：iOS 单日发布 8 个版本、Mac/Windows 6 个版本；用户希望把英文播客 AI 配音成中文。

- **12-01 20:59** · [原帖](https://x.com/vista8/status/2127749465348124746) · [卡片]
> 今天一天 iOS 新增了 200 下载安装。
>
> 其实也有安卓版、Mac 和 Win 版。
>
> 下载地址：

今天一天 iOS 新增 200 次下载安装。其实也有 Android、Mac 和 Windows 版。下载地址见链接。

- **12-01 13:38** · [原帖](https://x.com/vista8/status/2127638336714191006) · [长帖全文（HTML）](long/2127638336714191006.html)
> Subcast 桌面端新增跨播客 AI 问答、原页面跳转、AI 章节、金句海报与 Markdown 导出，并感谢社区 PR。

- **12-01 11:33** · [原帖](https://x.com/vista8/status/2127607056085688816) · [长帖全文（HTML）](long/2127607056085688816.html)
> 百度文心 Unlimited SVG：0.5B 激活参数的小模型即可把复杂图像复刻为可编辑 SVG，速度很快，值得本地部署实测。

- **12-01 11:33** · [原帖](https://x.com/vista8/status/2127607060997316742) · [长帖全文（HTML）](long/2127607060997316742.html)
> 为什么 SVG 适合 AI 生成图像：矢量图无损放大、可精确编辑，演示包含水墨画、抽象猫与 Transformer 架构图。

- **12-01 09:44** · [原帖](https://x.com/vista8/status/2127579649568027019) · [图 2]
> Subcast 安卓版下载二维码
>
> 最新版本直链：
> https://subcast.qiaomu.ai/download/latest/SubCast-android.apk

Subcast 安卓版下载二维码。最新版直链：https://subcast.qiaomu.ai/download/latest/SubCast-android.apk

### Addy Osmani（@addyosmani）

**作者总结**

- Claude Ship 发布：Code Review、PR Steward、Claude Approvals 三件套接管 PR 审查、修复与合并判断。
- 介绍 Claude Code Code Mode：用 JavaScript 并行编排多步工具调用，支持最长 2 小时后台任务。
- 分享 Fable 5.2 发布、主题自定义、Code Mode 等 Claude Code 更新；提醒感恩节额度重置与 credits。
- 观点：现在是软件工程师的好时代，角色在变但待解决问题更多；用代理时应把目标定得更高。

**置顶（不计入 10 条）** · [原帖](https://x.com/addyosmani/status/2114604912520921136)
> （无正文）

（置顶帖无正文）

- **11-29 05:26** · [原帖](https://x.com/addyosmani/status/2126789804600029549)
> aim higher with agents than feels reasonable.
>
> the 10-100x more ambitious version of your goals may be more achievable with today's models than you think.

用 agent 时，把目标定得比“合理”更高。你目标中那个 10–100 倍更有野心的版本，用今天的模型可能比你想的更容易实现。

- **11-27 07:53** · [原帖](https://x.com/addyosmani/status/2126102059183485294) · [长帖全文（HTML）](long/2126102059183485294.html)
> 现在是软件工程师的好时代：角色在变，但工程师的领域知识与判断力仍是多 agent 系统攻克难题的关键，应深入领域并形成观点。

- **11-27 03:26** · [原帖](https://x.com/addyosmani/status/2126034792424919200) · [长帖全文（HTML）](long/2126034792424919200.html)
> 感恩节提醒：11 月 10 日的 Claude 额度重置需在 12 月 10 日前领取；Max/Ultra 每月可领 100/200 美元 credits；未用 Fable 额度保留至 3 月 8 日。

- **11-25 15:30** · [原帖](https://x.com/addyosmani/status/2125492213903978917)
> （无正文）

（无正文）

- **11-24 04:16** · [原帖](https://x.com/addyosmani/status/2124960211287101656) · [长帖全文（HTML）](long/2124960211287101656.html)
> Claude Ship 发布：Code Review（GA）、PR Steward（beta）、Claude Approvals（beta）覆盖 PR 审查、修复、审批；仅 GitHub Team/Enterprise。

- **11-22 03:52** · [原帖](https://x.com/addyosmani/status/2124229492248019362) · [长帖全文（HTML）](long/2124229492248019362.html)
> Claude Code Code Mode：用 JavaScript 并行编排多步工具调用，减少上下文与往返；支持最长 2 小时后台任务。

- **11-17 15:20** · [原帖](https://x.com/addyosmani/status/2122590683055993308)
> （无正文）

（无正文）

- **11-15 06:30** · [原帖](https://x.com/addyosmani/status/2121732470118965298) · [图]
> Opus 5.5 at medium is a great daily driver.
>
> If it struggles, raise the effort before you switch models. Otherwise Fable 5.2 is good for the genuinely hard stuff (big migrations, long unattended runs).
>
> I wrote more about how to pick a model:
> https://claude.dev/blog/which-claude-model-should-you-build-with/

Opus 5.5 medium 是很好的日常主力。如果吃力，先提高 effort 再考虑换模型；真正困难的任务（大型迁移、长时间无人值守运行）可以用 Fable 5.2。更多选型建议：https://claude.dev/blog/which-claude-model-should-you-build-with/

- **11-14 14:26** · [原帖](https://x.com/addyosmani/status/2121489809453776909) · [长帖全文（HTML）](long/2121489809453776909.html)
> Claude Code 支持自定义主题：基于 mods 系统，支持动态背景与自定义配色，还能让 Claude 直接生成整套主题。

- **11-10 03:08** · [原帖](https://x.com/addyosmani/status/2119869672573251887) · [长帖全文（HTML）](long/2119869672573251887.html)
> Claude Fable 5.2 发布：输出速度快 30%，定位最有野心的开放式技术工作；日常仍推荐 Opus 5.5。


### Katelyn Lesse（@katelyn_lesse）

**作者总结**

- Anthropic 平台负责人，本周重点推广 Claude 作为 auto-connect 可信签发方，降低企业插件接入门槛。
- 庆祝 MCP 两周年：Skills over MCP 进入规范并获得 Claude 一等支持。
- Claude Managed Agents 支持自托管，新增 agent 身份、OTel 可观测性、kill switch 与 evals。
- 称赞 Messages API 从 Python 到 Rust 的迁移，强调非确定性系统中验证正确性的工程难度。

**置顶（不计入 10 条）** · [原帖](https://x.com/katelyn_lesse/status/2114542280535318557)
> software engineers are going to have to tackle a new set of problems to unlock powerful multiagent systems to solve the world's hardest problems - right now is one of the most interesting moments in history to be an engineer.

软件工程师需要解决一批新问题，才能释放强大的多 agent 系统去解决世界最难的问题——现在是有史以来做工程师最有趣的时刻之一。

- **12-02 03:11** · [原帖](https://x.com/katelyn_lesse/status/2127842969705381986)
> highly recommend MCP server devs set up claude as a trusted issuer, so enterprises and teams can auto-connect to your plugin!
>
> we're pushing hard on this because there's a strong correlation between popularity of plugins and how easy it is to connect them

强烈建议 MCP server 开发者把 Claude 设为可信签发方，让企业和团队能自动连接你的插件！我们在大力推进，因为插件受欢迎程度与接入难易度高度相关。

- **11-28 05:42** · [原帖](https://x.com/katelyn_lesse/status/2126431535725494503)
> so excited for you to join us, @dillon_mulroy !
>
> we're putting together a crazy stacked team to serve the power of claude intelligence safely to the community to solve the world's hardest problems. it's consequential, and we're having a lot of fun 🔥
>
> https://platform.claude.com/join-us

非常期待 @dillon_mulroy 加入我们！我们正在组建一支超强团队，把 Claude 智能安全地提供给社区，去解决世界最难的问题。这件事很重要，我们也乐在其中。https://platform.claude.com/join-us

- **11-26 02:28** · [原帖](https://x.com/katelyn_lesse/status/2125657880414282101) · [视频]
> always great chatting with @GergelyOrosz, thanks for having me!
>
> so much is changing about the way everyone builds and runs systems at scale, and the way we build and run teams to do it. the problems are getting bigger and more existential and more fun all at the same time.

很高兴与 @GergelyOrosz 聊天，感谢邀请！大家构建和运行大规模系统的方式、以及组建和运营团队的方式都在剧变。问题变得更大、更关乎存亡，同时也更有趣。

- **11-26 00:28** · [原帖](https://x.com/katelyn_lesse/status/2125627723062141393) · [长帖全文（HTML）](long/2125627723062141393.html)
> 复盘 Messages API 从 Python 迁移到 Rust：在非确定性系统中证明正确性、全程不停服，用户毫无感知。

- **11-25 03:48** · [原帖](https://x.com/katelyn_lesse/status/2125315740626731136) · [图]
> for mcp's 2nd birthday, we brought skills over mcp to claude!
>
> so happy this became part of the spec and now has first class support with claude. proud of @dsp_ and the team!

MCP 两岁生日，我们把 Skills over MCP 带到了 Claude！很高兴它成为规范的一部分，并在 Claude 中获得一等支持。为 @dsp_ 和团队感到自豪！

- **11-25 01:34** · [原帖](https://x.com/katelyn_lesse/status/2125281859441697258)
> highly highly recommend watching the team behind Claude Managed Agents tell their story 💙
>
> https://youtube.com/watch?v=8Aoq6mJeAXI

强烈推荐观看 Claude Managed Agents 团队讲述他们的故事。https://youtube.com/watch?v=8Aoq6mJeAXI

- **11-25 01:35** · [原帖](https://x.com/katelyn_lesse/status/2125282047572988162)
> and as always..
>
> https://platform.claude.com/join-us

一如既往：https://platform.claude.com/join-us

- **11-13 03:55** · [原帖](https://x.com/katelyn_lesse/status/2120968799130386656) · [长帖全文（HTML）](long/2120968799130386656.html)
> Claude Managed Agents 支持自托管：新增 agent 身份治理、OTel 可观测性、kill switch，并首次随自托管提供 evals。

- **11-13 03:37** · [原帖](https://x.com/katelyn_lesse/status/2120964202508730456) · [卡片]
> launching models in our api is no small task. and using those models at the cost and performance profile you need requires the api to make that integration possible.
>
> fascinating convo about how we do this with 2 of the very best, @dejno and @luccasiau

在我们的 API 上发布模型绝非易事；要按你需要的成本与性能使用这些模型，也需要 API 让集成成为可能。与 @dejno 和 @luccasiau 两位顶尖专家聊了我们的做法，非常精彩。

- **11-13 03:38** · [原帖](https://x.com/katelyn_lesse/status/2120964431589036258)
> and if you want to work with these very fun humans on these very hard problems, join us!
>
> https://platform.claude.com/join-us

如果你想和这些非常有趣的人一起解决这些非常难的问题，加入我们！https://platform.claude.com/join-us

### Dan Koe（@thedankoe）

**作者总结**

- 创作者经济主题：营销、销售、说服、内容与 offer 是比兴趣更该先学的技能。
- 鼓励迷茫时先动手做东西，正确方向靠反复试错发现；先做出“尴尬的第一版”再迭代。
- 推广 Eden（创作者一站式工具）黑五最高五折，可连接 Claude 运营业务。
- 预测“心智饮食”将成为下一大趋势，信息过载正在造成“精神肥胖”。

**置顶（不计入 10 条）** · [原帖](https://x.com/thedankoe/status/2010751592346030461)
> （无正文）

（置顶帖无正文）

- **12-01 00:41** · [原帖](https://x.com/thedankoe/status/2127442966318833798)
> If I could go back in time, I would learn:
>
> - Marketing
>
> - Sales
>
> - Persuasion
>
> - Social media
> - Offer creation
>
> Then turn any of my interests into a business.
>
> My problem was that I was so focused on my interests that I forgot I needed actual people to pay me for them.

如果能回到过去，我会先学：营销、销售、说服、社交媒体、offer 设计，然后把任何兴趣变成生意。我的问题是太专注于兴趣，忘了需要有真实的人为此付钱。

- **11-30 02:26** · [原帖](https://x.com/thedankoe/status/2127106889146138715)
> If you can spend 4 years getting a degree to do something you don't care about you can spend 1 year reeducating yourself to build your own thing.

如果你能花 4 年读一个自己并不在意的学位，你就能花 1 年重新教育自己，去构建属于自己的东西。

- **11-29 00:38** · [原帖](https://x.com/thedankoe/status/2126717365765218401) · [长帖全文（HTML）](long/2126717365765218401.html)
> 迷茫时就去做点什么：生意、身体、技能都行；正确的事不是选出来的，而是通过一次次选错发现的。

- **11-28 02:06** · [原帖](https://x.com/thedankoe/status/2126377239235477689) · [长帖全文（HTML）](long/2126377239235477689.html)
> Eden 黑五最高五折：把发帖、课程、表单、漏斗、邮件等创作者工具合而为一，并可连接 Claude 运营业务。

- **11-26 01:32** · [原帖](https://x.com/thedankoe/status/2125643815122002300)
> （无正文）

（无正文）

- **11-24 21:15** · [原帖](https://x.com/thedankoe/status/2125216627029373342) · [长帖全文（HTML）](long/2125216627029373342.html)
> 下一个大趋势是“心智饮食”：信息过载造成精神肥胖，多巴胺排毒、离线生活、写日记与大脑训练会更主流。

- **11-17 23:44** · [原帖](https://x.com/thedankoe/status/2122717500014022904)
> You can't improve what doesn't exist, and your first version will suck. Be okay with that.
>
> You have to get the embarrassing version out. The book. The social post. The product. Anything. It needs to be tangible, not in your head.
>
> Only then can you make it good.

你无法改进不存在的东西，而第一版一定很糟。接受这一点。你必须把那个“尴尬的版本”做出来：书、帖子、产品，什么都行。它必须变得有形，而不是只停在脑子里。只有先有它，才能把它做好。

- **11-17 01:00** · [原帖](https://x.com/thedankoe/status/2122374187935523045)
> If you don't know what skill to learn - learn how to learn, learn how to write, and learn how to speak. They spill over into any other skill you acquire.

如果不知道学什么技能——学如何学习、学写作、学表达。它们会溢出到你获得的任何其他技能中。

- **11-15 00:07** · [原帖](https://x.com/thedankoe/status/2121636177702727868)
> You don't need experience to start, you gain experience by starting.

你不需要经验才能开始，你通过开始来获得经验。

- **11-13 04:37** · [原帖](https://x.com/thedankoe/status/2120979340775117026)
> Subtle reminder that you're supposed to feel overwhelmed.
>
> It means you're doing something new. You're taking a new path. You're learning. Growing. You branched into the unknown. It will be frustrating. You will feel lost. It will be painful, but staying the same is even worse.

温和提醒：感到不堪重负是正常的。这意味着你在做新的事、走新的路、学习、成长，踏入了未知。它会令人沮丧，让你迷茫，也会痛苦——但原地不动更糟。

## 抓取失败

无。22 个账号均成功抓取。
