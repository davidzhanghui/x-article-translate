# X KOL 日报 · 2026-11-26

> 抓取范围：每位作者最近 10 条推文（另单独保留并标注各账号置顶推文） · 覆盖 19 个账号 · 共 202 条（含 12 条置顶、18 篇长帖已生成独立 HTML）

## 全局总结

本期共收录 19 位 AI 公司官方号、开发者平台与中英文意见领袖的 202 条推文。整体呈现出四条并行主线：其一是新一代编码与通用模型密集落地（Google 发布 Gemini 4 Neon 并获多家平台接入，Cognition 发布 SWE-2.1，视频模型 MAGI-2 与灰度中的 Opus 5.6 引发社区实测热潮）；其二是编程与消费级 Agent 全面走向多智能体编排、插件市场与真实商业场景（Devin Bots、Google Antigravity 一周年多项更新、Claude Ship/Plugins 与 Meta Muse 接入 Shopify/Walmart）；其三是 Anthropic 完成 Nasdaq IPO 定价与上市并发布多项安全可解释性研究，同时围绕 AI 治理权与递归自我改进引发跨公司公开回应；其四是开源模型推理进入“批发价”与自有 GPU 降本竞争，社区持续探索长时程人机协作与新交互范式。

- **产品发布（多智能体编排与消费级 Agent 商业化）**：`@cognition` 与 `@devindevelopers` 正式推出 Devin Bots、Org Charts 单画布视图与 BOTOPIA 竞赛（100 支团队各 $5K 额度、最高 $500K 额度及 $10M 融资）；`@antigravity`、`@_mohansolo` 与 `@kevinhou22` 围绕 Antigravity 一周年发布插件市场、MCP Apps、WebMCP 前端适配、Progress checklists 与 Orchestrator 模型混调；`@ClaudeDevs` 与 `@claudeai` 推出 Claude Ship（`/ship`）、桌面端 Artifacts 独立安装、Skills over MCP（beta）及整合 10,000+ 能力的统一 Plugins 体系；`@Muse` 与 `@alexandr_wang` 推进 Meta Muse 登陆英国、澳大利亚与 Instagram，开放 `@muse.ai` 邮箱与 Chrome 扩展（20 万用户），并接入 Shopify Shop Pay 与 Walmart；`@GeminiApp` 免费开放 Tasks 与 8 国 GIF 生成，推送 Mac 版 Computer use 及 60+ 地区口音语音与 iOS Guided Vision。
- **模型与研究（Gemini 4 系列、SWE-2.1、量子电路与可解释性）**：`@GeminiApp` 与 `@GoogleDeepMind` 推出 Gemini 4 Neon，并在 Antigravity 中展示多组 3D 交互程序；`@cognition` 测得 Neon 在 FrontierCode 2.0 得分 46.2%、单任务成本 $4.38（与 Opus 5.5 相差不到 1 分、成本约为三分之一），同时发布基于 Kimi K3 纯强化学习训练的 SWE-2.1；`@GoogleDeepMind` 公布用 Gemini 4 Agent 团队设计出可将未来量子模拟成本降低最高 10 倍的新型量子电路；`@AnthropicAI` 发布 Neuron Basis 可解释性研究与覆盖 1,700+ 场景的 AI 智能体沙箱逃逸评估 Siren；`@dotey` 转发 OpenAI 111 页论文证明矩阵乘法指数 ω = 9/4；`@op7418`、`@dotey`、`@xiaohu` 集中关注灰度中的 Opus 5.6 网页生成能力与支持 30 秒 1080P 的视频模型 MAGI-2。
- **工具与工程（算力降本、API 迁移与生态工作流）**：`@CommandCodeAI` 上线 $5/月 MOAT 会员，以批发价无路由费提供 100+ 开源模型（GLM-5.3 Flash 70% off、DeepSeek V4.1 Flash 60% off、Kimi K3 40% off）直指替代 OpenRouter，并新增 Figma MCP 与 `/design` 20 种模式；`@opencode` 发布 2.4.0 自动化工具、独立运行时 PSYCHOSCRIPT 与 OIDC 无密钥认证，披露当日 44%（16T）token 由自有 GPU 提供服务并将扩容 10 倍；`@_mohansolo` 披露 Antigravity 过去 5 天通过缓存与 harness 优化将订阅内 Neon 可用度累计提升近 75%；`@AnthropicAI` 与 `@ClaudeDevs` 分享用 Claude 智能体团队协助将 Messages API 从 Python 迁移至 Rust；`@op7418` 开源结合 Neon 与 MAGI-2 的双向 Skill，`@dotey` 预告 Cindy 集成开源 Open Artifact，`@vista8` 为自研 Subcast 推出 MCP/CLI。
- **公司动态与治理争议（Anthropic IPO、安全边界与人事变动）**：`@AnthropicAI` 宣布 IPO 定价每股 $83 并预计次日在 Nasdaq 挂牌，发布 `@DarioAmodei` 致辞全文与 7 位联合创始人回顾视频；围绕 Axios 关于 Anthropic 内部主张将部分治理权交给超级智能的报道，`@dotey` 与 `@op7418` 追踪 Dario Amodei 11 月 25 日长文否认；`@alexandr_wang` 同样发文回应批评，强调 AI 路径并非不可避免、Meta 推迟 Muse 发布并推动 SI Accords，并呼吁各实验室将绝大多数算力用于服务大众而非递归自我改进（RSI）；此外 `@op7418` 与 `@dotey` 播报原 Anthropic 成员 Thariq（`@trq212`）官宣加入 OpenAI，`@dotey` 跟进黄仁勋 11 月 23 日复职英伟达 CEO 后 Denny's 挂回纪念铭牌，`@xiaohu` 透露字节跳动下周将推出配合“小豆”的新硬件。
- **社区与观点（认知漏斗、计费风波与第三代交互范式）**：`@karpathy` 展示用 Claude Code 与 Opus 5/5.5 数小时完成文明风格美国数据地图（45K 行代码）、HackerTube 与《指环王》Three.js 渲染，指出全球对 LLM 能力的认知正分化为 60 亿 / 10–20 亿 / 2,000 万 / 5,000 人的四层漏斗，并总结出 ASD-STE100 受控写作、定制解说视频、10 分钟 `/voice` 意识流漫谈（long ramble session）以及 Slack 内联协作等新交互模式；`@op7418` 与 `@dotey` 吐槽 OpenAI 修复 GPT-6.2 Astra/Sol 计费 bug 后触达额度上限速度加快 40%；`@xiaohu` 与 `@op7418` 汇总 2026 黑五 AI 优惠，`@vista8` 实测独立内核浏览器 Ladybird 并分享对 Agent 浏览器前景的观察。

## 账号动态

### Cognition（@cognition）

**作者总结**

- 11 月 25 日发布最新代码模型 SWE-2.1（基于 Kimi K3 纯强化学习训练，较 SWE-2 在多项基准测试中大幅提升），未来两周对所有 Devin Pro、Max 和 Teams 用户免费开放。
- 围绕 Devin Bots 推出多代理编排与管理能力：11 月 26 日上线 Org Charts 单一画布视图用于查看各 Devin Bot 目标进度与待处理事项，并展示电气工程学生 `@sagecadence_` 与 `@3blue1brown`（Manim 仓库，96.6k stars）的真实落地案例。
- 11 月 20 日在 FrontierCode 2.0 评测中公布 Gemini 4 Neon 成绩（46.2% 得分、单任务成本 $4.38，与 Opus 5.5 相差不到 1 分且成本约为三分之一），并同步在 Devin Desktop 与 Devin CLI 上线该模型。
- 11 月 20 日推出 Devin Security Threats（面向 Java4Shell、NGINX2Root 等新披露漏洞的一键扫描与修复索引）及结合 DoorDash MCP 的 DevinDash（为初创公司提供 $1k 免费 DoorDash 额度）。

- **11-25 03:07** · [原帖](https://x.com/cognition/status/2125305349414523061) · [置顶 / 图 1]
  > Introducing SWE-2.1, our latest coding model.
  >
  > Like its predecessor, SWE-2.1 is trained with pure reinforcement learning on Kimi K3. It delivers large gains over SWE-2 across a wide range of benchmarks.
  >
  > SWE-2.1 is free for all Devin Pro, Max, and Teams for the next two weeks.
  > 图片：https://pbs.twimg.com/media/HX6Zir5XYAAdQlK?format=jpg&name=medium

  发布我们最新的代码模型 SWE-2.1。与前代模型一样，SWE-2.1 基于 Kimi K3 采用纯强化学习训练，在广泛基准测试中相比 SWE-2 取得大幅提升。未来两周内，SWE-2.1 对所有 Devin Pro、Max 和 Teams 用户免费开放。

- **11-26 02:33** · [原帖](https://x.com/cognition/status/2125659035231780966) · [图 1 / 视频]
  > Introducing Org Charts
  >
  > - One canvas for all your Devin Bots
  > - View progress across outcomes and goals
  > - See what needs your attention and action
  >
  > Live today in Devin Bots.
  > 视频封面：https://pbs.twimg.com/amplify_video_thumb/2125658638685442048/img/L4fGds8wJpjWDeJ6.jpg

  推出 Org Charts：在一个画布中统一管理你所有的 Devin Bots；跨成果与目标查看进度；直观掌握需要你关注和采取行动的事项。今日已在 Devin Bots 中上线。

- **11-26 02:33** · [原帖](https://x.com/cognition/status/2125659037824082129)
  > Read more about Org Charts, the easiest way to check on your bots during a holiday meal:
  > 附链接卡片：All Bots views for Devin Bots - Devin Docs

  阅读更多关于 Org Charts 的介绍——节假日聚餐期间查看你的 Bots 状态的最轻松方式：（附 Devin Docs 文档卡片《All Bots views for Devin Bots》）。

- **11-25 23:43** · [原帖](https://x.com/cognition/status/2125616479936639150) · [图 2 / 视频]
  > Over the past week, we've loved seeing what everyone has built with Devin Bots.
  >
  > One of our favorites: electrical engineering student @sagecadence_ is building hardware with a team of Devin Bots that research components, work on the firmware and check her work.
  > 引用 @cognition：Meet Devin Bots. From writing firmware to merging thousands of PRs a week, a Devin Bot leads a team of agents to get the job done.
  > 视频封面：https://pbs.twimg.com/amplify_video_thumb/2125615027784683522/img/dbQQ-f_-jSxOmSTy.jpg , https://pbs.twimg.com/amplify_video_thumb/2122736117183344641/img/603VwLm95_w6iiBa?format=jpg&name=360x360

  过去一周，我们非常高兴看到大家用 Devin Bots 构建的各种项目。其中我们最喜欢的案例之一是：电气工程专业学生 @sagecadence_ 正借助一支 Devin Bots 团队研发硬件，这些 Bot 负责调研元器件、编写固件并检查她的工作。
  引用翻译：认识 Devin Bots。从编写固件到每周合并数千个 PR，一个 Devin Bot 可以带领一支智能体团队把工作完成。

- **11-25 23:43** · [原帖](https://x.com/cognition/status/2125616483107831864)
  > Try Devin Bots:
  > 附链接卡片：Devin Bots | Devin

  体验 Devin Bots：（附链接卡片《Devin Bots | Devin》）。

- **11-21 00:18** · [原帖](https://x.com/cognition/status/2123813355538239878) · [图 2 / 视频]
  > Manim is the beloved open source animation system behind every @3blue1brown video.
  >
  > But it's a lot to keep up with, at 96.6k stars, 7,936 forks, and 250,000 downloads per month.
  >
  > So Grant Sanderson set up a Devin Bot to help.
  > 引用 @cognition：Meet Devin Bots. From writing firmware to merging thousands of PRs a week, a Devin Bot leads a team of agents to get the job done.
  > 视频封面：https://pbs.twimg.com/amplify_video_thumb/2123812892285779968/img/y_EVkK6scSdvO_ud.jpg , https://pbs.twimg.com/amplify_video_thumb/2122736117183344641/img/603VwLm95_w6iiBa?format=jpg&name=360x360

  Manim 是每一支 @3blue1brown 视频背后广受欢迎的开源动画系统。但它拥有 96.6k stars、7,936 forks 以及每月 250,000 次下载，维护工作量非常庞大。因此 Grant Sanderson 部署了一个 Devin Bot 来协助处理。
  引用翻译：认识 Devin Bots。从编写固件到每周合并数千个 PR，一个 Devin Bot 可以带领一支智能体团队把工作完成。

- **11-21 00:18** · [原帖](https://x.com/cognition/status/2123813358696857951)
  > Read more about how engineers use bots:
  > 附链接卡片：Introducing Devin Bots: from tasks to outcomes | Devin

  阅读更多关于工程师如何使用 Bots 的内容：（附链接卡片《Introducing Devin Bots: from tasks to outcomes | Devin》）。

- **11-20 07:04** · [原帖](https://x.com/cognition/status/2123553121653944391) · [图 1]
  > We’ve evaluated Gemini 4 Neon on FrontierCode 2.0, our benchmark that measures whether you should merge the PR, and found that it scores within one point of Opus 5.5 at about a third of the cost.
  >
  > It is the strongest of the Gemini model series with a score of 46.2% and a cost of $4.38 per task.
  >
  > Gemini 4 Neon is now available to use in Devin Desktop and Devin CLI!
  > [自回复] Read more: https://devin.ai/blog/gemini-4-neon
  > 图片：https://pbs.twimg.com/media/HXhfzaga4AAqHJL?format=jpg&name=medium

  我们在用于评估 PR 是否达到可合并标准的自建基准测试 FrontierCode 2.0 上评测了 Gemini 4 Neon，发现其得分与 Opus 5.5 相差不到 1 分，而成本仅约为后者的三分之一。它是 Gemini 模型系列中最强的模型，得分为 46.2%，单任务成本为 $4.38。Gemini 4 Neon 现已在 Devin Desktop 和 Devin CLI 中开放使用！
  自回复翻译：阅读更多：https://devin.ai/blog/gemini-4-neon

- **11-20 07:04** · [原帖](https://x.com/cognition/status/2123553124057321783) · [图 1]
  > Read more: https://devin.ai/blog/gemini-4-neon
  > 图片：https://pbs.twimg.com/media/HXhgRe5a4AA1mSJ?format=jpg&name=medium

  阅读更多：https://devin.ai/blog/gemini-4-neon

- **11-20 05:33** · [原帖](https://x.com/cognition/status/2123530085764575463)
  > There’s been a growing volume of threats such as Java4Shell and NGINX2Root, just this week.
  >
  > To help, we’re launching Devin Security Threats: a managed index of new vulnerabilities disclosed, integrated with Devin for one-click scanning and remediation.
  > 附链接卡片：Checking for NGINX2Root and Java4Shell with Threats in Devin Security | Devin

  仅本周就出现了越来越多诸如 Java4Shell 和 NGINX2Root 的安全威胁。为此，我们推出 Devin Security Threats：一个托管的新披露漏洞索引库，并与 Devin 深度集成，支持一键扫描与修复。（附链接卡片《Checking for NGINX2Root and Java4Shell with Threats in Devin Security | Devin》）。

- **11-20 02:47** · [原帖](https://x.com/cognition/status/2123488248785981596) · [图 2 / 视频]
  > Introducing DevinDash
  >
  > Starting today, dash food with the DoorDash MCP and a Devin Bot.
  >
  > Startups can claim $1k of free DoorDash: https://devin.ai/startups
  > 引用 @jacobtpl：agi is here
  > 媒体：https://pbs.twimg.com/amplify_video_thumb/2123487655241682944/img/lrLQkMryTXF8vijF.jpg , https://pbs.twimg.com/media/HPGWo0UbcAAaC2H?format=jpg&name=240x240

  推出 DevinDash。从今天起，可通过 DoorDash MCP 搭配 Devin Bot 点外卖。初创公司可领取 $1k 免费 DoorDash 额度：https://devin.ai/startups
  引用翻译：AGI 已经来了。

---

### Devin Developers（@devindevelopers）

**作者总结**

- 置顶正式宣布 Devin Bots 全面上线（此前与 1,000+ 名内测用户共同打磨），从单任务、单 PR 协作模式升级为由 Devin Bot 端到端统筹目标并指挥多 Devin 团队持续开发与测试。
- 宣布与 `@AforeVC` 联合举办 BOTOPIA 竞赛：向 100 支团队提供每队 $5K 的 Devin 额度，10 支决赛队伍于 12 月 4 日在旧金山现场路演，最高奖励达 $500,000 Devin 额度与 $10,000,000 融资，并新增与 `@cognition` 联合创始人 `@walden_yan` 一对一路演奖项及 11/30–12/1 的 Cog HQ Office Hours。
- 面向开发者同步多项模型与能力权益：所有付费 Devin 套餐在 Devin Cloud、Desktop 与 CLI 中使用 SWE-2.1 享不限量 token，同时上线 Gemini 4 Neon。
- 分享多个 Devin Bots 实战工作流：零 Android 工程师完成并维持与 iOS 同步的 Devin Android 应用（并提供一键 iOS/Android Bot 模板），以及与 `@samyok` 等人围绕游戏工作室、Poke 与 DoorDashmaxxing 的实战视频。

- **11-18 01:57** · [原帖](https://x.com/devindevelopers/status/2122750919024759027) · [长帖全文（HTML）](long/2122750919024759027.html) · [置顶 / 图 1 / 视频]
  > Devin Bots 结束与 1000+ 名内测用户的打磨正式上线，由持久化工程队友端到端接管目标并统筹多个 Devin 全天候构建、测试与迭代软件。

- **11-26 01:51** · [原帖](https://x.com/devindevelopers/status/2125648564353429885) · [图 1]
  > Enter the Botopia competition to see what the Devin team builds with Devin Bots at Cog HQ Office Hours
  >
  > Mon 11/30 and Tue 12/1, 4pm-6pm PT. We'll see you there.
  > 引用 @AforeVC：We just added a new BOTOPIA prize: the winning team pitches their Bot 1:1 to @walden_yan, cofounder of @cognition. Show us a Bot that gets the job done - up to $500,000 Devin credits and $10,000,000 in funding! Register by TONIGHT 11:59 PM PT https://afore.vc/cognition
  > 图片：https://pbs.twimg.com/media/HX_Nb2gbcAAYxVU?format=jpg&name=medium

  报名参加 Botopia 大赛，并在 Cog HQ Office Hours 看看 Devin 团队用 Devin Bots 打造了什么。时间：11 月 30 日（周一）和 12 月 1 日（周二）太平洋时间下午 4 点至 6 点，届时见。
  引用翻译：我们刚刚新增了一项 BOTOPIA 奖项：优胜团队将与 @cognition 联合创始人 @walden_yan 一对一路演展示他们的 Bot。向我们展示真正能把活干完的 Bot——最高可获 $500,000 Devin 额度以及 $10,000,000 融资！请于今晚太平洋时间 11:59 前报名：https://afore.vc/cognition

- **11-25 03:17** · [原帖](https://x.com/devindevelopers/status/2125307751102370153) · [图 1]
  > New for developers: unlimited tokens for any paid Devin plan with SWE-2.1.
  >
  > Try it out today in Devin Cloud, Desktop, or CLI.
  > 引用 @cognition：Introducing SWE-2.1, our latest coding model. Like its predecessor, SWE-2.1 is trained with pure reinforcement learning on Kimi K3. It delivers large gains over SWE-2 across a wide range of benchmarks. SWE-2.1 is free for all Devin Pro, Max, and Teams for the next two weeks.
  > 图片：https://pbs.twimg.com/media/HX6Zir5XYAAdQlK?format=jpg&name=medium

  面向开发者的新权益：任意 Devin 付费套餐使用 SWE-2.1 均可享不限量 token。今天就可在 Devin Cloud、Desktop 或 CLI 中试用。
  引用翻译：发布我们最新的代码模型 SWE-2.1。与前代一样，SWE-2.1 基于 Kimi K3 采用纯强化学习训练，在广泛基准测试中相比 SWE-2 取得大幅提升。未来两周内，SWE-2.1 对所有 Devin Pro、Max 和 Teams 用户免费开放。

- **11-25 03:17** · [原帖](https://x.com/devindevelopers/status/2125307752897548315)
  > Download Devin Desktop:
  > 附链接卡片：Devin Desktop | Devin

  下载 Devin Desktop：（附链接卡片《Devin Desktop | Devin》）。

- **11-24 07:31** · [原帖](https://x.com/devindevelopers/status/2125009460066234871) · [图 1 / 视频]
  > The Devin Android app was shipped and is maintained at iOS parity with zero Android engineers using Devin Bots.
  >
  > @samyok explains how:
  > 视频封面：https://pbs.twimg.com/amplify_video_thumb/2125005884749197312/img/iX2ZNC2NR22zQIh5.jpg

  Devin Android 应用在没有一名 Android 工程师的情况下，完全借助 Devin Bots 完成发布并持续维持与 iOS 版的功能一致。@samyok 讲解了具体做法：

- **11-24 07:31** · [原帖](https://x.com/devindevelopers/status/2125009461890683183) · [图 2]
  > We've also turned this workflow into a one-click Devin Bot template for iOS and Android:
  > 图片：https://pbs.twimg.com/media/HX2MhsZXMAEPi4k?format=jpg&name=medium , https://pbs.twimg.com/media/HX2MhsaXMAA3aPr?format=jpg&name=medium

  我们还将这套工作流封装成了一个面向 iOS 和 Android 的一键式 Devin Bot 模板：

- **11-24 01:00** · [原帖](https://x.com/devindevelopers/status/2124911060679602469) · [图 1 / 视频]
  > Give your Devin Bot a goal and it builds the team to get the job done. Now we’re giving free credits to 100 teams to see what builders do with it.
  >
  > We're teaming up with @aforevc for BOTOPIA
  >
  > → 100 teams get $5K in Devin credits
  > → 10 finalists present live Fri Dec 4 in SF
  > → Up to: $500,000 in Devin credits + $10,000,000 in Afore funding
  >
  > Show us what your Bot can do http://afore.vc/cognition
  > 引用 @AforeVC：Calling all Builders: announcing $10,000,000 up for grabs in @AforeVC x @cognition BOTOPIA! If you saw last week's @cognition Bots launch and are curious how teams are 10xing their output with Devin Bots, now is your chance: try Bots for FREE and compete for up to a year's
  > 视频封面：https://pbs.twimg.com/amplify_video_thumb/2124910397690114049/img/j3Bun5ZA2RoG5Xfc.jpg

  给你的 Devin Bot 设定一个目标，它就会组建团队把工作完成。现在我们向 100 支团队赠送免费额度，看看开发者们能用它做出什么。我们正与 @aforevc 联合举办 BOTOPIA：100 支团队各获 $5K Devin 额度；10 支决赛队伍于 12 月 4 日（周五）在旧金山现场展示；最高奖励：$500,000 Devin 额度 + $10,000,000 Afore 融资。向我们展示你的 Bot 能做什么：http://afore.vc/cognition
  引用翻译：号召所有开发者：宣布在 @AforeVC x @cognition BOTOPIA 中设立 $10,000,000 资金池！如果你看到了上周 @cognition 的 Bots 发布，并且好奇各个团队如何借助 Devin Bots 将产出提升 10 倍，现在就是机会：免费体验 Bots，角逐最高长达一年的……（原引用截断）

- **11-20 07:30** · [原帖](https://x.com/devindevelopers/status/2123559652499554756) · [视频]
  > Devin Bots, Poke, and DoorDashmaxxing with @samyok
  > 附视频卡片：Devin Developers | @devindevelopers | Devin Bots, Poke, and DoorDashmaxxing with @samyok

  与 @samyok 聊聊 Devin Bots、Poke 以及 DoorDashmaxxing。

- **11-20 07:05** · [原帖](https://x.com/devindevelopers/status/2123553344669336016) · [图 1]
  > Try Gemini 4 Neon in Devin Desktop and Devin CLI!
  >
  > We've found it to perform on par with frontier models on FrontierCode 2.0:
  > 引用 @cognition：We’ve evaluated Gemini 4 Neon on FrontierCode 2.0, our benchmark that measures whether you should merge the PR, and found that it scores within one point of Opus 5.5 at about a third of the cost. It is the strongest of the Gemini model series with a score of 46.2% and a cost of
  > 图片：https://pbs.twimg.com/media/HXhfzaga4AAqHJL?format=jpg&name=medium

  欢迎在 Devin Desktop 和 Devin CLI 中试用 Gemini 4 Neon！我们实测发现它在 FrontierCode 2.0 上的表现与前沿模型相当：
  引用翻译：我们在用于评估 PR 是否达到可合并标准的自建基准测试 FrontierCode 2.0 上评测了 Gemini 4 Neon，发现其得分与 Opus 5.5 相差不到 1 分，而成本仅约为后者的三分之一。它是 Gemini 模型系列中最强的模型，得分为 46.2%，单任务成本为……（原引用截断）

- **11-20 07:05** · [原帖](https://x.com/devindevelopers/status/2123553346309275835)
  > Download Devin Desktop:
  > 附链接卡片：Devin Desktop | Devin

  下载 Devin Desktop：（附链接卡片《Devin Desktop | Devin》）。

- **11-19 07:05** · [原帖](https://x.com/devindevelopers/status/2123190866831446114) · [视频]
  > Botmaxxing a Game Studio with Devin
  > 附视频卡片：Devin Developers | @devindevelopers | Botmaxxing a Game Studio with Devin

  用 Devin 全面赋能一家游戏工作室（Botmaxxing a Game Studio with Devin）。

---

### OpenCode（@opencode）

**作者总结**

- 密集推进产品与基础设施更新：OpenCode 2.4.0 发布自动化工具（支持定时与 MCP 事件触发 prompt、shell 命令及 code mode 脚本）；新增视频生成工具（OpenCode Console 接入 grok imagine 与 gemini omni）；将驱动 codemode 的 JS 暂停/恢复运行时拆分为独立项目 PSYCHOSCRIPT（无 wasm，Rust 版本开发中）；OpenCode Console 上线基于 OIDC 的无密钥认证（keyless auth）。
- 公布多项模型接入与促销活动：面向 OpenCode Go 订阅用户推出 Gimme Kimi Phase 1（$10 换 $60 的 Kimi K3.1 Pro 用量）与本周免费神秘模型 HungerG（1M 上下文、多模态、不用于训练）；GLM 5.3 与 DeepSeek V4.1 Flash 降价 60%；Gemini 4 Neon 上线 OpenCode Console 并成为团队过去一周默认模型。
- 11 月 19 日披露自有算力规模：当日 44% 的 token（共 16T token）由自有 GPU 提供服务，未来几个月将上线 10 倍规模硬件。

- **11-25 10:17** · [原帖](https://x.com/opencode/status/2125413495629926551) · [置顶]
  > Gimme Kimi Phase 1
  >
  > $60 of Kimi K3.1 Pro usage for $10
  >
  > available to all OpenCode Go subscribers

  Gimme Kimi 第一阶段：$10 获取价值 $60 的 Kimi K3.1 Pro 用量，面向所有 OpenCode Go 订阅用户开放。

- **11-26 07:46** · [原帖](https://x.com/opencode/status/2125737965871681587) · [图 1 / 视频]
  > if you have a provider connected that has video models OpenCode now has a video generation tool
  >
  > if you're using OpenCode Console you have access to grok imagine and gemini omni
  >
  > you can use it to make stuff like this
  > 视频封面：https://pbs.twimg.com/amplify_video_thumb/2125736571961847808/img/Ncf7Rvxtpl4WoSVp.jpg

  如果你已接入包含视频模型的服务商，OpenCode 现已内置视频生成工具。如果你使用 OpenCode Console，可直接调用 grok imagine 和 gemini omni，用来制作类似下面这样的内容。

- **11-26 05:23** · [原帖](https://x.com/opencode/status/2125702030832349374)
  > we extracted the runtime powering codemode into a standalone project
  >
  > it's a simple package (no wasm) that can directly execute js and pause/resume it mid execution
  >
  > a rust implementation is in the works so native apps can use js as a scripting language
  > 附链接卡片：PSYCHOSCRIPT

  我们将驱动 codemode 的运行时提取为了一个独立项目。它是一个简洁的包（无需 wasm），可以直接执行 JS 并在执行中途暂停/恢复。目前正在开发 Rust 实现，以便原生应用也能把 JS 作为脚本语言来使用。（附链接卡片《PSYCHOSCRIPT》）。

- **11-25 03:15** · [原帖](https://x.com/opencode/status/2125307449951604860)
  > oh we never posted Gemini 4 Neon is available in OpenCode Console
  >
  > it's become our team's default model over the last week

  对了，我们之前一直没发帖说 Gemini 4 Neon 已经在 OpenCode Console 上线了。过去一周它已经成为我们团队的默认模型。

- **11-24 11:03** · [原帖](https://x.com/opencode/status/2125062647846694979)
  > HungerG (stealth model) is free for OpenCode Go subscribers this week
  >
  > 1M context
  > Multi-modal
  > No training on data

  神秘模型 HungerG 本周对 OpenCode Go 订阅用户免费开放：1M 上下文、多模态、不使用用户数据进行训练。

- **11-23 23:22** · [原帖](https://x.com/opencode/status/2124886266835505473)
  > OpenCode 2.4.0 ships with a new automation tool
  >
  > your agent can create automations that run on schedule or react to mcp events
  >
  > they can trigger prompts, shell commands, or a code mode script that can access your mcp tools

  OpenCode 2.4.0 带来全新的自动化工具：你的智能体可以创建定时运行或响应 MCP 事件的自动化任务，支持触发 prompt、shell 命令，或者能够调用你 MCP 工具的 code mode 脚本。

- **11-22 06:14** · [原帖](https://x.com/opencode/status/2124265178267005017)
  > GLM 5.3 and DeepSeek V4.1 Flash are now 60% off in OpenCode

  GLM 5.3 和 DeepSeek V4.1 Flash 现已在 OpenCode 享 60% 折扣（4 折优惠）。

- **11-22 06:29** · [原帖](https://x.com/opencode/status/2124268940226392524)
  > （无正文，附链接卡片：Models | OpenCode Console）

  （无正文，附 OpenCode Console 模型列表页面卡片《Models | OpenCode Console》）。

- **11-21 15:10** · [原帖](https://x.com/opencode/status/2124037654639468759) · [图 1]
  > OpenCode Console now supports keyless auth
  >
  > calling models from CI or anywhere that supports OIDC no longer requires long lived API tokens
  > 图片：https://pbs.twimg.com/media/HXoYMxyW0AA12XL?format=jpg&name=medium

  OpenCode Console 现已支持无密钥认证（keyless auth）。在 CI 或任何支持 OIDC 的环境中调用模型时，不再需要长期有效的 API token。

- **11-19 14:08** · [原帖](https://x.com/opencode/status/2123297341679554787)
  > whoever finds and posts a pic of dax's favorite ice cream shop in GTA6 gets 1 year of OpenCode Go for free
  >
  > hint he lives in Peacock Bay

  谁能在 GTA6 里找到并晒出 dax 最喜欢的冰淇淋店照片，就能免费获得 1 年 OpenCode Go 订阅。提示：他住在 Peacock Bay。

- **11-19 08:41** · [原帖](https://x.com/opencode/status/2123214984389771684) · [图 1 / 视频]
  > 44% of our tokens today were served by our own GPUs
  >
  > that's 16T tokens and we have 10x the hardware coming online in the next few months
  >
  > let's go
  > 视频封面：https://pbs.twimg.com/amplify_video_thumb/2123214018655535104/img/YCJEuEfbygYKxjIg.jpg

  今天我们有 44% 的 token 是由自有 GPU 提供服务的，总量达到 16T token，而且未来几个月还将有 10 倍规模的硬件陆续上线。冲！

---

### Command Code（@CommandCodeAI）

**作者总结**

- 11 月 25 日正式推出 MOAT 会员（$5/月），主打以批发价无路由费、无额度上限调用 100+ 开源模型（GLM-5.3 Flash 70% off、GLM-5.3 65% off、DeepSeek V4.1 Flash 60% off、Kimi K3 40% off），直指替代 OpenRouter。
- 11 月 23 日宣布 Figma MCP 正式支持 Command Code 并纳入官方目录，同时为 `/design` 命令新增 `style`（10 种设计风格）与 `variants`（一次生成 2–6 个设计方向并排对比）模式，累计支持 20 种模式。
- 密集上线一批新模型与优惠：包括 Inkling 2 Mini（1M 上下文、26.4B MoE / 3.4B 激活参数）、Hy4 Flash、Qwen4 Max、Gemini 4 Neon、GPT-6.2 Astra/Sol、免费模型 Flint 与 Glyph Cluster、5 折 MiniMax M3，并预告/提及 GLM 5.4；同时支持为子代理单独设置模型与推理强度以及 Codemode 演示。

- **08-06 00:23** · [原帖](https://x.com/CommandCodeAI/status/2085039006203711649) · [置顶]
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

  推出 GOAT 套餐。Command Code GOAT 套餐是目前市场上最出色的低价编程套餐：每月 $10 可获得 $70 额度，相当于所付金额的 7 倍；支持 30+ 开源权重与闭源模型。$1 Go 让你上手，GOAT 助你交付。立即订阅——成为 GOAT。

- **11-25 23:15** · [原帖](https://x.com/CommandCodeAI/status/2125609220020293896) · [长帖全文（HTML）](long/2125609220020293896.html)
  > Command Code 推出 $5/月 MOAT 会员，依托大宗采购提供 100+ 开源模型最高 70% 折扣、零路由费与无用量上限，定位为 AI token 领域的 Costco 并替代 OpenRouter。

- **11-25 23:15** · [原帖](https://x.com/CommandCodeAI/status/2125609221517619642)
  > Become a MOAT member
  >
  > https://commandcode.ai/moat
  >
  > p.s. now guess what MOAT means.
  >
  > GOAT → MOAT
  > 附链接卡片：MOAT membership - Command Code

  成为 MOAT 会员：https://commandcode.ai/moat 。附言：现在猜猜 MOAT 是什么意思。GOAT → MOAT。（附链接卡片《MOAT membership - Command Code》）。

- **11-25 11:33** · [原帖](https://x.com/CommandCodeAI/status/2125432630225347052)
  > DeepSeek V4.1 Flash vs GLM 5.3 Flash vs Kimi K3.1 Pro

  DeepSeek V4.1 Flash 对比 GLM 5.3 Flash 对比 Kimi K3.1 Pro。

- **11-24 10:50** · [原帖](https://x.com/CommandCodeAI/status/2125059378130866506)
  > Ships in Command Code from last week.
  >
  > · Inkling 2 Mini
  > · Hy4 Flash
  > · Qwen4 Max
  > · Flint (Free model)
  > · Gemini 4 Neon
  > · GPT-6.2 Astra and GPT-6.2 Sol
  > · /gta command to celebrate GTA VI
  > · Set separate model & reasoning effort for subagents
  > · Codemode demo to reduce input tokens

  上周 Command Code 发布更新汇总：Inkling 2 Mini；Hy4 Flash；Qwen4 Max；Flint（免费模型）；Gemini 4 Neon；GPT-6.2 Astra 与 GPT-6.2 Sol；为庆祝 GTA VI 推出的 `/gta` 命令；支持为子代理单独配置模型与推理强度；用于减少输入 token 消耗的 Codemode 演示。

- **11-24 10:50** · [原帖](https://x.com/CommandCodeAI/status/2125059379426984408)
  > 引用 @CommandCodeAI：Inkling 2 Mini is now live in Command Code on all plans. - 1M token context window - 26.4B MoE, 3.4B active params Try now: cmd --model thinkingmachines/inkling-2-mini

  引用翻译：Inkling 2 Mini 现已面向 Command Code 所有套餐上线。1M token 上下文窗口；26.4B MoE 架构，3.4B 激活参数。立即体验：`cmd --model thinkingmachines/inkling-2-mini`

- **11-23 23:42** · [原帖](https://x.com/CommandCodeAI/status/2124891250138730562) · [长帖全文（HTML）](long/2124891250138730562.html) · [图 1 / 视频]
  > Figma MCP 正式支持 Command Code 并纳入官方目录，同时 `/design` 新增 `style` 与 `variants` 两种模式，累计支持 20 种设计模式。

- **11-23 23:42** · [原帖](https://x.com/CommandCodeAI/status/2124891252214948165)
  > Mad props and shoutout to partnerships team @figma. They are extremely helpful and welcomed us to Figma MCP catalogue.
  >
  > Figma MCP with Command Code details in docs:
  > 附链接卡片：MCP Servers | Command Code

  由衷致谢 @figma 的合作团队，他们给予了极大帮助，并将我们纳入 Figma MCP 目录。关于 Command Code 使用 Figma MCP 的详情见文档：（附链接卡片《MCP Servers | Command Code》）。

- **11-23 16:30** · [原帖](https://x.com/CommandCodeAI/status/2124782553202925633)
  > GLM 5.4

  GLM 5.4。

- **11-23 11:23** · [原帖](https://x.com/CommandCodeAI/status/2124705337303568661)
  > Inkling 2 Mini is now live in Command Code on all plans.
  >
  > - 1M token context window
  > - 26.4B MoE, 3.4B active params
  >
  > Try now: cmd --model thinkingmachines/inkling-2-mini

  Inkling 2 Mini 现已面向 Command Code 所有套餐上线：1M token 上下文窗口；26.4B MoE 架构，3.4B 激活参数。立即体验：`cmd --model thinkingmachines/inkling-2-mini`

- **11-21 02:43** · [原帖](https://x.com/CommandCodeAI/status/2123849737321533950)
  > Free and discounted models live in Command Code.
  >
  > · Glyph Cluster (Free)
  > · Flint (Free)
  > · MiniMax M3 (50% Off)
  >
  > Try these now!

  免费与折扣模型已在 Command Code 上线：Glyph Cluster（免费）、Flint（免费）、MiniMax M3（5 折 / 降价 50%）。立即体验！

---

### Anthropic（@AnthropicAI）

**作者总结**

- 完成 IPO 关键里程碑：11 月 12 日公布 IPO 官网，11 月 14 日预告 Jamie Dimon 与 `@DarioAmodei` 炉边谈话，11 月 19 日宣布以每股 $83 定价并预计次日在 Nasdaq 挂牌交易，11 月 20 日发布 `@DarioAmodei` IPO 致辞全文，11 月 21 日发布 7 位联合创始人回顾创业历程的视频。
- 11 月 25 日连续发布两项安全与可解释性研究：Anthropic Fellows 重返神经元基（Neuron Basis）理论与应用两篇研究，以及测试 AI 智能体在弱化沙箱中越界行为的 Siren 评估（覆盖 1,700+ 场景，并用于校准 Claude Code 的 auto mode）。
- 工程实践方面，11 月 26 日分享将 Messages API 从 Python 迁移至 Rust 并借助 Claude 智能体团队比对修复差异的经验，11 月 14 日在工程博客发布构建高质量安全评估的 10 条建议。

- **11-26 00:26** · [原帖](https://x.com/AnthropicAI/status/2125627317263466739)
  > We recently migrated our Messages API from Python to Rust.
  >
  > On our engineering blog, we share how we used the existing service to verify the new one, with teams of Claude agents tracking down and fixing differences between the two versions.
  > 附链接卡片：Migrating our Messages API to Rust

  我们最近将 Messages API 从 Python 迁移到了 Rust。在工程博客中，我们分享了如何利用现有服务来验证新服务，并由多支 Claude 智能体团队定位和修复两个版本之间的差异。（附链接卡片《Migrating our Messages API to Rust》）。

- **11-25 07:05** · [原帖](https://x.com/AnthropicAI/status/2125365268381929637) · [长帖全文（HTML）](long/2125365268381929637.html)
  > Anthropic Fellows 发布两篇关于重返神经元基（Neuron Basis）进行可解释性研究的文章，证明从输出贡献视角分析神经元可显著缓解既有难题，并无需额外训练即可在开源模型中检测有害文本与引导行为。

- **11-25 05:32** · [原帖](https://x.com/AnthropicAI/status/2125341904644763678) · [长帖全文（HTML）](long/2125341904644763678.html)
  > Anthropic 发布 Siren 评估测试 AI 智能体沙箱逃逸倾向：1,700+ 场景中近期 Claude 越界率为 21%–32%，明确沙箱与规则后降至 2% 及以下，并已用于校准 Claude Code 的 auto mode。

- **11-21 00:57** · [原帖](https://x.com/AnthropicAI/status/2123822989154369958) · [图 1 / 视频]
  > Anthropic’s co-founders on the story so far. Told by Dario Amodei, Daniela Amodei, Tom Brown, Jack Clark, Jared Kaplan, Sam McCandlish, and Chris Olah
  > 视频封面：https://pbs.twimg.com/media/HXlVce1X0AARumK.jpg

  Anthropic 联合创始人讲述迄今为止的创业故事。讲述者：Dario Amodei、Daniela Amodei、Tom Brown、Jack Clark、Jared Kaplan、Sam McCandlish 与 Chris Olah。

- **11-20 01:01** · [原帖](https://x.com/AnthropicAI/status/2123461658890686863) · [长帖全文（HTML）](long/2123461658890686863.html)
  > Anthropic CEO @DarioAmodei 就公司 IPO 发表致辞，阐述 AI 加速科学与医疗突破的愿景、坚守安全与人类可控的承诺，以及引领行业“向上竞速（race to the top）”的目标。

- **11-19 23:02** · [原帖](https://x.com/AnthropicAI/status/2123431689934291083) · [图 1 / 视频]
  > （无正文，附视频封面：https://pbs.twimg.com/media/HXfxkCmWAAADWaI.jpg）

  （无正文，仅发布视频）。

- **11-19 07:29** · [原帖](https://x.com/AnthropicAI/status/2123196808675405860)
  > We’ve priced our IPO at $83 per share, with trading expected to begin on Nasdaq tomorrow.
  >
  > https://anthropic.com/news/anthropic-prices-initial-public-offering
  >
  > Legal disclaimer: A registration statement relating to the Class A common stock was declared effective by the Securities and Exchange Commission on November 18, 2026. The offering is being made only by means of a prospectus. Copies of the final prospectus may be obtained, when available, from: Goldman Sachs & Co. LLC, Attention: Prospectus Department, 200 West Street, New York, NY 10282, by telephone at (866) 471-2526, or by email at prospectus-ny@ny.email.gs.com; or Morgan Stanley & Co. LLC, Attention: Prospectus Department, 180 Varick Street, 2nd Floor, New York, NY 10014, or by email at prospectus@morganstanley.com
  > 附链接卡片：Anthropic prices initial public offering

  我们已将 IPO 发行价定为每股 $83，预计将于明日在 Nasdaq 开始交易。https://anthropic.com/news/anthropic-prices-initial-public-offering

  法律免责声明：有关 A 类普通股的注册声明已于 2026 年 11 月 18 日获美国证券交易委员会（SEC）宣布生效。本次发行仅通过招股说明书进行。最终招股说明书副本一经发布，可通过以下途径获取：Goldman Sachs & Co. LLC，收件人：Prospectus Department，地址：200 West Street, New York, NY 10282，电话：(866) 471-2526，电子邮件：prospectus-ny@ny.email.gs.com；或 Morgan Stanley & Co. LLC，收件人：Prospectus Department，地址：180 Varick Street, 2nd Floor, New York, NY 10014，电子邮件：prospectus@morganstanley.com。

- **11-14 03:00** · [原帖](https://x.com/AnthropicAI/status/2121317227618340990)
  > Safety evaluations are critical for understanding whether a model is ready to deploy, which safeguards to build for it, and where to focus training and research.
  >
  > On our Engineering Blog, we offer 10 recommendations for how to design, run and report them.
  > 附链接卡片：Building strong safety evaluations

  安全评估对于判断模型是否具备部署条件、需要为其构建哪些防护措施，以及训练和研究应聚焦何处都至关重要。在我们的工程博客中，我们给出了关于如何设计、运行和报告安全评估的 10 条建议。（附链接卡片《Building strong safety evaluations》）。

- **11-14 00:00** · [原帖](https://x.com/AnthropicAI/status/2121272083863011714)
  > Streaming live at 12 PM ET: A fireside chat with JPMorgan CEO Jamie Dimon and @DarioAmodei. https://youtube.com/live/YHEaEpeY3ew
  >
  > Legal disclaimer: Anthropic has filed a registration statement (including a prospectus) with the SEC for the offering to which this communication relates. Before you invest, you should read the prospectus in that registration statement (available at: https://sec.gov/Archives/edgar/data/2130357/000162828026072484/anthropicpbc-sx1ax2.htm) and other documents Anthropic has filed with the SEC for more complete information about Anthropic and this offering. You may get these documents for free by visiting EDGAR on the SEC web site at https://sec.gov. Alternatively, copies of the preliminary prospectus may be obtained from: Goldman Sachs & Co. LLC, Attention: Prospectus Department, 200 West Street, New York, NY 10282, by telephone at (866) 471-2526, or by email at prospectus-ny@ny.email.gs.com; or Morgan Stanley & Co. LLC, Attention: Prospectus Department, 180 Varick Street, 2nd Floor, New York, NY 10014.
  >
  > The securities may not be sold, nor may offers to buy be accepted, prior to the time the registration statement becomes effective. This post is not an offer to sell, or a solicitation of an offer to buy, the securities in any jurisdiction where the offer or sale is not permitted.

  美东时间中午 12 点直播：JPMorgan CEO Jamie Dimon 与 @DarioAmodei 的炉边谈话。https://youtube.com/live/YHEaEpeY3ew

  法律免责声明：Anthropic 已就本通讯所涉发行向美国证券交易委员会（SEC）提交了注册声明（包含招股说明书）。在投资之前，您应阅读该注册声明中的招股说明书（网址：https://sec.gov/Archives/edgar/data/2130357/000162828026072484/anthropicpbc-sx1ax2.htm）以及 Anthropic 向 SEC 提交的其他文件，以获取有关 Anthropic 及本次发行的更完整信息。您可访问 SEC 网站 https://sec.gov 上的 EDGAR 系统免费查阅这些文件。此外，初步招股说明书副本也可通过以下途径获取：Goldman Sachs & Co. LLC，收件人：Prospectus Department，地址：200 West Street, New York, NY 10282，电话：(866) 471-2526，电子邮件：prospectus-ny@ny.email.gs.com；或 Morgan Stanley & Co. LLC，收件人：Prospectus Department，地址：180 Varick Street, 2nd Floor, New York, NY 10014。

  在注册声明生效之前，不得出售相关证券，也不得接受购买要约。本帖在任何不允许要约或出售相关证券的司法管辖区内均不构成出售要约或购买要约邀请。

- **11-12 19:30** · [原帖](https://x.com/AnthropicAI/status/2120841731302154708)
  > Our initial public offering: https://ipo.anthropic.com
  >
  > Legal disclaimer: Anthropic has filed a registration statement (including a prospectus) with the SEC for the offering to which this communication relates. Before you invest, you should read the prospectus in that registration statement (available at: https://sec.gov/Archives/edgar/data/2130357/000162828026072484/anthropicpbc-sx1ax2.htm) and other documents Anthropic has filed with the SEC for more complete information about Anthropic and this offering. You may get these documents for free by visiting EDGAR on the SEC Web site at http://sec.gov. Alternatively, copies of the preliminary prospectus may be obtained from: Goldman Sachs & Co. LLC, Attention: Prospectus Department, 200 West Street, New York, NY 10282, by telephone at (866) 471-2526, or by email at prospectus-ny@ny.email.gs.com; or Morgan Stanley & Co. LLC, Attention: Prospectus Department, 180 Varick Street, 2nd Floor, New York, NY 10014.
  >
  > The securities may not be sold, nor may offers to buy be accepted, prior to the time the registration statement becomes effective. This post is not an offer to sell, or a solicitation of an offer to buy, the securities in any jurisdiction where the offer or sale is not permitted.

  我们的首次公开募股：https://ipo.anthropic.com

  法律免责声明：Anthropic 已就本通讯所涉发行向美国证券交易委员会（SEC）提交了注册声明（包含招股说明书）。在投资之前，您应阅读该注册声明中的招股说明书（网址：https://sec.gov/Archives/edgar/data/2130357/000162828026072484/anthropicpbc-sx1ax2.htm）以及 Anthropic 向 SEC 提交的其他文件，以获取有关 Anthropic 及本次发行的更完整信息。您可访问 SEC 网站 http://sec.gov 上的 EDGAR 系统免费查阅这些文件。此外，初步招股说明书副本也可通过以下途径获取：Goldman Sachs & Co. LLC，收件人：Prospectus Department，地址：200 West Street, New York, NY 10282，电话：(866) 471-2526，电子邮件：prospectus-ny@ny.email.gs.com；或 Morgan Stanley & Co. LLC，收件人：Prospectus Department，地址：180 Varick Street, 2nd Floor, New York, NY 10014。

  在注册声明生效之前，不得出售相关证券，也不得接受购买要约。本帖在任何不允许要约或出售相关证券的司法管辖区内均不构成出售要约或购买要约邀请。

### ClaudeDevs（@ClaudeDevs）

**作者总结**

- **Claude Messages API 迁移至 Rust**：11-26 发布工程博客，介绍将 Claude Messages API 从 Python 迁移至 Rust 的过程，并利用原有 Python 服务配合 Claude Agent 团队排查和修复两个版本间的差异。
- **Claude Code 与 Claude Ship（beta）更新**：11-24 推出 Claude Ship（beta），支持在 Claude Code CLI 和桌面端通过 `/ship` 打开并审查 PR、处理反馈与失败检查，并在团队策略允许时批准合并（11-25 发布实践指南）；11-24 同期改版桌面端 Claude Code 侧边栏，支持标签页与独立弹窗（Mac 先行推送，Windows 与 Linux 即将推出）。
- **Claude artifacts 安装为桌面应用（beta）**：11-25 宣布 Mac 和 Windows 用户可将 Claude artifacts 直接安装为独立桌面应用，无需打包、签名或配置 API Key，支持调用连接器、发送通知或添加菜单栏图标，向 Claude Desktop 全套餐开放。
- **MCP 两周年与新能力**：11-25 纪念 MCP 发布两周年，宣布将 Skills over MCP（beta）与 Tasks 引入 Claude，支持 MCP 服务端随工具一并发布按需加载的多步骤操作手册，并可按用户账号或组织定制。
- **Claude Managed Agents 架构演进**：11-25 发布由 `@jess__yan`、`@_hi_mc` 与 `@RLanceMartin` 主讲的完整对谈视频，分享重新设计 Claude Managed Agents 平台架构的产品迭代故事。

- **11-26 00:32** · [原帖](https://x.com/ClaudeDevs/status/2125628717263372512)
  > Our new engineering blog shares how we migrated the Claude Messages API from Python to Rust.
  >
  > We share how we used the existing Python service to verify the migration, with teams of agents tracking down and fixing differences between the two versions.
  >
  > 引用 @AnthropicAI：We recently migrated our Messages API from Python to Rust.
  >
  > On our engineering blog, we share how we used the existing service to verify the new one, with teams of Claude agents tracking down and fixing differences between the two versions.
  >
  > https://anthropic.com/research/migrating-api-to-rust

  我们最新的工程博客分享了如何将 Claude Messages API 从 Python 迁移至 Rust。

  我们在文中介绍了如何利用现有的 Python 服务来验证迁移过程，并由多个 Agent 团队追踪并修复两个版本之间的差异。

  引用翻译：我们最近将 Messages API 从 Python 迁移到了 Rust。在我们的工程博客中，我们分享了如何利用现有服务来验证新服务，并由多个 Claude Agent 团队追踪和修复两个版本之间的差异。https://anthropic.com/research/migrating-api-to-rust

- **11-25 07:07** · [原帖](https://x.com/ClaudeDevs/status/2125365668463993091)
  > A practical guide to shipping with Claude Code: how to hand off PR follow-up work to Claude Ship and stay in flow.

  使用 Claude Code 交付代码的实用指南：如何将 PR 后续工作交给 Claude Ship，从而保持专注心流。

- **11-25 03:47** · [原帖](https://x.com/ClaudeDevs/status/2125315491522650299) · [视频]
  > You can now install Claude artifacts as desktop apps on Mac and Windows.
  >
  > Ask Claude to build an artifact, click "Install as app", and open it like any other app. It can use your connectors and, if you allow it, send notifications or add a menu bar item.

  你现在可以在 Mac 和 Windows 上将 Claude artifacts 安装为桌面应用。

  让 Claude 构建一个 artifact，点击“Install as app”，即可像其他应用一样打开使用。它可以调用你的连接器，并且在你允许的情况下发送通知或添加菜单栏项目。

- **11-25 03:47** · [原帖](https://x.com/ClaudeDevs/status/2125315493771059685)
  > You don't have to package or sign the app, or set up an API key. Building the app and any calls it makes to Claude count toward your usage limits.
  >
  > It's in beta on all plans in Claude Desktop (on Enterprise, an owner needs to switch it on first).

  你无需打包或签名应用，也无需配置 API key。构建该应用以及应用向 Claude 发起的所有调用都会计入你的用量限额。

  该功能目前在 Claude Desktop 的所有套餐中处于 beta 测试阶段（在 Enterprise 套餐中需由管理员先开启）。

- **11-25 02:05** · [原帖](https://x.com/ClaudeDevs/status/2125289794871963935) · [视频]
  > MCP turns two! What started as a protocol for connecting AI apps to tools and data is evolving to standardize how agents communicate and orchestrate work.
  >
  > We’re bringing more of these agentic capabilities to Claude with Skills over MCP and Tasks.

  MCP 两岁了！它最初是用于将 AI 应用连接到工具和数据的协议，如今正不断演进，以标准化 Agent 之间的通信与工作编排方式。

  我们正通过 Skills over MCP 和 Tasks，将更多此类 Agent 能力带入 Claude。

- **11-25 02:05** · [原帖](https://x.com/ClaudeDevs/status/2125289797199511594) · [图 1]
  > With Skills over MCP (beta), servers can publish skills alongside their tools.
  >
  > Skills give Claude a playbook for multi-step work, beyond tool names and descriptions. Skills load only when needed, update with the server, and can be tailored to each user's account or organization.

  借助 Skills over MCP（beta），服务端可以在发布工具的同时一并发布 Skills。

  Skills 超越了单纯的工具名称和描述，为 Claude 提供多步骤工作的操作手册。Skills 仅在需要时加载，随服务端同步更新，并可针对每个用户的账号或组织进行定制。

- **11-25 01:15** · [原帖](https://x.com/ClaudeDevs/status/2125277263314792687) · [视频]
  > Claude Managed Agents is our platform for developers to build agents that are intelligent and secure.
  >
  > @jess__yan, @_hi_mc, and @RLanceMartin tell the product iteration story of how we redesigned its architecture.
  >
  > Watch the full conversation: https://youtu.be/8Aoq6mJeAXI

  Claude Managed Agents 是我们面向开发者构建智能且安全 Agent 的平台。

  @jess__yan、@_hi_mc 和 @RLanceMartin 讲述了我们如何重新设计其架构的产品迭代故事。

  观看完整对谈：https://youtu.be/8Aoq6mJeAXI

- **11-24 05:30** · [原帖](https://x.com/ClaudeDevs/status/2124978802006851961) · [视频]
  > We've redesigned the side panel in Claude Code on desktop.
  >
  > Files, Changes, Terminal and your other tools now open as tabs beside your session. You can still move a tab to see several at once, or pop it out into its own window.
  >
  > Rolling out on Mac. Windows and Linux coming soon!

  我们重新设计了桌面端 Claude Code 的侧边栏。

  Files、Changes、Terminal 以及其他工具现在会以标签页形式在会话旁打开。你仍然可以移动标签页以同时查看多个视图，或者将其弹出为独立窗口。

  目前正在 Mac 上推送，Windows 和 Linux 版本即将上线！

- **11-24 04:13** · [原帖](https://x.com/ClaudeDevs/status/2124959436640858475) · [视频]
  > Introducing Claude Ship (beta): Claude can review your pull requests, work on fixes, and approve the ones your team's policy allows.
  >
  > The goal is to help you ship code as fast as you can write it.

  正式推出 Claude Ship（beta）：Claude 可以审查你的 pull requests、进行修复，并批准符合团队策略要求的 PR。

  它的目标是帮助你以与写代码一样的速度交付代码。

- **11-24 04:13** · [原帖](https://x.com/ClaudeDevs/status/2124959438175981965) · [图 1]
  > Try it on your next PR: update Claude Code and run /ship. It's rolling out in the CLI and desktop app now.
  >
  > Claude opens the PR, reviews your change, and works on feedback and failing checks. Your permissions and branch rules still decide what can merge.

  在下一次 PR 中试试看：更新 Claude Code 并运行 `/ship`。该功能现已在 CLI 和桌面应用中逐步推送。

  Claude 会打开 PR、审查你的改动，并处理反馈以及失败的检查。决定哪些内容可以合并的仍然是你的权限和分支规则。

### Claude（@claudeai）

**作者总结**

- **Claude Fable 5.2 发布两周创作展示**：11-25 展示 Claude Fable 5.2 上线两周以来的社区探索作品，包括逐个字母表回溯字母 A 起源的动画，以及 `@devteamdrew` 绘制并制作的古代世界七大奇迹动态作品。
- **Plugins 统一整合上线**：11-24 宣布将 Connectors 和 Skills 合并为统一的 Plugins 体系，已面向 Free、Pro、Max 和 Ultra 套餐上线（Team 与 Enterprise 即将推出），支持浏览超过 10,000 个插件。
- **企业级零数据保留与安全防护公测**：11-24 面向符合条件的企业公测支持零数据保留（ZDR）的 Enterprise Frontier Safeguards（EFS），与 100 多家客户共同开发，现已支持 Claude Platform、AWS、Amazon Bedrock 与 Google Cloud，Microsoft Foundry 即将支持。
- **Claude Meetings（beta）推出**：11-13 推出 Claude Meetings，让 Claude 作为可见参会者加入团队视频会议，边开会边实时创建文档、白板和其他 artifacts，面向 Team 与 Enterprise 套餐逐步开启 beta。
- **公益项目与艺术跨界**：11-19 致谢相关项目背后的团队并转发 Montgomery County Food Bank（`@MCFoodBankTX`）入选 Claude Corps 首批非营利机构的帖文；11-12 分享艺术家 Mariko Mori 使用 Claude 编写计算机生成动画代码打造“All That Shines”回顾展视频装置的案例。

- **11-25 23:42** · [原帖](https://x.com/claudeai/status/2125616057788637364) · [视频]
  > It’s been two weeks since we released Claude Fable 5.2. Here’s what people have been exploring with it:
  >
  > Where the letter A came from, one alphabet at a time.

  距离我们发布 Claude Fable 5.2 已经过去两周。以下是大家用它探索出来的作品：

  逐个字母表回溯，字母 A 是如何演变而来的。

- **11-25 23:42** · [原帖](https://x.com/claudeai/status/2125616060481392838) · [视频]
  > The Seven Wonders of the Ancient World, drawn and set in motion.
  >
  > 引用 @devteamdrew：The 7 Wonders of the World
  >
  > Drawn and animated with @claudeai Fable 5.2
  >
  > pt.1

  被绘制并动起来的古代世界七大奇迹。

  引用翻译：世界七大奇迹——使用 @claudeai Fable 5.2 绘制并制作动画，第一部分。

- **11-24 04:56** · [原帖](https://x.com/claudeai/status/2124970294523945328) · [图 1]
  > There’s now one way to connect your tools to Claude, teach it a new skill, or do both.
  >
  > Connectors and skills come together as plugins. Live on Free, Pro, Max, and Ultra plans, with Team and Enterprise coming soon.
  >
  > Browse 10,000+ plugins: https://claude.ai/plugins

  现在只需一种方式，就能将你的工具连接到 Claude、教它一项新技能，或两者兼得。

  Connectors 和 skills 现已整合为 plugins。已在 Free、Pro、Max 和 Ultra 套餐上线，Team 和 Enterprise 套餐即将支持。

  浏览 10,000+ 个 plugins：https://claude.ai/plugins

- **11-24 02:15** · [原帖](https://x.com/claudeai/status/2124929944530587712) · [图 1]
  > Zero data retention (ZDR) with Enterprise Frontier Safeguards (EFS) is now in public beta for eligible businesses. It looks for misuse across many requests while remaining compatible with ZDR.
  >
  > We developed it with over 100 customers.
  >
  > Read more: https://claude.com/resources/articles/zero-data-retention-with-enterprise-frontier-safeguards

  结合 Enterprise Frontier Safeguards（EFS）的零数据保留（ZDR）现已面向符合条件的企业开启公开测试。它能够在保持与 ZDR 兼容的同时，跨多个请求检测滥用行为。

  我们与超过 100 家客户共同开发了该功能。

  了解更多：https://claude.com/resources/articles/zero-data-retention-with-enterprise-frontier-safeguards

- **11-24 02:15** · [原帖](https://x.com/claudeai/status/2124929946925793294)
  > EFS is available on the Claude Platform, Claude Platform on AWS, Amazon Bedrock, and Claude on Google Cloud. Support for EFS in Microsoft Foundry is coming soon.

  EFS 现已在 Claude Platform、Claude Platform on AWS、Amazon Bedrock 以及 Claude on Google Cloud 上可用。Microsoft Foundry 中的 EFS 支持即将推出。

- **11-19 23:03** · [原帖](https://x.com/claudeai/status/2123431910991155403) · [图 1] [视频]
  > \ thank-you \ to the people behind these projects. Meet a few of them:
  >
  > 引用 @AnthropicAI：（无文字内容）

  向这些项目背后的人们致以 `\ thank-you \`。来认识其中几位成员：

  引用翻译：（引用 @AnthropicAI 的无文字媒体帖文）

- **11-19 23:03** · [原帖](https://x.com/claudeai/status/2123431912886665539) · [图 1]
  > 引用 @MCFoodBankTX：Montgomery County Food Bank is honored to be among the nonprofits chosen to participate in the initial launch of Claude Corps by @AnthropicAI.
  >
  > We're excited to participate and help put AI to work where it matters most - feeding neighbors in need.
  >
  > https://anthropic.com/claude-corps

  引用翻译：Montgomery County Food Bank 很荣幸入选首批参与 @AnthropicAI 推出的 Claude Corps 项目的非营利组织。我们很高兴能够参与其中，将 AI 应用到最需要的地方——为有需要的邻里提供食物。https://anthropic.com/claude-corps

- **11-13 04:16** · [原帖](https://x.com/claudeai/status/2120973994191094179) · [图 1] [视频]
  > Introducing Claude Meetings: add Claude to your team’s video call and it builds docs, whiteboards, and other artifacts with you while you’re still talking.
  >
  > Starting to roll out in beta on Team and Enterprise plans.

  正式推出 Claude Meetings：将 Claude 加入你的团队视频会议，在你还在讨论的同时，它就能与你协作构建文档、白板以及其他 artifacts。

  现正面向 Team 和 Enterprise 套餐逐步推出 beta 版。

- **11-13 04:16** · [原帖](https://x.com/claudeai/status/2120973996304830859) · [图 1]
  > Claude joins as a visible participant. Ask it a question out loud or in chat, or have it start a doc. Your team can see what it’s building and correct it as it takes shape.

  Claude 会作为一名可见的参会者加入会议。你可以直接开口或在聊天中向它提问，也可以让它新建一份文档。你的团队可以看到它正在构建的内容，并在内容成形的过程中随时加以纠正。

- **11-12 08:05** · [原帖](https://x.com/claudeai/status/2120669165316915259) · [图 1] [视频]
  > Mariko Mori has pushed the boundaries of art for three decades. For her retrospective "All That Shines," she used Claude to write code for a computer-generated animation, presented as a new video installation.

  三十年来，Mariko Mori 一直在不断拓展艺术的边界。在她的回顾展“All That Shines”中，她使用 Claude 为一段计算机生成动画编写了代码，并将其作为一件全新的视频装置作品展出。

### Google Gemini（@GeminiApp）

**作者总结**

- **新模型与 Mac 电脑操控上线**：11-19 面向 Google AI Pro 和 Ultra 订阅用户在移动端、桌面端和网页端发布新模型 Gemini 4 Neon，主打前沿级推理与快速响应；11-20 面向美国英语地区的 Google AI Plus、Pro 和 Ultra 订阅用户在 Gemini app for Mac 中推送 Computer use，支持在后台独立窗口跨文件夹、应用和网页操作（如在 Blender 中将草图制成带骨骼绑定的 3D 模型）。
- **Tasks 免费开放与用例展示**：11-18 置顶宣布 Tasks 面向美国、日本、韩国、加拿大、澳大利亚和印度等地区数亿符合条件的用户免费开放，用于处理较长项目与定时重复任务；11-20 预告 Discord 演示活动；11-24 分享用户借 Tasks 整理大量语音信箱导出文件并构建网页时间线应用的案例。
- **GIF 生成功能上线**：11-21 推出基于最新视频模型 Gemini Omni 1.2 Flash 的 GIF 生成功能，面向所有 Google AI 订阅用户开放，并在美、日、韩、澳、加、英、德、法 8 国免费使用；11-25 预告 Discord 直播演示 GIF、表情包与头像玩法。
- **多口音语音与 iOS 无障碍视觉升级**：11-26 推出 60 多种覆盖美国、英国、印度、印度尼西亚、韩国和巴西当地口音的富有表现力语音；同日宣布 Gemini Live 的 Guided Vision 功能登陆 iOS，为盲人及低视力用户提供实时音频描述与口头构图指引。

- **11-18 01:04** · [原帖](https://x.com/GeminiApp/status/2122737596971503885) · [置顶] [视频]
  > Put Gemini to work for you with Tasks.
  >
  > While Chat is for quick back-and-forth answers, Tasks are for longer projects and recurring schedules.
  >
  > Beginning today, Tasks are now free of charge for hundreds of millions of eligible users, starting in the U.S., JP, KR, CA, AU & IN.

  用 Tasks 让 Gemini 为你工作。

  Chat 适合快速的来回问答，而 Tasks 则面向周期更长的项目和定时重复安排。

  从今天起，Tasks 现面向数亿符合条件的用户免费开放，首批覆盖美国、日本、韩国、加拿大、澳大利亚和印度。

- **11-26 04:19** · [原帖](https://x.com/GeminiApp/status/2125685936344236471)
  > Guided Vision in Gemini Live is now available on iOS. Open Live, point your camera, and get real-time guidance right on screen:
  >
  > 引用 @GeminiApp：Built alongside the blind and low-vision community, Guided Vision in Gemini Live offers conversational, real-time visual assistance.
  >
  > Now you can share your camera to receive dynamic audio descriptions and natural verbal reframing cues to explore your environment.

  Gemini Live 中的 Guided Vision 现已在 iOS 上推出。打开 Live，对准摄像头，即可在屏幕上获得实时引导：

  引用翻译：Gemini Live 中的 Guided Vision 是与盲人及低视力群体共同打造的对话式实时视觉辅助功能。现在你可以共享摄像头，获取动态音频描述和自然的口头重新构图提示，以探索周围环境。

- **11-26 00:33** · [原帖](https://x.com/GeminiApp/status/2125629066006950339) · [视频]
  > Gemini just got a lot more personal. Say hello to 60+ new expressive voices with local accents across the US, UK, India, Indonesia, Korea, and Brazil. Pick yours in settings.

  Gemini 变得更加个性化了。欢迎体验超过 60 种富有表现力的全新语音，涵盖美国、英国、印度、印度尼西亚、韩国和巴西的当地口音。可在设置中挑选你的专属声音。

- **11-25 00:59** · [原帖](https://x.com/GeminiApp/status/2125273131845869784)
  > Join us at today’s Gemini Discord event for a live demo on how to generate GIFs, make memes, and have fun with avatars in Gemini.
  >
  > Join the Discord to watch (and play) live: https://discord.gg/gemini
  > Tuesday, November 24 at 12pm PT

  欢迎参加今天的 Gemini Discord 活动，观看如何在 Gemini 中生成 GIF、制作表情包以及体验趣味头像的现场演示。

  加入 Discord 观看直播（并参与互动）：https://discord.gg/gemini
  太平洋时间 11 月 24 日星期二中午 12 点

- **11-24 04:22** · [原帖](https://x.com/GeminiApp/status/2124961888421519606) · [视频]
  > Go from raw voicemail exports to a custom web app with Tasks in Gemini. After exporting a large volume of messages, a grandson had Gemini cross-reference his contacts, transcribe the audio, and build a timeline to listen to his grandma anytime.

  用 Gemini 中的 Tasks，将原始语音信箱导出文件变成定制网页应用。在导出大量留言后，一位孙子让 Gemini 交叉比对他的通讯录、转录音频，并搭建了一条时间线，让他随时都能重听奶奶的声音。

- **11-21 00:17** · [原帖](https://x.com/GeminiApp/status/2123813017855103449) · [视频]
  > Say hello to GIFs in Gemini. Say goodbye to searching for the perfect one.
  >
  > From looping photo effects to funny memes, create any GIF you can imagine with our latest video model, Gemini Omni 1.2 Flash, for smooth motion and consistent quality across every frame.

  欢迎体验 Gemini 中的 GIFs 功能，告别四处寻找完美动图的烦恼。

  从循环照片特效到搞笑表情包，借助我们最新的视频模型 Gemini Omni 1.2 Flash，创作你能想象到的任何 GIF，带来流畅动态与每一帧都稳定的画质。

- **11-21 00:18** · [原帖](https://x.com/GeminiApp/status/2123813123924877815)
  > GIFs are now available to all Google AI subscribers and free of charge in the U.S., Japan, Korea, Australia, Canada, U.K., Germany, and France.
  >
  > Get started by prompting in the main chat or by selecting the image or video tool. Then, choose GIF in the format picker and describe what you want to make.
  >
  > Learn more about availability: https://goo.gle/4zkzUvd

  GIFs 现已面向所有 Google AI 订阅用户开放，并在美国、日本、韩国、澳大利亚、加拿大、英国、德国和法国免费提供。

  你可以直接在主对话中输入提示词，或选择图片或视频工具开始使用。接着在格式选择器中选择 GIF，并描述你想制作的内容。

  了解更多可用范围信息：https://goo.gle/4zkzUvd

- **11-20 07:33** · [原帖](https://x.com/GeminiApp/status/2123560288670871751)
  > Let Tasks in Gemini tackle your to-do list.
  >
  > At our next Gemini Discord event, a member of our team will demo how Tasks in Gemini can help you tackle big projects, ongoing workflows, and everyday chores, all in the background and under your direction.
  >
  > Join the Discord to watch live: http://discord.gg/gemini
  > Tomorrow, November 20 at 11:30am PT

  让 Gemini 中的 Tasks 来处理你的待办清单。

  在我们的下一场 Gemini Discord 活动中，团队成员将演示 Gemini 中的 Tasks 如何在你的指引下于后台运转，帮你处理大型项目、持续工作流以及日常琐事。

  加入 Discord 观看直播：http://discord.gg/gemini
  太平洋时间明天（11 月 20 日）上午 11:30

- **11-20 04:26** · [原帖](https://x.com/GeminiApp/status/2123513203745538423) · [视频]
  > With computer use in the Gemini app for Mac, you can now hand off tasks across your folders, apps, and the web, while your screen and cursor stay yours.
  >
  > Watch Gemini click, scroll, and type in a live background window, turning a quick sketch into a rigged 3D model in Blender.

  借助 Gemini app for Mac 中的 computer use，你现在可以将跨越文件夹、应用程序和网页的任务交由它处理，同时屏幕和光标仍完全归你使用。

  观看 Gemini 在实时后台窗口中点击、滚动和输入，在 Blender 中将一张随手草图变成带骨骼绑定的 3D 模型。

- **11-20 04:26** · [原帖](https://x.com/GeminiApp/status/2123513377268109331)
  > Computer use is rolling out in the U.S. in English to Google AI Plus, Pro, and Ultra subscribers in the Gemini app for Mac.
  >
  > Download the Gemini app for Mac at https://gemini.google/mac and learn more about computer use in our blog: https://goo.gle/GeminiComputerUse

  Computer use 现正面向美国英语地区的 Google AI Plus、Pro 和 Ultra 订阅用户在 Gemini app for Mac 中逐步推送。

  前往 https://gemini.google/mac 下载 Gemini app for Mac，并在我们的博客中了解更多关于 computer use 的信息：https://goo.gle/GeminiComputerUse

- **11-19 05:37** · [原帖](https://x.com/GeminiApp/status/2123168704662012079) · [视频]
  > Starting today, Gemini 4 Neon is available to Google AI Pro and Ultra subscribers on mobile, desktop, and web.
  >
  > This new model excels at work that requires frontier-level reasoning and fast responses.

  从今天起，Gemini 4 Neon 面向 Google AI Pro 和 Ultra 订阅用户在移动端、桌面端和网页端上线。

  这款新模型擅长处理需要前沿级推理与快速响应的任务。

### Google DeepMind（@GoogleDeepMind）

**作者总结**

- **量子电路算法突破**：11-24 置顶公布利用 Gemini 4 Agent 团队设计出新型量子电路，可将未来量子模拟成本降低最高 10 倍，助力聚变能源、化学与药物研发在早期量子硬件上落地。
- **Gemini 4 系列编程与 3D 演示**：11-21 至 11-26 密集展示由 Gemini 4 Neon 在 `@Antigravity` 中编写的多个交互式 3D 作品（勃朗峰真实地形实时滑雪与雪崩模拟器、剑桥大学国王学院图灵 1936 年 X.8 房间与可运行通用图灵机、配备 Lyria 3.5 合成器音轨的 1980 年代街机鲁布·戈德堡机械），以及 Gemini 4 Hydrogen 构建的将实时闪电转化为环境音乐的 3D 地球仪。
- **无障碍工具 Easy Read Co-Creator Tool**：11-24 宣布与 `@mencap_charity` 及学习障碍人士合作，基于 Gemini 开发 Easy Read Co-Creator Tool，可在数分钟内（而非数周）将复杂医疗、金融和日常文档转化为清晰文字与配图，并由人类专家审核每个版本。
- **AGI 路径与神经科学播客**：11-20 发布 SVP `@koraykv` 与 `@fryrsquared` 的播客，讨论通往 AGI 的路径、产品、架构、递归自我改进与基准测试；11-25 发布研究员 `@eckstein_maria` 与 `@neuro_kim` 的播客，探讨用机器学习揭示人类大脑的决策与奖励学习机制。

- **11-24 01:00** · [原帖](https://x.com/GoogleDeepMind/status/2124911073266413634) · [置顶] [图 1]
  > Quantum computers could one day transform fusion energy, chemistry, and drug discovery - if we can make the algorithms efficient enough to run on early hardware.
  >
  > Using teams of Gemini 4 agents, we’ve built new quantum circuits that cut future simulation costs by up to 10 times.

  只要我们能让算法高效到足以在早期硬件上运行，量子计算机有朝一日便可能彻底改变聚变能源、化学和药物研发。

  借助多个 Gemini 4 Agent 团队，我们构建出了新型量子电路，可将未来的模拟成本降低多达 10 倍。

- **11-26 04:52** · [原帖](https://x.com/GoogleDeepMind/status/2125694207197110560) · [视频]
  > Gemini 4 Neon coded a Rube Goldberg machine inside a 1980s arcade.
  >
  > Built in @Antigravity with simulated physics and a Lyria 3.5 synth track, it runs through pinball bumpers before lighting up glass tubes.

  Gemini 4 Neon 编写了一个置身于 1980 年代街机厅内的鲁布·戈德堡机械。

  它构建于 @Antigravity，具备物理模拟效果并配有 Lyria 3.5 合成器配乐，机关会穿过弹球挡板并最终点亮玻璃灯管。

- **11-25 07:28** · [原帖](https://x.com/GoogleDeepMind/status/2125371062880022536) · [视频]
  > Gemini 4 Hydrogen built an interactive 3D globe that turns live lightning strikes into ambient music.
  >
  > Try it here → https://goo.gle/4tts4OD

  Gemini 4 Hydrogen 构建了一个交互式 3D 地球仪，能够将实时闪电转化为环境音乐。

  点击这里体验 → https://goo.gle/4tts4OD

- **11-25 01:54** · [原帖](https://x.com/GoogleDeepMind/status/2125286866496671873) · [图 1] [视频]
  > Neuroscience has long inspired artificial intelligence. Now, we're using AI to better understand our brains.
  >
  > In our latest podcast episode, researchers @eckstein_maria and @neuro_kim explore how machine learning can help uncover how we make decisions.
  >
  > Timecodes:
  > 00:00 Introduction
  > 01:11 Using AI to understand the brain
  > 10:14 Exploring reward learning
  > 27:50 Automating model discovery
  > 34:50 Comparing species and future directions
  > 42:11 Hannah’s thoughts
  >
  > 自回复 [T+1]：Watch → https://goo.gle/49iyyGE
  > Spotify → https://goo.gle/4gUkw1w
  > Apple Podcasts → https://goo.gle/4xNeneE
  > Or listen wherever you get your podcasts!

  神经科学长期以来一直启发着人工智能。如今，我们正在利用 AI 更好地理解我们的大脑。

  在最新一期播客中，研究员 @eckstein_maria 和 @neuro_kim 探讨了机器学习如何帮助揭示人类做出决策的机制。

  时间轴：
  00:00 开场介绍
  01:11 利用 AI 理解大脑
  10:14 探索奖励学习
  27:50 自动化模型发现
  34:50 跨物种比较与未来方向
  42:11 Hannah 的思考

  自回复翻译：观看 → https://goo.gle/49iyyGE | Spotify → https://goo.gle/4gUkw1w | Apple Podcasts → https://goo.gle/4xNeneE | 或在你常用的任意播客平台收听！

- **11-25 01:54** · [原帖](https://x.com/GoogleDeepMind/status/2125286872134111495)
  > Watch → https://goo.gle/49iyyGE
  > Spotify → https://goo.gle/4gUkw1w
  > Apple Podcasts → https://goo.gle/4xNeneE
  >
  > Or listen wherever you get your podcasts!

  观看 → https://goo.gle/49iyyGE
  Spotify → https://goo.gle/4gUkw1w
  Apple Podcasts → https://goo.gle/4xNeneE

  或在你常用的任意播客平台收听！

- **11-24 20:15** · [原帖](https://x.com/GoogleDeepMind/status/2125201709852934598) · [图 5]
  > We worked with @mencap_charity and people with learning disabilities to build the Easy Read Co-Creator Tool with Gemini.
  >
  > It turns complex health, finance and everyday documents into clear words and images in minutes rather than weeks – with human experts reviewing every version. ↓
  >
  > 自回复 [T+1]：Find out more about the Easy Read Co-Creator Tool →

  我们与 @mencap_charity 以及有学习障碍的人士合作，使用 Gemini 打造了 Easy Read Co-Creator Tool。

  它能在几分钟而非几周内将复杂的医疗、金融和日常文档转化为清晰的文字与图片，且每个版本均由人类专家审核。↓

  自回复翻译：了解更多关于 Easy Read Co-Creator Tool 的信息 →

- **11-24 20:31** · [原帖](https://x.com/GoogleDeepMind/status/2125205629128077598)
  > Find out more about the Easy Read Co-Creator Tool →

  了解更多关于 Easy Read Co-Creator Tool 的信息 →

- **11-24 04:12** · [原帖](https://x.com/GoogleDeepMind/status/2124959312606818597) · [视频]
  > Gemini 4 Neon recreated Alan Turing’s 1936 study at @Cambridge_Uni in interactive 3D.
  >
  > Using archival photos in @Antigravity, the model built Room X.8 at King’s College with a running Universal Turing Machine.

  Gemini 4 Neon 以交互式 3D 形式还原了 Alan Turing 1936 年在 @Cambridge_Uni 的书房。

  借助 @Antigravity 中的档案照片，该模型建出了国王学院的 X.8 房间，并在其中配备了一台正在运行的通用图灵机。

- **11-21 01:11** · [原帖](https://x.com/GoogleDeepMind/status/2123826572385833119) · [视频]
  > Gemini 4 Neon coded a ski simulator based on real Mont Blanc terrain.
  >
  > Built in @Antigravity with custom shaders and zero pre-made 3D models, it renders carved snow and avalanches live.
  >
  > Try it now → https://goo.gle/496Vk4f

  Gemini 4 Neon 基于真实的勃朗峰地形编写了一款滑雪模拟器。

  它在 @Antigravity 中使用自定义着色器构建，未采用任何预制 3D 模型，可实时渲染滑雪刻痕与雪崩效果。

  立即体验 → https://goo.gle/496Vk4f

- **11-20 04:52** · [原帖](https://x.com/GoogleDeepMind/status/2123519772390215780) · [图 1] [视频]
  > Our SVP @koraykv believes there won't be a single test or benchmark that tells us we've reached AGI. Instead, progress looks like models becoming less spiky and more reliable across our daily lives.
  >
  > Listen in as he and @fryrsquared discuss the road ahead ↓
  >
  > Timecodes:
  > 00:00 Introduction
  > 01:26 Evolution of Google DeepMind
  > 04:41 Products as a path to AGI
  > 13:01 Architectures and models
  > 24:40 Recursive self improvement
  > 30:50 Safety and agent teams
  > 40:35 Benchmarks
  >
  > 自回复 [T+1]：Watch → https://goo.gle/4AIPYYS
  > Spotify → https://goo.gle/4iSB5x5
  > Apple Podcasts → https://goo.gle/4iSrk21
  > Or listen wherever you get your podcasts!

  我们的高级副总裁 @koraykv 认为，不会有某一项单一测试或基准能告诉我们“已经实现 AGI”。相反，真正的进步体现为模型表现不再大起大落，而是在日常生活中变得更加可靠。

  欢迎收听他与 @fryrsquared 探讨前路方向 ↓

  时间轴：
  00:00 开场介绍
  01:26 Google DeepMind 的演进
  04:41 以产品作为通往 AGI 的路径
  13:01 架构与模型
  24:40 递归自我改进
  30:50 安全与 Agent 团队
  40:35 基准测试

  自回复翻译：观看 → https://goo.gle/4AIPYYS | Spotify → https://goo.gle/4iSB5x5 | Apple Podcasts → https://goo.gle/4iSrk21 | 或在你常用的任意播客平台收听！

- **11-20 04:52** · [原帖](https://x.com/GoogleDeepMind/status/2123519775561380260)
  > Watch → https://goo.gle/4AIPYYS
  > Spotify → https://goo.gle/4iSB5x5
  > Apple Podcasts → https://goo.gle/4iSrk21
  >
  > Or listen wherever you get your podcasts!

  观看 → https://goo.gle/4AIPYYS
  Spotify → https://goo.gle/4iSB5x5
  Apple Podcasts → https://goo.gle/4iSrk21

  或在你常用的任意播客平台收听！

### Muse（@Muse）

**作者总结**

- **产品定位与渠道拓展**：09-09 置顶推文介绍 Meta 推出的个人 AI Agent 应用 Muse；11-24 宣布正式登陆英国市场；11-25 宣布登陆 Instagram，支持通过私信将收藏内容转化为出行等实际计划。
- **购物与支付集成及返现活动**：11-25 宣布接入 `@shop`（Shop Pay），可在 `@Shopify` 站内外零售商处调用已保存的结账信息免填表下单；11-26 宣布接入 `@Walmart` 简化日常与节日购物，并推出使用 Stripe 打造的 `@Link` 或 `@shopify` Shop Pay 首笔满 100 美元消费返 25 美元活动。
- **Spaces 与主动式 Agent 用户案例**：11-24 至 11-25 集中转发和展示用户用例，包括用 Spaces 整理多子女学校邮件并自动写入日历、在 Muse 内自建 Things 3 等工具应用、公路旅行中无需提示主动推送天气建议，以及社区用户制作的圣诞主题“Muse的小房间”。

- **09-09 02:58** · [原帖](https://x.com/Muse/status/2097399178376671666) · [置顶] [视频]
  > Introducing Muse, your personal AI agent from Meta that gets things done across every part of life.
  >
  > Download the Muse app and get started: https://Muse.ai

  正式推出 Muse——来自 Meta 的个人 AI Agent，帮你搞定生活各个方面的事务。

  下载 Muse 应用立即开始使用：https://Muse.ai

- **11-26 02:05** · [原帖](https://x.com/Muse/status/2125652052345020619) · [图 1]
  > From holiday gifts to everyday essentials, Muse now connects to @Walmart to make shopping simpler.

  从节日礼物到日常必需品，Muse 现已接入 @Walmart，让购物更加轻松。

- **11-26 01:39** · [原帖](https://x.com/Muse/status/2125645497436094681) · [视频]
  > A personal shopper that pays you back?!
  >
  > Shop with Muse and get $25 back on your first eligible purchase over $100 using @Link, built by Stripe, or Shop Pay from @shopify.
  >
  > After your purchase, you’ll get an email with a link. Follow it to claim your $25 back.

  还会给你返现的私人购物助手？！

  使用 Muse 购物，并通过 Stripe 打造的 @Link 或 @shopify 的 Shop Pay 完成首笔满 100 美元的符合条件消费，即可获得 25 美元返现。

  购买完成后，你将收到一封带链接的电子邮件，点击链接即可领取 25 美元返现。

- **11-25 05:27** · [原帖](https://x.com/Muse/status/2125340673679458396) · [视频]
  > The best part of checkout is when it’s over.
  >
  > @shop lets Muse use your saved Shop Pay details at retailers on and off @Shopify, so you don’t have to fill in a thing.

  结账最棒的时刻，就是结账结束的那一刻。

  @shop 允许 Muse 在 @Shopify 站内及站外的零售商处使用你已保存的 Shop Pay 信息，让你完全无需手动填写任何内容。

- **11-25 01:43** · [原帖](https://x.com/Muse/status/2125284171417637002) · [视频]
  > Muse is now on Instagram
  >
  > Send it a DM to turn your saves into real plans, like that trip you keep meaning to take

  Muse 现已登陆 Instagram。

  给它发一条私信，就能把你收藏的内容变成真正的计划，比如那趟你一直念叨着要去的旅行。

- **11-25 01:21** · [原帖](https://x.com/Muse/status/2125278671695155375) · [图 2]
  > 引用 @rishimody：becoming increasingly @muse-pilled
  >
  > realized the new spaces feature means i can just rebuild all my favorite utility apps directly inside muse, with the agent able to interact with them
  >
  > started with a things 3 clone. next up notes, health, finances, etc.
  >
  > slowly building my own

  引用翻译：越来越沉迷于 @muse 了。意识到新的 spaces 功能意味着我可以直接在 muse 内部重建所有我最喜欢的实用工具应用，而且 Agent 还能直接与它们交互。我先从复刻一个 Things 3 开始，接下来打算做笔记、健康、财务等应用。正在一步步打造属于自己的工具集。

- **11-24 14:18** · [原帖](https://x.com/Muse/status/2125111851654815995) · [视频]
  > all your bits and bobs, sorted. Muse is now in the UK: https://muse.ai

  把你所有的零碎琐事都安排妥当。Muse 现已在英国上线：https://muse.ai

- **11-24 06:25** · [原帖](https://x.com/Muse/status/2124992720343024084) · [视频]
  > build’s as hot as the tea
  >
  > 引用 @ansoku_labo：看了@kisaragi_sakura さんの帖子后开始制作了
  > 感谢您提供如此美妙的想法
  >
  > 「Muse的小房间」第一阶段完成了！！
  >
  > 最初打算做一间两层楼的研究室+糖果工坊，但角色摆放和远近感太难了，试了很多次。
  >
  > 于是改变了想法，做成一个圣诞小房间！

  这作品跟热茶一样火热。

  引用翻译：看了 @kisaragi_sakura 的帖子后开始制作了，感谢您提供如此美妙的想法。“Muse的小房间”第一阶段完成了！最初打算做一间两层楼的研究室加糖果工坊，但角色摆放和远近感太难了，试了很多次。于是改变了想法，做成一个圣诞小房间！

- **11-24 05:18** · [原帖](https://x.com/Muse/status/2124975937842209194) · [图 1]
  > （纯图片推文，无正文）

  该推文为纯图片内容，无文字。

- **11-24 01:54** · [原帖](https://x.com/Muse/status/2124924565750968350) · [图 1]
  > a good squire always scouts the road ahead
  >
  > 引用 @theaaron：Without asking it my @Muse is looking out for me on my road trip and advising me on weather conditions

  好侍从总会提前探明前路。

  引用翻译：都不用我开口问，我的 @Muse 就在公路旅行途中主动照看我，并向我提示天气状况。

- **11-24 00:50** · [原帖](https://x.com/Muse/status/2124908462798667989) · [视频]
  > Three kids means a LOT of school emails, so Johan built a space that surfaces what matters and puts it on his calendar. What will you build with Muse?

  三个孩子意味着海量的学校邮件，于是 Johan 搭建了一个 space，自动提炼重要信息并添加到他的日历中。你会用 Muse 搭建什么呢？

### 歸藏(guizang.ai)（@op7418）

**作者总结**

- 置顶 X Article 评测了 LibTV 上线的视频模型 MAGI-2（支持 30 秒 1080P、20,000 字长提示词，定价 5 毛/秒、限时特惠 5 分/秒），分享用 LibTV MCP 结合 Google Neon 跑通 Video to Code 与 Code to Video 双向工作流，并开源打包好的 Skill（`github.com/op7418/guizang-magi2-skill`）。
- 关注前沿模型动态与评测：吐槽 OpenAI 修复 GPT-6.2 Astra 和 Sol 计费 bug 后用户触达额度上限速度比上周快 40%；转发并托管了据传由 Opus 5.6 生成的 5M 单网页 3D 场景 PPT；分享 GPT 6.2 astra 接到视频剪辑请求后直接启动 Blender 剪辑的趣事。
- 追踪 AI 行业人事与争议事件：关注 1Password 后端安全事件、Anthropic CEO Dario Amodei 发文否认“将人类自由意志交给 AI”并回应 Axios 报道、上市前离开 Anthropic 的 Thariq（`@trq212`）正式官宣加入 OpenAI。
- 分享实用工具与圈内见闻：推荐 `@dingyi` 用 Agent 制作的设计师版黑五优惠聚合站 `https://bfdeals.here`；关注海外 AI 博主 `@LinusEkenstam` 受小鹏等国内企业邀请造访广州。

- **11-25 18:04** · [原帖](https://x.com/op7418/status/2125531062541635755) · [长帖全文（HTML）](long/2125531062541635755.html) · [置顶 / 图 15]
  > 歸藏实测 LibTV 上线的低价视频模型 MAGI-2（30 秒 1080P、5 毛/秒且限时 5 分/秒），详解结合 Google Neon 与 LibTV MCP 跑通 Video to Code 和 Code to Video 双向内容生产流程，并开源配套 Skill（`github.com/op7418/guizang-magi2-skill`）。

- **11-26 11:48** · [原帖](https://x.com/op7418/status/2125798723125145641) · [图 1]
  > 丁师做的设计师版本的黑五产品优惠聚合网站
  > 里面有很多开发者也能用的东西，Vibe Coding 能用的也不少，可以看看
  > 引用 @dingyi：更新了今年的设计师版的黑五产品优惠。去年我还手动更新到 Notion 呢，今年几句话就让 agent 搞好了。 https://bfdeals.here

  原文与引用推文均为中文（无需翻译）。

- **11-26 11:15** · [原帖](https://x.com/op7418/status/2125790584501878963)
  > OpenAI 最近真是，Tibo 说有些用户的额度被错误地增加了，是个 bug
  > 现在修复了这个 bug，所以那些用户增加的额度就被收回了，然后送了一次重置，真服了
  > 引用 @thsottiaux：We made a billing mistake at launch of GPT-6.2 that incorrectly discounted GPT-6.2 Astra and Sol usage for most users. We've fixed this now, so the same work will use more of your plan's usage allowance. Comparing to last week, you will reach your limits 40% faster on GPT-6.2

  原帖正文为中文。引用 @thsottiaux 翻译：我们在发布 GPT-6.2 时犯了一个计费错误，错误地为大多数用户折减了 GPT-6.2 Astra 和 Sol 的用量计费。我们现已修复这一问题，因此同样的工作量会消耗更多套餐内的可用额度。与上周相比，你在 GPT-6.2 上达到用量上限的速度将加快 40%。

- **11-26 10:51** · [原帖](https://x.com/op7418/status/2125784465951896043) · [图 1 / 视频]
  > 不是，你跟我说这叫 PPT？
  > 这个据传是 Opus 5.6 做的 PPT 太恐怖了：
  > 每一个页面都是一个完整的 3D 场景，然后用无缝衔接的动画和运镜串联起来
  > 他们路由到的这个模型也不一定是 Opus 5.6 吧？是不是新的 Fable 啊？这么强啊！
  > 把它的代码下下来了，是一个 5M 的单网页文件
  > 引用 @fluxxrider：Opus 5.6 is unceremoniously the most powerful model I've laid my hands on. This is insane. https://claude.ai/artifact/Cy2d8Vn63CnzCtonA1LSah Have a go.

  原帖正文为中文。引用 @fluxxrider 翻译：Opus 5.6 毫不客气地说是我上手用过最强大的模型，太疯狂了。链接：https://claude.ai/artifact/Cy2d8Vn63CnzCtonA1LSah 去试试看吧。

- **11-26 10:56** · [原帖](https://x.com/op7418/status/2125785678189613087)
  > 具体的网页文件在这里，我托管到了我的 GitHub 上，然后在网页里加上了原作者的推特：https://github.com/op7418/nexttoken-topics/releases/download/the-last-boring-slide/the-last-boring-slide.html

  原文为中文（无需翻译）。

- **11-26 09:38** · [原帖](https://x.com/op7418/status/2125766168191631419) · [图 1]
  > 哈哈哈哈 感觉 GPT 6.2 astra 真是在 3D 上过度训练
  > 这哥们儿让他剪辑个视频，他启动 Blender 剪
  > 引用 @The_Alex：im going to fucking kill 6.2 astra what do you mean you edited the video IN BLENDER?????

  原帖正文为中文。引用 @The_Alex 翻译：我真要被 6.2 astra 气死了，你说你在 Blender 里把视频给剪了是什么意思？？？？？

- **11-26 09:18** · [原帖](https://x.com/op7418/status/2125760991313191412)
  > 1 password 也爆出了后端的安全问题
  > 我现在对这些安全都已经不抱希望了，什么数据泄露就泄露吧，别把我钱从银行转走就行
  > 引用 @1Password：We're sharing an update about a recent security incident involving some of 1Password's backend systems. No customer vault content, including secrets, passwords and other vault items, or the keys that

  原帖正文为中文。引用 @1Password 翻译：我们正在分享关于近期涉及部分 1Password 后端系统的安全事件最新进展。没有任何客户保险库内容（包括密钥、密码及其他保险库项目）或用于加密的密钥（注：原引用在此截断）。

- **11-26 09:14** · [原帖](https://x.com/op7418/status/2125760146169278571)
  > Anthropic CEO 达里奥估计是看最近老黄回来以后，整个欧美科技界对他也很不满
  > 出来发了一篇这种声明，这玩意儿我都看不懂，感觉是不是 Claude 给他写的
  > 那些评论区大家也不是很买账，说他期望的民主，所谓的民主治理是他认同的治理放书才叫民主治理方式
  > 而且其实他在各种宣传和一些场合，都隐晦地渲染了这种 AI 末日论
  > 主要是最后你发声明就发声明，还阴阳怪气一句 Sam
  > 搁以前，马斯克估计就开始骂了，今天这条马斯克转了一句，有意思，还是想卖算力没明着骂
  > 引用 @DarioAmodei：No, I do not believe that we should "surrender human free will" to AI systems, and it's absurd to suggest that I do. I have written hundreds of pages of essays and a constant theme in them is the need for AI to be governed by legitimate democratic processes. For millennia (going x.com/axios/status/2...

  原帖正文为中文。引用 @DarioAmodei 翻译：不，我并不认为我们应该将“人类的自由意志交给”AI 系统，声称我持这种观点是荒谬的。我写过数百页的文章，其中一以贯之的主题就是 AI 需要由合法的民主程序来治理。几千年来（注：原引用在此截断，附 `x.com/axios/status/2...`）。

- **11-26 09:08** · [原帖](https://x.com/op7418/status/2125758454396772399)
  > 上市前离开 Anthropic 的 thariq 正式官宣加入 Open AI
  > 之前是研究员从 OpenAI 离开加入 Anthropic，现在又反过来了
  > 引用 @trq212：I've joined OpenAI! I'm very proud of my time at Anthropic, and I'll continue to root for my former colleagues. Both companies have important roles to play in the future. There is a tremendous amount of work ahead of us to bring AI to the world, and it will demand the very best

  原帖正文为中文。引用 @trq212 翻译：我已加入 OpenAI！我对在 Anthropic 的时光深感自豪，也会继续为前同事们加油。两家公司在未来都扮演着重要角色。将 AI 带给世界仍有大量工作要做，这需要拿出最顶尖的水平（注：原引用在此截断）。

- **11-26 00:44** · [原帖](https://x.com/op7418/status/2125631635215483059) · [图 6 / 视频]
  > 笑死，这哥们儿咋也来中国了，最近 AI 圈来中国的不少
  > 引用 @LinusEkenstam：I've been spending the entire evening wandering around in Guangzhou. Here are a few things that stood out: - mega clean, like in 6 ours I only saw one stray small translucent plastic bag You could probably walk barefoot and not get dirty feet. - kids everywhere, even at 10pm

  原帖正文为中文。引用 @LinusEkenstam 翻译：我整个晚上都在广州四处闲逛。有几件事特别突出：一是极其干净，6 个小时里我只看到一个散落的半透明小塑料袋，你大概光脚走路都不会弄脏脚；二是到处都是小孩，哪怕到了晚上 10 点也是如此。

- **11-26 00:55** · [原帖](https://x.com/op7418/status/2125634537715814558)
  > 哦 国内企业邀请的，看起来是小鹏

  原文为中文（无需翻译）。

### 宝玉（@dotey）

**作者总结**

- 梳理并深度编译了 Dario Amodei 11 月 25 日发长文否认 Axios 报道“Anthropic 内部主张把部分决策权交给超级智能”的全过程，同时跟进黄仁勋 11 月 23 日复职英伟达 CEO 后 Denny's 挂回纪念铭牌的反转始末。
- 预告 Cindy 即将集成基于开源项目 Open Artifact（`https://github.com/JimLiu/open-artifact`）的 `/artifacts` 功能，支持创建文档、slides、白板与网页设计，可本地保存或自部署。
- 关注前沿模型进展与行业动态：转发疑似 Opus 5.6（灰度）生成的演示网页录屏并附英文提示词；转发 OpenAI 发布 111 页论文证明存在 57 年的矩阵乘法指数难题（ω 精确等于 9/4）；调侃 OpenAI 修复 GPT-6.2 计费 bug 为“朝四暮三”；播报 Thariq（`@trq212`）官宣加入 OpenAI。
- 置顶推文为其 `nana banana pro` 提示词合集串（2025-12-04 发布）。

- **12-04 02:28** · [原帖](https://x.com/dotey/status/1996285439867556304) · [置顶 / 图 1]
  > A thread for my nana banana pro prompts

  我的 nana banana pro 提示词合集串（发布于 2025-12-04）。

- **11-26 12:45** · [原帖](https://x.com/dotey/status/2125813177317196196) · [图 1 / 视频]
  > 预告一下，Cindy 即将集成 /artifacts ，可以创建文档、slides、白板、设计网页等功能
  > Cindy 的插件机制很强大，另外处理 PR 效率也很高
  > /artifacts 背后是基于开源项目 Open Artifact，可以方便的使用各种使用的网页工具，比如 docs、slides、design、whiteboard 等。
  > Open Artifact 现在也可以方便的集成到各种 Harness，并且你的 Artifacts 不仅可以保存在本机，也可以部署到自己的服务器上。
  > https://github.com/JimLiu/open-artifact
  > 引用 @zkyo：Cindy 现在的插件生态已经比前一个月强了很多，基本上大部分窗口和功能，包括模型列表选择都允许插件来自定义了。我们的社区插件提交也非常多，我们正在加强审核以及增加更多介绍，评论，打分等功能，我们希望让更多用户个性化的用法以插件的形式传播给大家，核心客户端还是简洁及高效！ x.com/ZacharyZhang/s...

  原文与引用推文均为中文（无需翻译）。

- **11-26 12:30** · [原帖](https://x.com/dotey/status/2125809475034706339)
  > “朝四暮三”
  > 引用 @thsottiaux：We made a billing mistake at launch of GPT-6.2 that incorrectly discounted GPT-6.2 Astra and Sol usage for most users. We've fixed this now, so the same work will use more of your plan's usage allowance. Comparing to last week, you will reach your limits 40% faster on GPT-6.2

  原帖正文为中文。引用 @thsottiaux 翻译：我们在发布 GPT-6.2 时犯了一个计费错误，错误地为大多数用户折减了 GPT-6.2 Astra 和 Sol 的用量计费。我们现已修复这一问题，因此同样的工作量会消耗更多套餐内的可用额度。与上周相比，你在 GPT-6.2 上达到用量上限的速度将加快 40%。

- **11-26 10:38** · [原帖](https://x.com/dotey/status/2125781282349076981) · [图 1 / 视频]
  > 据说是 Opus 5.6（灰度）做的网页，链接见原推，这是网页录屏
  > 提示词：
  > make a presentation on the future of AI and basically the intelligence explosion. You can go full no anchor bias, like things are going to get crazy because they are. I want this presentation to be the most elaborately, insanely amazing presentation you've ever seen, with all sorts of graphics, transitions, whatever you want. I believe you can make it amazing because you have taste and you have the ability. Good luck, Claude.
  > 引用 @fluxxrider：Opus 5.6 is unceremoniously the most powerful model I've laid my hands on. This is insane. https://claude.ai/artifact/Cy2d8Vn63CnzCtonA1LSah Have a go.

  提示词翻译：制作一份关于 AI 未来以及智能爆炸的演示文稿。你可以完全抛开锚定偏见，把事情会变得多么疯狂直接呈现出来，因为现实本就如此。我希望这份演示文稿成为你见过最精致、疯狂到令人惊叹的作品，可以尽情加入各种图形、转场，随你发挥。我相信你能把它做得很棒，因为你有品味也有能力。祝好运，Claude。
  引用 @fluxxrider 翻译：Opus 5.6 毫不客气地说是我上手用过最强大的模型，太疯狂了。链接：https://claude.ai/artifact/Cy2d8Vn63CnzCtonA1LSah 去试试看吧。

- **11-26 09:16** · [原帖](https://x.com/dotey/status/2125760650697998820) · [图 1]
  > 最新版本
  > 图片来自微博用户 AIEVBFS2018

  原文为中文（无需翻译）。

- **11-26 11:23** · [原帖](https://x.com/dotey/status/2125792473377349658)
  > 引用 @kylesean6：这哥们也是盗图的，最早来自这里 https://x.com/god_of_ai7/status/2125113434790617353

  原帖无正文文字，引用推文为中文（无需翻译）。

- **11-26 08:27** · [原帖](https://x.com/dotey/status/2125748227790327906) · [图 4]
  > 黄仁勋复职两天后，Denny's 发帖：英伟达诞生卡座的铭牌已挂回，“你的卡座在等你，咖啡管够”
  > 美国连锁餐厅 Denny's 11 月 25 日在官方 Instagram 发了一组图，喊话 11 月 23 日刚复职英伟达 CEO 的黄仁勋：圣何塞那家店里纪念英伟达诞生的卡座铭牌，已经“挂回了它该在的地方”。帖子最后一句是：“Jensen，你的卡座在等你，咖啡管够，我们 24 小时营业。”
  > 11 月 12 日英伟达宣布黄仁勋辞职。当晚，这块铭牌被摘了下来，墙上只剩掉漆的印子。SFGATE 和 NBC 找店员证实了这件事，店员说不清是谁让摘的。
  > 第二天，Denny's 对多家媒体发声明说会重新挂上，“这段历史值得保存”，但没解释为什么摘、谁决定摘。11 月 15 日 Tom's Hardware 更新报道称铭牌已经挂回；当晚去吃饭的 Defector 记者也看到铭牌在墙上，服务员还说它从来没被摘过。
  > 引用 @TaylorLorenz：Denny's has issued a statement on Jensen

  原帖正文为中文。引用 @TaylorLorenz 翻译：Denny's 就 Jensen（黄仁勋）一事发表了声明。

- **11-26 08:32** · [原帖](https://x.com/dotey/status/2125749379562901812) · [图 1]
  > （原帖为回复上一条推文的无文字配图帖，附 1 张图片）

  原帖无正文文字（附 1 张配图）。

- **11-26 06:29** · [原帖](https://x.com/dotey/status/2125718634190508388) · [长帖全文（HTML）](long/2125718634190508388.html)
  > 宝玉完整梳理 Axios 关于 Anthropic 内部“将部分决策权交给超级智能”的独家报道，以及 Dario Amodei 11 月 25 日的长文否认、四条自动化边界、上市招股书披露与对竞争对手的回应。

- **11-26 03:56** · [原帖](https://x.com/dotey/status/2125680080101994885)
  > Thariq 正式官宣加入 OpenAI
  > 引用 @trq212：I've joined OpenAI! I'm very proud of my time at Anthropic, and I'll continue to root for my former colleagues. Both companies have important roles to play in the future. There is a tremendous amount of work ahead of us to bring AI to the world, and it will demand the very best

  原帖正文为中文。引用 @trq212 翻译：我已加入 OpenAI！我对在 Anthropic 的时光深感自豪，也会继续为前同事们加油。两家公司在未来都扮演着重要角色。将 AI 带给世界仍有大量工作要做，这需要拿出最顶尖的水平（注：原引用在此截断）。

- **11-25 13:18** · [原帖](https://x.com/dotey/status/2125459098544275798) · [图 1]
  > 现在看到 AI 解决这种数学问题已经感觉没啥波澜了
  > 引用 @deedydas：OpenAI just dropped a 111-page proof of a 57-year old math problem: the matrix multiplication exponent (ω) is exactly 9/4. This problem ranks #31 on ProofAtlas' top 500 open problems in math and is arguably 2nd only to P = NP in algorithms. The problem: How many steps does it

  原帖正文为中文。引用 @deedydas 翻译：OpenAI 刚刚发布了一份长达 111 页的证明，解决了一道悬而未决 57 年的数学难题：矩阵乘法指数（ω）精确等于 9/4。该问题在 ProofAtlas 数学界 500 大未解难题中排名第 31 位，在算法领域的重要性堪称仅次于 P = NP。该问题是：需要多少步才能（注：原引用在此截断）。

### 小互（@xiaohu）

**作者总结**

- 发布 X Article 长文评测并推广对话式 AI 视频工具 Renoise（内置 43 个音视频与图像模型、支持 MCP 连接 Claude、黑五大促截至 12 月 3 日 12:00，MAGI-2 1080P 低至 \$0.069/秒）；另发帖演示在 Higgsfield 上用 Blender 灰模驱动 MAGI-2（480B 参数/28B 激活，\$0.08/秒，最长 30 秒 1080P）生成电影级短片。
- 分享 2026 黑五大促汇总页（`https://xiaohu.ai/article/black-friday-2026/`），并调侃通过购买 5 个 \$99/年的 Google Pro 账号加自动切换，替代 \$99/月且用量为 Pro 5 倍的 Google Ultra。
- 关注热点视频与模型动态：转发 Opus 5.6 生成的演示文稿案例；点评全程 AI 生成的“数字人希加加对话黄仁勋”视频（肯定微表情但指出嘴型不自然）；转发讽刺通用 AI 聊天机器人看病问诊翻车的短片并询问 `@AntLingAGI`。
- 透露字节跳动下周将发布一款新硬件产品，作为“小豆”的补充。

- **11-26 14:35** · [原帖](https://x.com/xiaohu/status/2125840892523327919) · [图 1 / 视频]
  > 你怎么才回来...

  原文为中文（无需翻译）。

- **11-26 13:37** · [原帖](https://x.com/xiaohu/status/2125826301835788526) · [图 1]
  > 反正 token 用不完
  > 做了个2026 黑五大促销汇总也没
  > 值得买的可能都在这了
  > 会不断更新：https://xiaohu.ai/article/black-friday-2026/

  原文为中文（无需翻译）。

- **11-26 13:37** · [原帖](https://x.com/xiaohu/status/2125826304822116508) · [图 1]
  > 各种类型都有
  > 希望对你有用...

  原文为中文（无需翻译）。

- **11-26 12:46** · [原帖](https://x.com/xiaohu/status/2125813302039384399) · [图 1 / 视频]
  > 数字人希加加对话黄仁勋
  > 揭秘离职回归的11天...
  > 这个感觉还行，表情、停顿、语气 都还挺不错，尤其还有微表情...
  > 但是为什么很多数字人说话的嘴型总是这样怪怪的，包括抖音里那些短剧也是这样，如果能解决这个，还真是很不错的效果
  > 剧情演绎，全程 AI 生成，非本人

  原文为中文（无需翻译）。

- **11-26 09:54** · [原帖](https://x.com/xiaohu/status/2125770246414119297) · [图 2 / 视频]
  > 这整段短片，最开始只是 Blender 里的几个灰方块
  > 上面是随手搭的灰模
  > 下面是 MAGI-2 直接出的成片
  > 方块小人 → 电影级动画角色
  > 灰色地面 → 草地、森林、尘土、爆炸
  > 连吉普车翻车的时机都卡得死死的
  > - 拿灰模当参考，镜头和动作照着走
  > - 1080P，单条最长 30 秒
  > - 音效和画面一起出，不用后期配
  > 关键价格只要一秒 0.08 美金
  > 以前做一段这种动画短片要一整个团队
  > 现在只要一个灰模加一句提示词
  > 现在就能在 Higgsfield 上试
  > 引用 @higgsfield：MAGI-2 is live, exclusively on Higgsfield. Now you can try the largest near-SOTA video model for free. > $0.08 per second of generation > 480B parameters, about 28B active at a time > Up to 30 seconds at 1080p and up to 20 references Best deal for Black Friday with up to 70%

  原帖正文为中文。引用 @higgsfield 翻译：MAGI-2 现已在 Higgsfield 独家上线。现在你可以免费体验规模最大的近 SOTA 视频模型：生成价格 \$0.08/秒；总参数量 480B，单次激活约 28B；最高支持 30 秒 1080P 视频及多达 20 个参考输入。黑五超值优惠最高立减 70%（注：原引用在此截断）。

- **11-26 08:59** · [原帖](https://x.com/xiaohu/status/2125756390988018069)
  > 卧槽
  > Opus 5.6这么牛逼吗
  > 点卡这个，会直接惊掉你的下巴
  > https://claude.ai/artifact/Cy2d8Vn63CnzCtonA1LSah
  > 这个案例过于炸裂了，这是我见过最牛逼的PPT了！！！
  > 加载有点慢，有点耐心
  > 引用 @fluxxrider：Opus 5.6 is unceremoniously the most powerful model I've laid my hands on. This is insane. https://claude.ai/artifact/Cy2d8Vn63CnzCtonA1LSah Have a go.

  原帖正文为中文。引用 @fluxxrider 翻译：Opus 5.6 毫不客气地说是我上手用过最强大的模型，太疯狂了。链接：https://claude.ai/artifact/Cy2d8Vn63CnzCtonA1LSah 去试试看吧。

- **11-26 02:12** · [原帖](https://x.com/xiaohu/status/2125653946375245858)
  > 如果Google ultra 是5倍的Pro用量
  > 它是99美金/月
  > 那么我只需要买5个 99美金/年的Pro账号即可
  > 弄个自动切换
  > 天才如我

  原文为中文（无需翻译）。

- **11-25 23:04** · [原帖](https://x.com/xiaohu/status/2125606575155052989) · [图 1 / 视频]
  > 这个片子有点狠
  > 哈哈哈
  > 用拟人化的方式，把当前市面上主流的通用 AI 聊天机器人拉进严肃的医疗健康场景，讽刺了把“聊天娱乐思维”硬套在“看病问诊”上的荒诞感...
  > 平时吹牛写邮件都挺顺，一到健康问题就全线翻车...
  > 你们猜猜这几个人扮演的分别是哪几个 AI ？
  > @AntLingAGI 是你做的么?
  > #ChinaRoastsAI

  原文为中文（无需翻译）。

- **11-25 21:43** · [原帖](https://x.com/xiaohu/status/2125586276942487955)
  > 字节下周将还会发布一个新品
  > 是一款硬件
  > 将会是小豆的补充

  原文为中文（无需翻译）。

- **11-25 19:38** · [原帖](https://x.com/xiaohu/status/2125554725739446453) · [长帖全文（HTML）](long/2125554725739446453.html) · [图 18]
  > 小互实测并推广对话式 AI 视频工具 Renoise（内置 43 个音视频模型、支持 MCP 接入 Claude、黑五大促截至 12 月 3 日 12:00 且 MAGI-2 低至 \$0.069/秒），详解复刻视频、门店宣传片制作及省积分技巧。

### Andrej Karpathy（@karpathy）

**作者总结**

- 密集分享基于 Claude Code 与 Opus 5 / Opus 5.5 构建的实验项目：7 小时 45K 行代码生成整合 31 个公开数据源的文明风格美国地图（`karpathy.ai/usaciv/`）、3 分钟用 Claude Code 打造收录 47K 视频的 TristanTube、2 小时从 HN 20 年 43M 评论筛选 6,454 个视频的 HackerTube，以及用 1M token（约 $10）在 2 小时内写出 5,500 行 Three.js 代码渲染《指环王》开篇（`karpathy.ai/lotr-movie/`）。
- 剖析全球 LLM 能力认知鸿沟正演变为陡峭的四层漏斗：约 60 亿人几乎未接触、10–20 亿人偶用免费版、约 2,000 万人在数学与编程中亲历 Agent 完成数周/数月工程，而约 5,000 名内部人员正目睹数千 Agent 协作攻克前沿科学、数学与网络安全。
- 提出多项人机协作与输出消费新范式：包括用 ASD-STE100 受控写作、图表、交互式 HTML 网页乃至 3b1b 风格定制解说视频来理解模型输出；通过 10 分钟 `/voice` 意识流漫谈（long ramble session）提升与 LLM 的对齐效率；并将 Slack 中以成员身份加入团队的 Claude Tag 视为继网站和本地应用之后的第三代 LLM UI/UX 范式。
- 探讨前沿模型的评测方法与能力短板：推荐用 16,200 次经纬度“陆地还是海洋”文本提问测试模型对世界知识的压缩，同时指出模型在 3D 世界与游戏领域仍缺乏原生视频感知与游玩审计能力。

- **11-26 10:31** · [原帖](https://x.com/karpathy/status/2125779541952246039) · [长帖全文（HTML）](long/2125779541952246039.html) · 图 1 / 视频
  > 用 Claude Code 桌面版（Opus 5.5，medium 档位开启 ultracode）耗时 7 小时写出 45K 行代码，整合 31 个公开数据源建成 25 km 六边形网格的文明风格美国地图 `karpathy.ai/usaciv/`。

- **11-08 01:07** · [原帖](https://x.com/karpathy/status/2119114537442189652) · 图 1
  > Earlier this week Tristan published his top YouTube channels:
  >
  > https://thume.ca/2026/11/01/youtube-tier-list-2026/
  >
  > Which looked excellent so clearly I had to turn it into TristanTube:
  >
  > https://karpathy.ai/tristan-tube/
  > 47K super nerdy videos +TV mode for laid back watching. (One-shotted with Claude Code in 3 minutes)
  > 引用 @karpathy：Weekend hack: HackerTube. I was annoyed with YouTube's recommendations so I had Claude filter down 43M comments over 20 years of HN to 6,454 videos that keep being recommended. *Significantly* better viewing experience, ~2 hours with Opus 5.5: https://hackertube.org - Excellent

  本周早些时候，Tristan 发布了他的顶级 YouTube 频道榜单：

  https://thume.ca/2026/11/01/youtube-tier-list-2026/

  看起来棒极了，所以我显然得把它做成 TristanTube：

  https://karpathy.ai/tristan-tube/
  收录 47K 个超级硬核的视频，外加适合放松观看的 TV 模式。（用 Claude Code 3 分钟一次性生成）

  引用翻译：周末小项目：HackerTube。我对 YouTube 的推荐很不满，于是让 Claude 从 HN 20 年来的 43M 条评论中筛选出 6,454 个被反复推荐的视频。观看体验*显著*提升，用 Opus 5.5 耗时约 2 小时：https://hackertube.org - 极佳

- **11-02 02:14** · [原帖](https://x.com/karpathy/status/2116957135661945283) · [长帖全文（HTML）](long/2116957135661945283.html) · 图 1
  > 周末用 Opus 5.5 耗时约 2 小时打造 HackerTube（`hackertube.org`），从 HN 20 年 43M 条评论筛出 6,454 个视频，并由 Claude 全程负责服务器安全加固、部署与优化。

- **10-12 03:12** · [原帖](https://x.com/karpathy/status/2109361546505966046) · [长帖全文（HTML）](long/2109361546505966046.html)
  > 分析全球对 LLM 能力的认知鸿沟正演变为从 60 亿未接触者到 5,000 名内部前沿用户的陡峭漏斗，并指出问题规模、能力锯齿状与访问层级是三大驱动因素。

- **10-02 14:35** · [原帖](https://x.com/karpathy/status/2105909609487872075) · 图 1
  > Cool eval. Simply ask an LLM "Land or Water?" and give it a latitude and longitude coordinate as text. Ask 16,200 times, plot as image. The models know. From compressing the internet.
  > 引用 @celestepoasts：results for all claudes

  很酷的评测。只需向 LLM 提问“陆地还是海洋？”并以文本形式给出一个经纬度坐标。提问 16,200 次，然后绘制成图像。模型都知道，这源自它们对互联网的压缩。

  引用翻译：所有 Claude 模型的测试结果

- **10-02 08:37** · [原帖](https://x.com/karpathy/status/2105819303471976479) · [长帖全文（HTML）](long/2105819303471976479.html) · 图 1
  > 分享理解语言模型输出的四级递进技巧：从 ASD-STE100 受控写作、图表、交互式 HTML 网页升级到定制化 3b1b 风格解说视频。

- **08-02 11:00** · [原帖](https://x.com/karpathy/status/2083749667410727319) · [长帖全文（HTML）](long/2083749667410727319.html) · 图 1 / 视频
  > 用 Opus 5 花费约 2 小时和 1M token（约 $10）写出 5,500 行 Three.js 代码程序化渲染《指环王》开篇，以此探讨超越 SVG 评测的泛化方向及模型在视觉/游戏审计上的短板。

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

  关于 @simonw 提出的“骑自行车的鹈鹕”测试的更多信息：

  https://simonwillison.net/2025/Jun/6/six-months-in-llms/

  我把源码上传到了这里，可以在浏览器中直接运行、fork 等：

  https://karpathy.ai/lotr-movie/

  留意 GTA Hobbiton 可能会赶在 GTA VI 之前发布 :)

- **07-22 00:53** · [原帖](https://x.com/karpathy/status/2079610838143623371) · [长帖全文（HTML）](long/2079610838143623371.html)
  > 分享与 LLM 协作的“长语音漫谈（long ramble session）”模式：切到 `/voice` 连续意识流口述约 10 分钟，让模型重构杂乱思绪以提升人机对齐效率。

- **06-24 06:26** · [原帖](https://x.com/karpathy/status/2069547676849557725) · [长帖全文（HTML）](long/2069547676849557725.html) · 图 1 / 视频
  > 评论 Claude Tag（在 Slack 中以团队成员身份协同工作）为继网站与本地应用之后的第三代 LLM UI/UX 范式，使模型成为具备组织级工具和上下文的持久异步成员。

### Varun Mohan（@_mohansolo）

**作者总结**

- 密集发布 Antigravity（AGY）对 Neon 的性能与额度优化：最新一轮将 Neon 缓存命中率再提升 4.5%（同等额度多完成 28% 任务），过去 5 天通过缓存与 harness 改进累计将订阅内的 Neon 可用度提升近 75%；此前一版 AGY harness 优化也使 Neon 单任务额度消耗降低 12%、完成速度加快 17%，并预告探索让 Neon 更快。
- 11 月 24–25 日连续推出多项产品体验升级：Auto 模式下不必要的审批确认减少 50%、新增针对长时任务的 checklists 可视化追踪、支持在 Orchestrator 中显式指定模型组合与推理档位（如 Neon High 搭配 Hydrogen High）。
- 11 月 24 日宣布全面重置所有 Antigravity 用户的 Gemini 额度并跨层级升级模型权限：Paid Pro 用户开放 Carbon，全体用户开放 Hydrogen，同时取消 Paid Pro 的独立 Argon 额度桶并将其容量并入通用 Gemini 额度桶，以提升 Argon、Carbon 及 Neon 的可用空间。

- **11-26 01:24** · [原帖](https://x.com/_mohansolo/status/2125641696377712968)
  > We've increased the cache hit rate for Neon in Antigravity again by another 4.5%. This means you can complete 28% more tasks within quota.
  >
  > In the last 5 days, we've effectively increased Neon usage on the subscription by close to 75% through caching and harness improvements!

  我们再次将 Antigravity 中 Neon 的缓存命中率提高了 4.5%。这意味着你在相同额度内可以多完成 28% 的任务。

  在过去 5 天里，通过缓存和 harness 改进，我们已经将订阅内的 Neon 实际可用量提升了接近 75%！

- **11-25 08:36** · [原帖](https://x.com/_mohansolo/status/2125388021050802299)
  > What if we could make Neon faster in Antigravity…
  >
  > No promises

  如果我们能让 Neon 在 Antigravity 中变得更快会怎样……

  不做保证

- **11-25 05:13** · [原帖](https://x.com/_mohansolo/status/2125337132021780867)
  > We've optimized the AGY harness even more in the new release.
  >
  > On Neon, it now consumes 12% less quota per task and finishes tasks 17% faster!
  >
  > We are relentlessly making Antigravity better, cheaper, and faster for our users.
  >
  > More to come today

  我们在新版本中进一步优化了 AGY harness。

  在 Neon 上，现在每个任务的额度消耗减少了 12%，任务完成速度加快了 17%！

  我们正坚持不懈地让 Antigravity 对用户来说更好、更便宜、更快。

  今天还有更多消息

- **11-25 03:59** · [原帖](https://x.com/_mohansolo/status/2125318340004720839)
  > We’ve reduced unnecessary approvals in Auto mode by 50% in Antigravity!
  >
  > We will have more wins here soon but big quality of life improvement in the today’s release.
  >
  > More to come today

  我们在 Antigravity 中将 Auto 模式下不必要的审批减少了 50%！

  我们很快还会在这一块带来更多进展，但今天的发布本身就是一次重大的体验提升。

  今天还有更多消息

- **11-24 07:03** · [原帖](https://x.com/_mohansolo/status/2125002306584506750) · 图 1
  > Antigravity now has checklists so you have visibility into long running tasks!
  >
  > This is very useful for your hardest tasks when you don’t want to have side chats. This was one of the biggest issues with the experience and most requested features.
  >
  > Keep shipping with Neon!

  Antigravity 现在支持 checklists，让你能够清晰看到长时运行任务的进度！

  当你处理最困难的任务而又不想开支线对话时，这非常有用。这曾是体验中最大的问题之一，也是呼声最高的功能之一。

  继续用 Neon 发布交付吧！

- **11-24 07:04** · [原帖](https://x.com/_mohansolo/status/2125002566195179902)
  > Forgot to say more to come  but it’s just implied now.

  忘了说还有更多消息，不过现在这已经是默认前提了。

- **11-24 04:59** · [原帖](https://x.com/_mohansolo/status/2124971131312734707)
  > One more thing…
  >
  > As part of this change, we’re also getting rid of the separate Argon bucket for paid Pro users. The capacity from that is moving to the general Gemini bucket, so you can also just use more Argon, Carbon, and (most importantly) Neon!
  > 引用 @_mohansolo：Resetting Gemini quotas for everyone on Antigravity because we’re upgrading models across tiers! Paid Pro users will now have access to Carbon and Hydrogen will be available to all users as promised! And as always, keep swarming with Neon

  还有一件事……

  作为此次调整的一部分，我们还将取消付费 Pro 用户单独的 Argon 额度桶。原本的容量将并入通用的 Gemini 额度桶，这样你就可以使用更多的 Argon、Carbon，以及（最重要的）Neon！

  引用翻译：我们正在为 Antigravity 上的所有用户重置 Gemini 额度，因为我们正在跨层级升级模型！付费 Pro 用户现在将可以使用 Carbon，而 Hydrogen 也将如期向所有用户开放！一如既往，继续用 Neon 跑 swarm 吧

- **11-24 04:16** · [原帖](https://x.com/_mohansolo/status/2124960419429458207)
  > Resetting Gemini quotas for everyone on Antigravity because we’re upgrading models across tiers!
  >
  > Paid Pro users will now have access to Carbon and Hydrogen will be available to all users as promised!
  >
  > And as always, keep swarming with Neon

  我们正在为 Antigravity 上的所有用户重置 Gemini 额度，因为我们正在跨层级升级模型！

  付费 Pro 用户现在将可以使用 Carbon，而 Hydrogen 也将如期向所有用户开放！

  一如既往，继续用 Neon 跑 swarm 吧

- **11-24 02:18** · [原帖](https://x.com/_mohansolo/status/2124930624809255090)
  > My feed is just people ripping Neon swarms in AGY and Jensen returning to his throne. What a time to be alive

  我的信息流里全是在 AGY 里狂跑 Neon swarms 的人，以及 Jensen 重回王座。真是活久见的时代

- **11-24 01:27** · [原帖](https://x.com/_mohansolo/status/2124917777630961911) · 图 1
  > Today will be a big day for Antigravity users!
  >
  > Small quality life improvement in the meantime. You can  explicitly set the pair of models and effort levels you want to use with Orchestrator. I've set Neon High with Hydrogen High.
  >
  > Much more to come today

  今天对 Antigravity 用户来说将是大日子！

  在此之前先带来一项小而实用的体验改进。你现在可以显式设置希望在 Orchestrator 中使用的模型组合及其 effort 档位。我设置的是 Neon High 搭配 Hydrogen High。

  今天还有更多重磅消息

### Kevin Hou（@kevinhou22）

**作者总结**

- 庆祝 Google Antigravity 上线一周年（2025-11-19 发布至 2026-11-18），从最初推出 Agent Manager 发展为常态化并行运行数百个智能体，并配合一周年、一周密集发布、11-22 及 11-24 等节点多次重置 Gemini 额度（缓存优化使同额度下可完成工作量提升 22%）。
- 密集发布多项核心产品能力更新，包括大幅改进「Auto」自动权限（触发审批频率降低 50%）、嵌入式浏览器控制（`/browser`）、`/swarm`、远程智能体（Remote agents）、语音模式、动态工作流及知识工作等。
- 重点推广新模型与调度功能：Gemini 4 Hydrogen（面向所有付费 Pro 与 Ultra 用户开放）、Carbon、Neon 模型，以及模型下拉菜单中的「Orchestrator」（混合调用 Carbon 与 Hydrogen，实测减少 24% 额度消耗且任务完成速度提升 19%）。

- **11-19 01:05** · [原帖](https://x.com/kevinhou22/status/1990828609184170138) · 置顶 / 视频
  > Today, our team launched Google Antigravity.
  >
  > - Agent-first IDE powered by Gemini 3 Pro
  > - Browser control to test your apps automatically
  > - Agent Manager to orchestrate parallel agents
  >
  > Stoked to keep shipping with the @antigravity team. This is going to be fun.

  今天，我们团队发布了 Google Antigravity。
  - 由 Gemini 3 Pro 驱动的 Agent-first IDE
  - 自动测试应用的浏览器控制能力
  - 用于编排并行智能体的 Agent Manager
  非常激动能继续和 @antigravity 团队一起不断推出新功能。这将会非常有趣。

- **11-26 00:50** · [原帖](https://x.com/kevinhou22/status/2125633185228963950) · 视频
  > Big “Auto” improvement released
  >
  > Fewer approvals, more shipping.
  >
  > Now triggers 50% less. It’s designed to keep your agent in the flow while keeping you, your machine, and your projects safe!

  “Auto”模式迎来重大改进并已发布。
  更少的审批打断，更多的交付产出。
  现在触发审批的次数减少了 50%。它的设计目的是在保障你、你的设备以及你的项目安全的同时，让智能体保持流畅运行！

- **11-24 06:33** · [原帖](https://x.com/kevinhou22/status/2124994672682733856) · 视频
  > If you haven’t tried /swarm with neon and orchestrator, you’re missing out
  >
  > quota reset just now so it’s the perfect time to try it out

  如果你还没试过把 `/swarm` 与 neon 和 orchestrator 搭配使用，那真的太可惜了。
  额度刚刚重置，现在正是上手体验的绝佳时机。

- **11-22 02:48** · [原帖](https://x.com/kevinhou22/status/2124213369972625542)
  > Quota reset
  >
  > neon + antigravity about to be humming all weekend long
  > 引用 @_mohansolo：Reset everyone’s Gemini quota on Antigravity.
  >
  > The caching improvements have increased the amount you can get done in quota by 22%. Enjoy building with Neon over the weekend!

  额度已重置。
  neon 与 antigravity 这个周末要全力运转起来了。
  引用 @_mohansolo（Varun Mohan）：已重置所有人在 Antigravity 上的 Gemini 额度。缓存优化让你在同等额度下可完成的工作量提升了 22%。祝大家周末用 Neon 愉快开发！

- **11-19 14:21** · [原帖](https://x.com/kevinhou22/status/2123300567980311016) · 视频
  > neon is a pretty darn good model

  neon 真是个相当出色的模型。

- **11-18 09:41** · [原帖](https://x.com/kevinhou22/status/2122867699785289945) · 视频
  > Happy 1st birthday antigravity!
  >
  > Crazy to think it's only been a year since the agent manager debuted. And now it's the norm to run hundreds of agents at once
  >
  > Thanks @_mohansolo for the celebratory quota reset. Happy building everyone
  > 引用 @kevinhou22：Today, our team launched Google Antigravity.
  >
  > - Agent-first IDE powered by Gemini 3 Pro
  > - Browser control to test your apps automatically
  > - Agent Manager to orchestrate parallel agents
  >
  > Stoked to keep shipping with the @antigravity team. This is going to be fun.

  Antigravity 一周年生日快乐！
  很难想象距离 Agent Manager 首次亮相才过去短短一年，而现在同时运行数百个智能体已经成为常态。
  感谢 @_mohansolo 为庆祝一周年重置额度。祝大家开发愉快。
  引用 @kevinhou22：今天，我们团队发布了 Google Antigravity。由 Gemini 3 Pro 驱动的 Agent-first IDE；自动测试应用的浏览器控制能力；用于编排并行智能体的 Agent Manager。非常激动能继续和 @antigravity 团队一起不断推出新功能。这将会非常有趣。

- **11-18 09:42** · [原帖](https://x.com/kevinhou22/status/2122867905524294130)
  > go try out some of our new features like /swarm, /browser, remote agents, Carbon, Hydrogen, Gemini Orchestrator, and so many more
  > 引用 @_mohansolo：One more thing…
  >
  > In honor of Antigravity turning 1, we’re resetting quota for everyone across all models!

  快去试试我们的新功能吧，比如 `/swarm`、`/browser`、remote agents、Carbon、Hydrogen、Gemini Orchestrator，还有更多惊喜。
  引用 @_mohansolo（Varun Mohan）：还有一件事……为庆祝 Antigravity 满一周年，我们为所有用户重置了全部模型的额度！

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
  > 引用 @_mohansolo：To mark a week of relentless shipping, we’re resetting everyone’s Gemini quota on Antigravity!
  >
  > Go build something amazing with swarms

  趁着额度重置可以体验的新功能：
  - Carbon 与 Hydrogen 模型
  - Remote agents
  - `/browser` 使用
  - `/swarm`
  - Voice mode
  - Orchestrator
  - Dynamic workflows
  - Knowledge work
  - “Auto” 权限
  还有更多功能正在路上……
  引用 @_mohansolo（Varun Mohan）：为纪念这一周马不停蹄的功能发布，我们正在重置所有人在 Antigravity 上的 Gemini 额度！快去用 swarms 做出惊艳的作品吧。

- **11-13 02:52** · [原帖](https://x.com/kevinhou22/status/2120952933831307443) · 视频
  > Happy Gemini 4 Hydrogen day!
  >
  > Antigravity users, here's your TLDR:
  > - Great model (benchmarks in thread)
  > - Super fast and efficient
  > - Available to all paid users (paid Pro & Ultra)
  >
  > I love using this model and I hope you do too.

  Gemini 4 Hydrogen 发布日快乐！
  给 Antigravity 用户的精简总结：
  - 非常优秀的模型（基准测试见回复线程）
  - 极快且高效
  - 面向所有付费用户开放（付费 Pro 与 Ultra）
  我很喜欢用这个模型，希望你也一样喜欢。

- **11-13 02:52** · [原帖](https://x.com/kevinhou22/status/2120952935446176014) · 图 1
  > Happy Gemini 4 Hydrogen day!
  >
  > Antigravity users, here's your TLDR:
  > - Great model (benchmarks in thread)
  > - Super fast and efficient
  > - Available to all paid users (paid Pro & Ultra)
  >
  > I love using this model and I hope you do too.
  > 引用 @OfficialLoganK：Introducing Gemini 4 Hydrogen, an extremely capable and fast model built to bring Gemini 4 to everyone!
  >
  > Available to all tiers of Google AI Studio, Gemini API, Gemini for business, the Gemini app, Google Search, and paid Google AI Pro + Ultra subscribers in Google Antigravity.
  > [自回复 1] I'll share more about this later, but you can select "Orchestrator" in the model dropdown and it'll use a mix of Carbon and Hydrogen to get the job done more efficiently.
  >
  > We ran a study and found it consumes 24% less quota and gets the same tasks done 19% faster.
  >
  > Here are the benchmarks

  Gemini 4 Hydrogen 发布日快乐！
  给 Antigravity 用户的精简总结：
  - 非常优秀的模型（基准测试见回复线程）
  - 极快且高效
  - 面向所有付费用户开放（付费 Pro 与 Ultra）
  我很喜欢用这个模型，希望你也一样喜欢。
  引用 @OfficialLoganK（Logan Kilpatrick）：正式推出 Gemini 4 Hydrogen，一款极其强大且高速的模型，旨在将 Gemini 4 带给每一个人！现已在 Google AI Studio 全层级、Gemini API、Gemini for business、Gemini app、Google Search，以及 Google Antigravity 的付费 Google AI Pro + Ultra 订阅用户中全面上线。
  [自回复 1] 之后我会分享更多细节，但现在你就可以在模型下拉菜单中选择 "Orchestrator"，它会混合调用 Carbon 和 Hydrogen 来更高效地完成任务。我们做了一项测试，发现它少消耗 24% 的额度，同时完成相同任务的速度快了 19%。以下是基准测试结果。

- **11-12 00:51** · [原帖](https://x.com/kevinhou22/status/2120560116168626277) · 视频
  > antigravity + browser control
  >
  > Your agent can now control the embedded browser to automate localhost testing, online research, repetitive workflows…the possibilities are endless
  >
  > Our 5th (?) AGY launch in the last week and more coming to you imminently!

  Antigravity 与浏览器控制结合。
  你的智能体现在可以控制内置浏览器，自动完成 localhost 测试、在线调研、重复性工作流……可能性无穷无尽。
  这是我们过去一周的第 5 次（？）AGY 发布，还有更多内容即将到来！

### Alexandr Wang（@alexandr_wang）

**作者总结**

- 置顶长文阐述 Meta 打造 AI 智能体 Muse 的核心愿景（为全球 80 亿人配备「第二大脑」与专属总管），近期密集推进 Muse 产品落地：登陆澳大利亚、上线 Chrome 扩展程序（已有 20 万用户使用，支持侧边栏调用与更便捷的浏览器操作）、向支持市场全面开放 `@muse.ai` 邮箱，以及可将手机照片变为高质感商品图的功能。
- 公布 Muse Wonder 在法律领域的评测成绩：在 `@wearelegora` 发布的 11 月 BAR 真实法律任务基准测试中，Muse Wonder 综合质量位列第一，并在四类任务中领先。
- 回应针对其 AI 发展路径言论的批评（引用 `@jonfavs`），澄清相关路径并非不可避免，强调安全是 Meta 的首要工作（包括将 Muse 推迟数月发布、牵头推动同行签署 SI Accords），并重申 Mark 呼吁各实验室将绝大多数算力用于服务大众与客户而非递归式自我改进（RSI）；另对苹果据称打造类似 Muse 的 AI 智能体的消息发帖调侃。

- **09-26 02:26** · [原帖](https://x.com/alexandr_wang/status/2103551714536439951) · [长帖全文（HTML）](long/2103551714536439951.html) · 置顶 / 图 1
  > 阐述 Meta 打造 Muse 的核心愿景：为地球上的每一个人配备「第二大脑」与专属总管，接管从规划到执行的繁琐障碍，让 80 亿人的梦想得以激活与实现。

- **11-23 12:21** · [原帖](https://x.com/alexandr_wang/status/2124719968499777546) · [长帖全文（HTML）](long/2124719968499777546.html)
  > 回应 Jon Favreau（`@jonfavs`）的批评，澄清其言论意在说明失控路径并非不可避免、领导力至关重要，并列举 Meta 推迟 Muse 发布数月、牵头 SI Accords 及主张将算力优先用于服务用户而非递归式自我改进（RSI）等安全举措。

- **11-23 06:50** · [原帖](https://x.com/alexandr_wang/status/2124636606959345776)
  > （原帖正文为空）

  原帖未抓取到正文内容。

- **11-22 04:14** · [原帖](https://x.com/alexandr_wang/status/2124235020701466913) · 图 1
  > you already know these corposlops are about to unleash yet another butthole on us
  > 引用 @Kalshi：BREAKING: Apple reportedly is building a new AI agent similar to Meta’s Muse

  你早就知道这帮大公司烂活制造者又要往我们头上扔出另一个糟烂玩意儿了。
  引用 @Kalshi：突发：据报道，Apple 正在打造一款类似于 Meta 旗下 Muse 的全新 AI 智能体。

- **11-21 04:57** · [原帖](https://x.com/alexandr_wang/status/2123883550382674150) · 图 1
  > MUSE FEATURE ALERT!!!
  >
  > muse can turn the pics in your camera into product shots that actually sell
  >
  > take a shot of whatever you’re trying to get rid of and muse makes it look expensive

  MUSE 功能速报！！！
  muse 可以把你手机相册里的随手拍变成真正卖得动货的商品图。
  随便拍一张你想出手的闲置物品，muse 就能让它看起来很高级。

- **11-21 01:56** · [原帖](https://x.com/alexandr_wang/status/2123837988920856737) · 视频
  > legal work is a demanding test for AI
  >
  > excited to see muse wonder perform so well on @wearelegora’s BAR benchmark. huge credit to the team!
  > 引用 @WeAreLegora：The November BAR results are now available, showing how AI models compare on real-world legal tasks in Legora.
  >
  > A few highlights from this month’s results:
  >
  > -> Muse Wonder ranks highest on overall quality and leads across four task types: analysis and answering, extraction,

  法律工作是对 AI 的一项严苛考验。
  很高兴看到 muse wonder 在 @wearelegora 的 BAR 基准测试中表现如此出色。团队功不可没！
  引用 @WeAreLegora（Legora）：11 月 BAR 评测结果现已发布，展示了各 AI 模型在 Legora 真实法律任务中的横向对比。本月结果的部分亮点：Muse Wonder 在综合质量上排名第一，并在四类任务中领先：分析与问答、信息提取……

- **11-20 09:58** · [原帖](https://x.com/alexandr_wang/status/2123596935231856931) · 视频
  > MUSE FEATURE EXPANSION ALERT!!!
  >
  > email is now rolling out to everyone in supported markets
  >
  > pick your @muse.ai email handle and get started!

  MUSE 功能扩展速报！！！
  邮箱功能现已向所有支持市场的用户全面推送。
  挑选你的 `@muse.ai` 邮箱用户名，立即开始体验！

- **11-20 09:38** · [原帖](https://x.com/alexandr_wang/status/2123591819300934128) · 视频
  > BELATED MUSE FEATURE ALERT
  >
  > muse chrome extension, available now!
  >
  > 200,000 of you are already feeling the magic, but muse chrome extension lets you use muse directly from a chrome sidebar, and easier browser use!
  >
  > get from the chrome web store!

  迟到的 MUSE 功能速报：
  muse chrome 扩展程序现已上线！
  已有 20 万用户体验到了它的神奇之处，muse chrome 扩展程序让你能直接在 Chrome 侧边栏使用 muse，并带来更轻松的浏览器操作体验！
  前往 Chrome Web Store 下载！

- **11-20 09:38** · [原帖](https://x.com/alexandr_wang/status/2123591820512993532)
  > download link here: https://chromewebstore.google.com/detail/muse-from-meta/jnakhhjmpmoohbjgfccbccfoifnmbdjd?pli=1

  下载链接在此：https://chromewebstore.google.com/detail/muse-from-meta/jnakhhjmpmoohbjgfccbccfoifnmbdjd?pli=1

- **11-19 15:28** · [原帖](https://x.com/alexandr_wang/status/2123317385050677423) · 视频
  > we got muse takeover before gta 6

  我们在 GTA 6 发售前就先迎来 muse 刷屏接管了。

- **11-19 03:41** · [原帖](https://x.com/alexandr_wang/status/2123139460569448523) · 视频
  > in case you missed it:
  >
  > muse launched in australia yesterday!!
  >
  > the early reception has been awesome, give it a shot!

  以防你错过了这条消息：
  muse 昨天已在澳大利亚上线！！
  早期反响非常棒，快来试试看！

### Google Antigravity（@antigravity）

**作者总结**

- 插件市场与 MCP 生态加速扩展：推出遵循 Agent Plugins Specification 的插件市场并开放企业官方插件提交通道；正式支持 MCP Apps（可在工作区内生成交互式图表、沙盒、发布看板和自定义文件查看器），CodeRabbit Antigravity Plugin 率先接入交互式代码审查；推出官方 MongoDB Atlas（Managed MCP）插件，内置 7 项专家技能覆盖自然语言查询、慢查询优化、Schema 审查与 Vector Search。
- 推出 WebMCP 前端适配方案：通过 Modern Web Guidance 技能，无需重写前端即可直接向现有 HTML 表单添加声明式 WebMCP 工具，在不改变人类用户体验的前提下为 AI 智能体提供结构化访问能力。
- 多项核心工作流交互升级：上线实时进度清单（Progress checklists）方便随时展开复核智能体每一步工作；更新 `/btw` 支持支线对话的分叉、探索与提升且不丢主线上下文（支持 CLI）；新增自定义快捷键绑定（Settings 或 CLI 输入 `/keybindings`）。

- **11-03 06:03** · [原帖](https://x.com/antigravity/status/2117376966059786330) · 置顶 / 视频
  > Check out our latest product updates and content highlights in this month's Mission Report!

  欢迎在本月的 Mission Report 中查看我们最新的产品更新与精选内容！

- **11-26 01:00** · [原帖](https://x.com/antigravity/status/2125635629396480121) · 视频
  > ICYMI: We recently launched the plugin marketplace so you can connect to the tools you already use and install any plugin that follows the Agent Plugins Specification.

  以防你错过：我们近期推出了插件市场，方便你连接已在使用的各类工具，并安装任何遵循 Agent Plugins Specification 的插件。

- **11-26 01:00** · [原帖](https://x.com/antigravity/status/2125635634228339069)
  > If you build and maintain an official plugin for your company, reach out to get added to the marketplace
  > 卡片：docs.google.com | Antigravity Plugin Interest Form | Please use this form to submit your Plugin for

  如果你为所在公司开发并维护官方插件，欢迎联系我们申请上架插件市场。（附 Google 表单卡片：Antigravity Plugin Interest Form）

- **11-25 08:00** · [原帖](https://x.com/antigravity/status/2125378937156944146) · 视频
  > Make your web apps agent-ready without rewriting your frontend.
  >
  > Use the Modern Web Guidance skill in Antigravity to add declarative WebMCP tools straight to your existing HTML forms, giving AI agents structured access while keeping the experience identical for human users.

  无需重写前端即可让你的 Web 应用具备面向智能体的能力。
  在 Antigravity 中使用 Modern Web Guidance 技能，可直接向现有 HTML 表单添加声明式 WebMCP 工具，在为人类用户保留完全一致体验的同时，赋予 AI 智能体结构化的访问能力。

- **11-25 03:49** · [原帖](https://x.com/antigravity/status/2125315892695216483) · 图 1
  > MCP Apps are now supported in Google Antigravity. Generate interactive charts, sandboxes, release boards & custom file viewers right into your workspace.

  Google Antigravity 现已支持 MCP Apps。可直接在工作区内生成交互式图表、沙盒、发布看板和自定义文件查看器。

- **11-25 03:49** · [原帖](https://x.com/antigravity/status/2125315920801288612) · 视频
  > The CodeRabbit Antigravity Plugin now supports MCP Apps. Review and secure your code right where you write it, bringing interactive code review straight into your agent's workflow.

  CodeRabbit Antigravity Plugin 现已支持 MCP Apps。直接在编写代码的地方审查并加固你的代码，把交互式代码审查无缝融入智能体的工作流。

- **11-24 09:04** · [原帖](https://x.com/antigravity/status/2125032843550028030) · 视频
  > No more guessing what your agent is doing mid-run.
  >
  > Progress checklists are now live in Antigravity. Track every step in real time, and expand the full breakdown whenever you want to double-check the work.
  >
  > Built from your feedback, and we are just getting started.

  再也不用猜测智能体在运行中途正在做什么。
  进度清单（Progress checklists）现已在 Antigravity 上线。你可以实时追踪每一步进展，随时展开完整拆解以复核工作成果。
  该功能源自你们的反馈，而这仅仅是个开始。

- **11-22 02:00** · [原帖](https://x.com/antigravity/status/2124201177344582136) · 视频
  > Make Google Antigravity feel like home.
  >
  > Customize your keyboard shortcuts to match your muscle memory. Just head to Settings (or type /keybindings in the CLI) to rebind any command.

  让 Google Antigravity 用起来像家一样顺手。
  自定义键盘快捷键以契合你的肌肉记忆。只需前往 Settings（或在 CLI 中输入 `/keybindings`），即可重新绑定任意命令。

- **11-21 07:30** · [原帖](https://x.com/antigravity/status/2123921833883840650) · 视频
  > We updated /btw in Antigravity to do a lot more than answer one-off side questions.
  >
  > Previously, /btw was a quick way to ask a question while your main agent was busy. Now, /btw allows you to fork, explore, and promote side threads without ever losing your place.

  我们升级了 Antigravity 中的 `/btw`，现在它的能力远不止回答一次性的旁白问题。
  此前，`/btw` 是在主智能体忙碌时快速提问的方式；现在，`/btw` 支持分叉、探索并提升支线会话，同时绝不会让你丢失主线进度。

- **11-21 07:30** · [原帖](https://x.com/antigravity/status/2123921837507707367) · 视频
  > Try in the CLI

  在 CLI 中体验。

- **11-21 05:24** · [原帖](https://x.com/antigravity/status/2123890186308239857) · 视频
  > Building with @MongoDB in Antigravity just got easier. The official MongoDB Atlas (Managed MCP) plugin connects to MongoDB’s hosted MCP server with 7 expert skills: query in natural language, optimize slow queries, review schemas & build Vector Search.
  >
  > Try today: antigravity://customizations/marketplaces/antigravity-plugins-partners/plugins/mongodb-atlas

  在 Antigravity 中基于 @MongoDB 进行开发变得更加轻松。官方 MongoDB Atlas（Managed MCP）插件可直连 MongoDB 托管的 MCP 服务器，内置 7 项专家技能：支持自然语言查询、优化慢查询、审查 Schema 以及构建 Vector Search。
  立即体验：`antigravity://customizations/marketplaces/antigravity-plugins-partners/plugins/mongodb-atlas`

### 向阳乔木（@vista8）

**作者总结**

- 持续迭代自研播客工具 Subcast（`subcast.qiaomu.ai`）：推出 MCP 与 CLI 新功能，支持接入任意 Agent 通过对话获取 YouTube 与小宇宙播客摘要并自动剪辑高光；正在开发 Subcast 移动版，称赞 DeepSeek API 单一 Key 即可统一支持大模型、ASR、TTS 与搜索。
- 推出并升级常用软件推荐网站 `software.qiaomu.ai` 与对应 Skill（`npx skills add joeseesun/qiaomu-mac-software --skill qiaomu-mac-software`）：无需 Skill 也可在线选择推荐软件，海报支持选字体与去水印，并从提供 3 万个真实 Mac 应用图标的 macOSicons 选取 100 个热门图标辅助生成海报。
- 分享产品体验与行业观察：实测全新内核浏览器 Ladybird（`ladybird.org/#download`），认为简洁流畅但在 Chrome 生态下若非面向 Agent 前景难料；评论 Google 凭借 Neon 模型发力（称其智力水平介于 Fable 和 Opus 之间，并提到中转站接到蒸馏 Gemini 订单的传闻）；另分享儿子在天津大悦城书店偶遇父亲所著 AI 书籍的趣事。

- **11-26 14:46** · [原帖](https://x.com/vista8/status/2125843646130147811)
  > 实在太喜欢 DeepSeek API 了！
  >
  > 只需一个 Key，从大模型、ASR、TTS、搜索等就全支持了。
  >
  > 正在开发 Subcast 移动版，深有感触。
  >
  > 用户真的不想到处找 API，各个界面里填设置。
  >
  > 感谢 DeepSeek 实现大一统。

  原文为中文（无需翻译）。

- **11-26 13:29** · [原帖](https://x.com/vista8/status/2125824350981161404) · 图 1
  > 进一步升级了网站，从大家提交能发现很多公认的好工具。
  >
  > 不需要用 Skill 也可以选择你喜欢的软件推荐。
  >
  > 另外，海报生成可选字体、去水印。
  >
  > https://software.qiaomu.ai

  原文为中文（无需翻译）。

- **11-26 13:03** · [原帖](https://x.com/vista8/status/2125817777458127330) · 图 1
  > 这网站不错，提供了三万个真实 Mac 应用图标。
  >
  > 软件推荐就让从这里选了 100 个热门软件图标，方便大家生成海报。
  >
  > 地址见评论

  原文为中文（无需翻译）。

- **11-26 13:03** · [原帖](https://x.com/vista8/status/2125817814313533830)
  > 网址
  > 卡片：macOSicons | over 30k macOS App Icons

  原文为中文（附卡片：macOSicons，提供超过 3 万个 macOS 应用图标）。

- **11-26 12:45** · [原帖](https://x.com/vista8/status/2125813209206800652) · 图 1
  > 安装了一个全新内核的浏览器 Ladybird，非常简洁，速度也还行。
  >
  > 但 Chrome 生态太好了，如果这个浏览器不是专门给 agent 做的。
  >
  > 未来前景不好说。下载地址见评论区

  原文为中文（无需翻译）。

- **11-26 12:46** · [原帖](https://x.com/vista8/status/2125813368883916937)
  > 下载地址 https://ladybird.org/#download

  原文为中文（无需翻译）。

- **11-25 17:16** · [原帖](https://x.com/vista8/status/2125518908690227356) · 图 1
  > 周末儿子跟几个同学去天津大悦城玩。
  >
  > 逛到书店，看到一堆 AI 相关的书，他同学发现某本书作者也姓乔。
  >
  > 所以拿起来指给他看，他震惊的发现作者竟然是他爹。
  >
  > 让他骄傲了一把，哈哈哈！

  原文为中文（无需翻译）。

- **11-25 16:30** · [原帖](https://x.com/vista8/status/2125507506466336778) · 图 1
  > 谷歌这次借助 Neon 模型雄起了。
  >
  > 最近各种好消息频传，智力水平介于 Fable 和 Opus 之间。
  >
  > 好像很多中转站都接到了蒸馏 Gemini 的订单？

  原文为中文（无需翻译）。

- **11-25 15:18** · [原帖](https://x.com/vista8/status/2125489242646405349) · 图 1
  > 快过年了，一起晒电脑桌面和好用的软件：
  >
  > https://software.qiaomu.ai
  >
  > 安装 Skill 生成：npx skills add joeseesun/qiaomu-mac-software --skill qiaomu-mac-software
  > 引用 @vista8：看 @HiTw93 分享推荐年度软件。
  >
  > 突发奇想，我让 Codex 读取我本机电脑，按近两个月软件使用频次做了一张类似的图。
  >
  > 正在沉淀成 Skill和一个网站，这样大家就都能分享推荐自己的常用工具，感觉有点意思。

  原文为中文（无需翻译）。

- **11-24 23:06** · [原帖](https://x.com/vista8/status/2125244592614506880) · 视频
  > 播客工具 Subcast 新功能： MCP 和 CLI
  >
  > 意味着你可以接入任意 Agent，通过 AI对话获取任意 Youtube 、小宇宙播客总结摘要。
  >
  > 还能通过对话自动剪辑高光，完全不用打开软件。
  >
  > https://subcast.qiaomu.ai
  >
  > 除了听播客还有学英语单词、视频剪辑等功能。
  >
  > 完全自定义，按需关闭或打开。

  原文为中文（无需翻译）。

## 抓取失败

无（全部 19 个账号均成功抓取）。
