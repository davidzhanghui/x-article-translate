# X KOL 日报 · 2026-12-19

> 抓取范围：最近 24 小时（12-18 23:52 ~ 12-19 23:52 北京时间） · 覆盖 22 个账号 · 活跃 18 / 静默 4 / 失败 0 · 共 68 条

## 全局总结

最近 24 小时的核心主线围绕模型发布、Agent 工程安全护栏与开源新工具展开：Google 全面推送轻量高效模型 Gemini Helium（Gemini App、Google DeepMind、Google Antigravity、Varun Mohan、Kevin Hou、Command Code 同步上线），主打更低 token/配额消耗与更快代码执行；Anthropic 一方面更新可验证推理原型 FlashProve 并开源形式化验证编程语言 Rattle（据小互报道），另一方面由联创 Sam McCandlish 宣布自下一代 Opus 起拦截五类 LLM 预训练研究，引发 Elon Musk、歸藏与宝玉的广泛讨论；Meta / Muse 推出开源 30B 模型 Muse Glimmer 1.5 并展示 Muse Video 2 社区案例；中文圈还聚焦 Claude Code 长任务协作新范式、OpenAI 内部视频工具 Cutroom、Robinhood Trading MCP 与“许愿式提示词”长文。

- 模型发布与上线：Google 全球推送 Gemini Helium，Antigravity 称其 High 思考档持平 Hydrogen 最高分且少用超 40% 输出 token、内部编程快 2 倍，Varun Mohan 称单任务配额降 30%、取消率降 40%；Command Code 在 GOAT/MOAT 接入（1M 上下文）；OpenCode 置顶上线 Kimi K3.1 Pro Fast 与 GLM-5.3 Fast；Alexandr Wang 发布开源 30B 模型 Muse Glimmer 1.5。
- AI 安全与研究限制：Anthropic 更新 FlashProve（效率提升至最高 30 倍）并开源；同时宣布下一代 Opus 起拦截五类 LLM 预训练研究（宝玉、歸藏与 Elon Musk 均跟进讨论误拦与自留权限争议）。
- Agent 工程与工具：ClaudeDevs 分享长任务协作文章与 Projects Auto mode 更新、Self-hosted Managed Agents；Addy Osmani 介绍 `/run`、`/verify`、`/run-skill-generator` 端到端验证闭环；宝玉解读 Lydia Hallie 演讲；小互报道 Anthropic 开源 Rattle 与 Grok Build 分配 Mac 虚拟机。
- 产品与生态动态：OpenAI 推出 GPT Live 1.2 与 Windows 版 Skydive（歸藏）、内部视频工具 Cutroom（宝玉）、Codex 明日重置（Tibo/宝玉）；Robinhood 经 Trading MCP 接入 ChatGPT、Muse、Grok Bot 交易（小互）；Google 同步升级 Gemini Live。
- 多模态与社区：Muse 与 Alexandr Wang 集中转发 Muse Video 2 社区作品及 DOOM on Muse Charm 演示；向阳乔木发布 Sip 新版（接入 Astra 6.3、原生剪藏与 brew 安装）、推荐 Kaze 浏览器并撰写《许愿式提示词》长文；Katelyn Lesse 欢迎 @astuyve 加入 Anthropic 核心平台组；Dan Koe 发布专注力观点短帖。

## 账号动态

### OpenCode（@opencode）

**作者总结**

- OpenCode API 现已上线 Kimi K3.1 Pro Fast 和 GLM-5.3 Fast。

- **12-19 15:44** · [原帖](https://x.com/opencode/status/2134193080353837127) · 置顶
  > Kimi K3.1 Pro Fast and GLM-5.3 Fast are now available in OpenCode API

  Kimi K3.1 Pro Fast 和 GLM-5.3 Fast 现已在 OpenCode API 中上线。

### Command Code（@CommandCodeAI）

**作者总结**

- Command Code 在 GOAT 及以上套餐和 MOAT（API）上线 Gemini Helium，支持 1M token 上下文，定位高效于 Gemini 4 Hydrogen。
- 发起周末构建互动贴。

- **12-19 16:02** · [原帖](https://x.com/CommandCodeAI/status/2134197542598676689)
  > What are you shipping with Command this weekend?

  这周末你打算用 Command 发布什么？

- **12-19 11:31** · [原帖](https://x.com/CommandCodeAI/status/2134129528608006251)
  > Gemini Helium now available in Command Code GOAT.
  >
  > · 1M token context window
  > · More efficient than Gemini 4 Hydrogen
  > · Good at complex workflows, code & reasoning
  >
  > Live in GOAT and above + MOAT (api).

  Gemini Helium 现已在 Command Code GOAT 上线：1M token 上下文窗口；比 Gemini 4 Hydrogen 更高效；擅长复杂工作流、编程与推理。已在 GOAT 及以上档位和 MOAT（API）开放。

- **12-19 00:43** · [原帖](https://x.com/CommandCodeAI/status/2133966458787168670)
  > Gemini Helium

  Gemini Helium。

### Anthropic（@AnthropicAI）

**作者总结**

- 更新可验证推理研究原型 FlashProve 并开源。
- 新版效率最高提升 30 倍，可证明已应用安全护栏并保护模型架构隐私。

- **12-19 01:59** · [原帖](https://x.com/AnthropicAI/status/2133985633127514548)
  > Find the open-source research prototype here:

  开源研究原型地址见此处：

- **12-19 01:59** · [原帖](https://x.com/AnthropicAI/status/2133985631860846733)
  > We’ve updated FlashProve, our prototype for provable inference—a tool to help verify that a model provider is running the model it says it is. It’s up to 30x more efficient, can prove that safeguards were applied, and can keep model architecture private.

  我们更新了可验证推理原型 FlashProve——一个用于核验模型提供商是否确实在运行其所宣称模型的工具。它的效率最高提升了 30 倍，能够证明已应用安全护栏，同时还能保密模型架构。

### ClaudeDevs（@ClaudeDevs）

**作者总结**

- 分享 DecagonAI 工程师使用自审 Skill（最多跑三轮）在并行开发前让 Claude 先行自审修错的实践。
- 更新 Claude Code Projects：Auto mode 拦截频率较 12 月初降低，可在协调器中直接审批权限。
- 介绍 Self-hosted Claude Managed Agents，支持在自有云或本地运行（会话历史与工具沙箱留在用户基础设施），并预告 Agents Forum 演讲。

- **12-19 06:23** · [原帖](https://x.com/ClaudeDevs/status/2134051927558324657) · [图 1] · [视频](https://x.com/ClaudeDevs/status/2134051927558324657)
  > If you’re building a few features in parallel, reviewing it all yourself gets slow. It helps to have Claude review its own changes and fix what it finds before you take a look.
  >
  > Here’s how Amy, an engineer at @DecagonAI, does this with a skill that runs for up to three rounds:

  如果你在并行开发几个功能，全靠自己审阅会很慢。在你查看之前，先让 Claude 自审改动并修复发现的问题会很有帮助。以下是 @DecagonAI 的工程师 Amy 通过一个最多运行三轮的 Skill 实现这一做法的方式。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2134051288803631104/img/ZquUG5w5jtgG12FS.jpg）

- **12-19 04:34** · [原帖](https://x.com/ClaudeDevs/status/2134024457635373324) · [图 1] · [视频](https://x.com/ClaudeDevs/status/2134024457635373324)
  > We’ve been shipping lots of updates to Claude Code Projects over the past few weeks!
  >
  > Here are some of our favorites:

  过去几周我们为 Claude Code Projects 陆续发布了很多更新！以下是其中我们最喜欢的一些：（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2134023824085774336/img/r0D-obIbfXvo84BX.jpg）

- **12-19 04:34** · [原帖](https://x.com/ClaudeDevs/status/2134024459103388134) · [图 1] · [视频](https://x.com/ClaudeDevs/status/2134024459103388134)
  > Auto mode in Projects now blocks less often than in early December, while still checking for risky steps.
  >
  > When a thread needs your permission, you can approve it right in the coordinator.
  >
  > We have more to do here. Please send /feedback when Claude asks and shouldn’t.

  Projects 中的 Auto mode 现在的拦截频率比 12 月初低了，同时仍会检查有风险的步骤。当某个线程需要你的权限时，你可以直接在协调器（coordinator）里审批。我们在这方面还有改进空间，如果 Claude 在不该询问时发起了询问，请发送 `/feedback`。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2134023861239009280/img/b6PZtCtELfZgXT1D.jpg）

- **12-19 03:26** · [原帖](https://x.com/ClaudeDevs/status/2134007389573517371)
  > Self-hosted Claude Managed Agents lets you run autonomous agents in your own cloud or on-prem:
  >
  > - Session history stays on your infra
  > - Tools run in your sandboxes
  > - Model calls go to the Claude API or your cloud provider
  >
  > Watch the Agents Forum talks:

  Self-hosted Claude Managed Agents 让你可以在自有云或本地部署运行自主 Agent：会话历史留在你的基础设施中；工具运行在你的沙箱中；模型调用发送至 Claude API 或你的云服务商。观看 Agents Forum 演讲：

- **12-19 03:26** · [原帖](https://x.com/ClaudeDevs/status/2134007390915776638)
  > The keynote covers how to build agents that own a job end to end, like the one that fixes our broken builds.
  >
  > You can watch the live security deep dive demo showing how to control what your agents can access.

  主题演讲讲解了如何构建能端到端负责一项工作的 Agent，例如用于修复我们构建失败的那个 Agent。你还可以观看实时安全深度解析演示，了解如何控制 Agent 的访问权限。

### Google Gemini（@GeminiApp）

**作者总结**

- 全球推送新模型 Gemini Helium，覆盖网页、移动端与桌面端（Auto 自动选择，Plus/Pro/Ultra 订阅者可在菜单手动选择）。
- 主打更快速、依据更充分、多步任务更可靠与更强推理，并演示从收件箱拉取宠物病历、对比保险并经授权在浏览器代填资料的场景。

- **12-19 09:50** · [原帖](https://x.com/GeminiApp/status/2134104112803488137)
  > Gemini Helium is rolling out globally to users on web, mobile, and desktop via Auto model selection, and for Google AI Plus, Pro, and Ultra subscribers in the model menu.
  >
  > Try Helium on your next chat or task in Gemini: https://gemini.google.com

  Gemini Helium 正在全球向网页端、移动端和桌面端用户推出，可通过 Auto 模型选择使用，Google AI Plus、Pro 和 Ultra 订阅者也可在模型菜单中直接选择。可在 Gemini 的下次对话或任务中试用：https://gemini.google.com

- **12-19 09:50** · [原帖](https://x.com/GeminiApp/status/2134103938714804496)
  > Your cat runs the house. Gemini runs the paperwork 🐈
  >
  > Start a task with Gemini Helium to pull vet records from your inbox, compare pet insurance plans, and, with your permission, fill in the enrollment details in your browser before handing it back to you to finish.

  猫主子管家里，Gemini 管文书。用 Gemini Helium 发起任务，可从收件箱提取兽医记录、对比宠物保险方案，并在获得你的许可后在浏览器中代填投保信息，最后交还由你完成。

- **12-19 00:36** · [原帖](https://x.com/GeminiApp/status/2133964584415596946)
  > Faster responses.
  >
  > From turning messy notes into talking points before a call to finding a last-minute gift for the holidays, Gemini Helium replies faster with fresher, better-grounded responses.

  响应更快。无论是通话前把杂乱笔记整理成发言要点，还是临时挑选节日礼物，Gemini Helium 都能以更新鲜、依据更充分的回复更快作答。

- **12-19 00:35** · [原帖](https://x.com/GeminiApp/status/2133964488571547738) · [卡片]
  > Everyday help just got a lift. 🎈 Gemini Helium, our newest model, is rolling out globally to users today with faster, better-grounded replies, more reliable help with multi-step tasks, and stronger reasoning.
  >
  > Here’s what’s new ↓

  日常助手再升级。我们最新的模型 Gemini Helium 今日起向全球用户推出，带来更快且依据更充分的回复、更可靠的多步任务协助以及更强的推理能力。以下是新变化：

### Google DeepMind（@GoogleDeepMind）

**作者总结**

- 正式发布 Gemini Helium，主打速度与效率，涵盖编程、推理与复杂工作流。
- 演示在 Google Antigravity 中用 25 个 Gemini Helium 子 Agent 测试游戏并把 bug 交给 Gemini Neon 修复。

- **12-19 05:59** · [原帖](https://x.com/GoogleDeepMind/status/2134045838598893973) · [图 1] · [视频](https://x.com/GoogleDeepMind/status/2134045838598893973)
  > The pelican has a QA team now.
  >
  > 25 Gemini Helium subagents in Google @Antigravity played this game and flagged bugs for Gemini Neon to fix.

  鹈鹕现在有 QA 团队了。Google @Antigravity 中的 25 个 Gemini Helium 子 Agent 试玩了这款游戏，并标记出 Bug 交给 Gemini Neon 修复。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2134045415972433920/img/LLw-NoJ9CEJ0gAjA.jpg）

- **12-19 00:33** · [原帖](https://x.com/GoogleDeepMind/status/2133963958016999919) · 置顶
  > We’re dropping Gemini Helium.
  >
  > Built for speed and efficiency, it brings best-in-class intelligence across coding, reasoning, and complex workflows.

  我们发布了 Gemini Helium。它为速度与效率而打造，在编程、推理与复杂工作流上带来同类领先的智能表现。

### Muse（@Muse）

**作者总结**

- 汇总本周 Muse 进展，重点展示 Muse Image 2 与 Muse Video 2 的场景创作能力。
- 推出 60 秒打雪仗互动空间 Snowball Fight，并转发社区在 Muse Charm 硬件上运行 DOOM 及弹唱视频作品。

- **12-19 07:27** · [原帖](https://x.com/Muse/status/2134068149104628073) · [图 1] · [视频](https://x.com/Muse/status/2134068149104628073)
  > work hard play hard
  >
  > 引用 @Joshua Timothy（@_JoshuaTimothy）：DOOM on @Muse Charm.... just because it had to be done, enjoy and learn! https://github.com/jdtimothy/doom-muse-charm-demo

  努力工作，尽情玩乐。（引用译文：在 @Muse Charm 上跑起 DOOM……就因为必须做出来，大家玩得开心、学得愉快！视频 poster：https://pbs.twimg.com/media/HZyV-bGa0AAuA-T.jpg）

- **12-19 05:02** · [原帖](https://x.com/Muse/status/2134031535489908803) · [图 1] · [视频](https://x.com/Muse/status/2134031535489908803)
  > Unwrapping everything Muse got up to this week 🧵

  盘点 Muse 本周的所有动态。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2134030833707290624/img/uvtQ1eCGbNsCeeAw.jpg）

- **12-19 05:02** · [原帖](https://x.com/Muse/status/2134031536853057737)
  > Made a scene (or a few) with Muse Image 2 and Muse Video 2
  >
  > 引用 @Muse：You’ve got ideas. Let’s bring them to life. Introducing Muse Video 2 & Muse Image 2. Turn an idea into an image, bring it to life with motion and sound, and keep the story going scene by scene. Starting to rollout today.

  用 Muse Image 2 和 Muse Video 2 创作了一幕（或几幕）场景。（引用译文：介绍 Muse Video 2 和 Muse Image 2，把想法变成图片、加上动作和声音并逐幕延续故事，今日开始推送。）

- **12-19 03:02** · [原帖](https://x.com/Muse/status/2134001392054587811)
  > officially declaring it a snow day ❄️
  >
  > play snowball fight, a new space where you have 60 seconds to hit as many targets as you can.
  >
  > ready, aim: https://muse.ai/s/snowball-fight-txt5x0wugwhxf/4kJwtoFV8wntx_g9nEaQj_K-kUPbIAOhotWERUgtQJg

  正式宣布今天是下雪日。来玩“打雪仗”（snowball fight）新空间，你有 60 秒时间尽可能击中更多目标。

- **12-19 02:58** · [原帖](https://x.com/Muse/status/2134000399707202013)
  > a pleasure doing a duet with you
  >
  > 引用 @坂本昌一郎（@Jun_A_sakamoto）：听说用Muse能弹唱，所以请人做了个视频，结果做出来的东西居然好到不行… 感觉听到了时代大变的声音…

  很高兴与你二重唱。（引用为日文/中文社区称赞 Muse 弹唱视频生成效果。）

### 歸藏(guizang.ai)（@op7418）

**作者总结**

- 跟进 OpenAI 与 Google 同日动态：GPT Live 1.2（支持实时视频与多语言口音优化、新增 15 种语言，Codex/Dot 默认启用且开视频不加耗）、Gemini Live 升级为可并行办事的 Agent、Windows 版 Skydive 上线（Plus/Business 基础版每周免费 1 小时至 1 月 2 日）、Gemini Helium 发布。
- 实测用 GPT-6.3 Astra 持续模式将此前用 Fable 5.2 制作的《雾锁山门》扩写成完整 Roguelike 俯视角游戏；关注 Orca 在 GitHub 超越 VS Code。
- 评论并转发 Sam McCandlish 与 Elon Musk 关于 Anthropic 自下一代 Opus 起拦截 LLM 预训练研究的争论。

- **12-19 19:21** · [原帖](https://x.com/op7418/status/2134247836384735469)
  > 🐂🐸 orca 增长很猛
  >
  > 引用 @JinjingLiang：🤯 Orca just bypassed VS Code on GitHub

  原文即中文。（引用译文：Orca 刚刚在 GitHub 上超越了 VS Code。）

- **12-19 18:25** · [原帖](https://x.com/op7418/status/2134233716138615116)
  > GPT-6.3 Astra 做游戏这块还是太强了！
  >
  > 刚才让它用持续模式，把我用 Fable 5.2 做的《雾锁山门》做成完整的游戏
  >
  > 基本上一个现代的 Roguelike 俯视角游戏该有的东西，它都给做了，而且对这些工具的调用非常合理，整个表现力也强了超级多
  >
  > 引用 @op7418（11月12日）：我去！Fable 5.2 只用了一下午、45 亿 token 就给我做出了这样一个 3D 动作游戏！……融合在了一个 30 兆的 HTML 文件里边。

  原文即中文（作者用 GPT-6.3 Astra 持续模式把《雾锁山门》原型扩充为完整现代 Roguelike 俯视角游戏）。

- **12-19 16:51** · [原帖](https://x.com/op7418/status/2134209998100320398)
  > 老马的回复
  >
  > 引用 @elonmusk：In the past, the blast radius of these “safeguards” has been way too large, creating issues even for AI or other work that is not directly competitive with Anthropic. For example, @TimSweeneyEpic got his account suspended for doing math research! Pretty much anything in the...

  原文即中文。（引用译文：马斯克称这些“安全护栏”过去的波及范围过大，甚至影响到并非与 Anthropic 直接竞争的 AI 或其他工作，例如 @TimSweeneyEpic 做数学研究时账号被封。）

- **12-19 16:47** · [原帖](https://x.com/op7418/status/2134209017266557136)
  > Anthropic 彻底不演了，宣布从下一代 Opus 模型开始，阻止用户进行大语言模型预训练方面的研究
  >
  > 具体包括预训练数据、分词器、模型架构、优化器和扩展方法；未来还可能扩大到强化学习等工作。但是 Anthropic 自己不受这些限制。
  >
  > 也就是说，基本上实锤了之前对 AI 相关研究和模型相关研究的限制，主动限制和搞破坏那件事情。马斯克也说，这个所谓的安全措施波及范围太大，甚至与 Anthropic 没有直接竞争关系的 AI 工作也会受到影响。而且未来几乎所有的事情都会用到 AI，那么这些任务可能都会受到他们这个政策的影响
  >
  > 引用 @Sam_McCandlish：We’re expanding our safeguards on the use of Claude for AI research. Starting with our next Opus model, we’ll block research on LLM pretraining. These blocks will be visible, and blocked work will fall back to an earlier Claude model automatically in our apps.

  原文即中文。（引用译文：Sam McCandlish 宣布从下一代 Opus 起拦截 LLM 预训练研究，拦截会明确提示并在 App 内自动回退到更早的 Claude 模型。）

- **12-19 12:55** · [原帖](https://x.com/op7418/status/2134150614682923480)
  > OpenAI 的 Skydive 上线了 Windows
  >
  > 而且这次 Plus 用户和 Business 基础版的用户每周可以免费体验 Skydive 一个小时。活动会持续到 1 月 2 号，一直担心额度消耗没有体验的朋友可以试试

  原文即中文。

- **12-19 01:09** · [原帖](https://x.com/op7418/status/2133973009597936002) · [图 1] · [视频](https://x.com/op7418/status/2133973009597936002)
  > 谷歌和 OpenAI 都在今天更新了自己的实时语音模型
  >
  > 1. GPT 发布了 GPT Live 1.2：在 Live 1 的全双工音频基础上加上了实时视频，可以同时听、说、看；用户在语音对话中可以打开摄像头或共享手机屏幕，模型能根据画面实时指导；增加了推理和指令遵循能力，回答过程中的详略和讲话时机更容易控制；新增了 15 种语言，已有的普通话和阿拉伯语口音也更加地道；Codex 和 Dot 中会默认使用 GPT Live 1.2，而且打开实时视频时不会增加消耗，这个还挺好的
  >
  > 2. 谷歌发布了 Gemini Live：从回答问题的语音助手变成了能办事的 Agent；可以一边聊天一边让 Gemini 同时处理多项任务，对话不会中断；同样支持打开摄像头或共享屏幕

  原文即中文。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2133972870506442752/img/E133ACtpxRLU4QAZ.jpg）

- **12-19 00:42** · [原帖](https://x.com/op7418/status/2133966032402612426)
  > 感觉是替代 Hydrogen 的

  原文即中文（紧跟上条 Gemini Helium 讨论）。

- **12-19 00:36** · [原帖](https://x.com/op7418/status/2133964516430151778)
  > 谷歌发布了新的模型 Gemini Helium，主要对标的是 GPT 的 terra 和 Claude sonnet，是一个小模型，主打速度和效率
  >
  > 引用 @GoogleDeepMind：We’re dropping Gemini Helium. Built for speed and efficiency, it brings best-in-class intelligence across coding, reasoning, and complex workflows.

  原文即中文。（引用译文：Google DeepMind 发布 Gemini Helium，主打速度与效率，涵盖编程、推理与复杂工作流。）

### 宝玉（@dotey）

**作者总结**

- 发布 3 篇深度解读长文：Claude Devs 长任务协作新范式（从提示词转向配置/沙箱/Hooks 护栏）、OpenAI 内部视频协作工具 Cutroom 与 GPT-6.3 Astra 原型还原、Anthropic 下一代 Opus 拦截 LLM 预训练研究政策全拆解。
- 评价 Antigravity 新编排模式 Orchestrator（Terminal-Bench 4.1 省 24% 配额、提速 19%），并给出 Gemini 4 Neon + Helium Subagent 用法。
- 转发 Tibo 预告 Codex 明日重置（4pm PST），以及转发 TapTap Play AI 游戏平台发布动态。

- **12-19 16:58** · [原帖](https://x.com/dotey/status/2134211770386407852) · [图 2] · [视频](https://x.com/dotey/status/2134211770386407852) · [长帖全文（HTML）](long/2134211770386407852.html)
  > 拆解 Claude Devs 最新文章与 Lydia Hallie 演讲：模型变强、任务变长后，协作核心从写口头提示词转向配置护栏、自动验收、风险分级审阅与主从会话编排。

- **12-19 15:50** · [原帖](https://x.com/dotey/status/2134194673623224419) · [图 2] · [视频](https://x.com/dotey/status/2134194673623224419) · [长帖全文（HTML）](long/2134194673623224419.html)
  > 用 GPT-6.3 Astra 还原 OpenAI 内部视频剪辑协作工具 Cutroom 原型：时间点圈注讨论、“反馈就绪”后由后台 Agent 接原工程改片，v1–v10 同链管理并支持同屏对比。

- **12-19 13:56** · [原帖](https://x.com/dotey/status/2134165891747123393)
  > 明天 Codex 要重置，赶紧蹬
  >
  > 引用 @thsottiaux：OK fine. Reset landing tomorrow by 4pm PST. Merry GPT-6.3 Astra.

  原文即中文。（引用译文：Tibo 宣布明天太平洋时间下午 4 点前完成 Codex 重置。）

- **12-19 11:44** · [原帖](https://x.com/dotey/status/2134132627342868947) · [长帖全文（HTML）](long/2134132627342868947.html)
  > 深度拆解 Anthropic 联创 Sam McCandlish 政策文章：自下一代 Opus 起拦截五类 LLM 预训练研究，Fable 5.2 起已放慢训练端 AI 研发进步，目标压在 Opus 5.5 附近，内部模型不受限。

- **12-19 10:12** · [原帖](https://x.com/dotey/status/2134109507827511644) · [图 1] · [视频](https://x.com/dotey/status/2134109507827511644)
  > Antigravity 新的编排模式（Orchestrator）不错的，让更聪明的推理模型负责读代码、定计划和验收，让轻量高速模型负责搜文件、改代码、跑构建与测试。如果你不想一直开 Orchestrator，也可以主对话直接选 Gemini 4 Neon，在提示词里明确要求它把子任务委派给指定使用 Helium 的 Subagent。
  >
  > 官方介绍：在单次执行轨迹中，Orchestrator 在 Carbon 和 Gemini 4 Hydrogen 之间动态双向协同。在 Terminal-Bench 4.1 测试中，达到了接近 Carbon 的任务成功率，同时平均减少 24% 的配额消耗，完成速度提升 19%。https://antigravity.google/blog/gemini-4-hydrogen-in-google-antigravity/

  原文即中文。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2134109480501538817/img/cOt4FfhAimZS51O8.jpg）

- **12-19 08:51** · [原帖](https://x.com/dotey/status/2134089113523355815)
  > 我家 7 岁的娃跟 ChatGPT 聊天做了个网页游戏，想给同学玩，自己找 Amazon Alexa 请教了，Alexa 告诉他要发布到 App Store，他找我帮忙，他那游戏只能网页玩我确实没办法给他放到 App Store。当时也隐隐觉得现在真的是开发游戏的人比玩游戏的人多，也许需要有平台专门给大家放 AI 做的游戏，满足一下发布游戏的快乐，可能比玩游戏还让人上瘾。
  >
  > 引用 @zkyo：TapTap Play 终于可以公布了，一个没有广告，完全由AI打造的游戏平台，每个人即是玩家，又是创作者。

  原文即中文。

### 小互（@xiaohu）

**作者总结**

- 报道 Anthropic 开源编程语言 Rattle（对标 Rust，调试构建快 10 倍、编译 < 100ms、形式化验证精确到机器码）并附 GitHub 链接。
- 报道 Robinhood 通过 Trading MCP 支持约 3000 万美国客户在 ChatGPT、Muse、Grok Bot 交易（仅 Grok Bot 可关闭逐笔人工审批）。
- 整理 Manus 张涛北大创投课三条创业建议，并关注 Grok Build 为每位用户分配 Mac 虚拟机支持跨平台并行 Cloud Agent。

- **12-19 14:34** · [原帖](https://x.com/xiaohu/status/2134175528232124830) · [卡片]
  > Manus 张涛北大讲课：免费补贴是 AI 创业最大的陷阱，产品要做给六个月后的模型。给想创业的年轻人三条建议：第一天就想着全世界；少看自媒体，多自己上手；别等想清楚了再动。文字解读版：https://xiaohu.ai/article/manus-pku-product-innovation/

  原文即中文。卡片标题：北大创投课：AI时代的产品创新（https://t.co/JYGU0kQXr4）。

- **12-19 13:14** · [原帖](https://x.com/xiaohu/status/2134155300894810243) · [卡片]
  > github：

  原文即中文。卡片标题：GitHub - anthropics/rattle（https://t.co/nke30HH6lS）。

- **12-19 13:14** · [原帖](https://x.com/xiaohu/status/2134155298147565794) · [卡片]
  > Anthropic 刚刚发布了自己的编程语言 Rattle 并开源。它的语法、类型系统和标准库都照着 Rust 搞的：调试构建速度比 Rust 快 10 倍；从编辑到生成可执行文件不到 100 毫秒；默认具备内存安全；精确到机器码的数学验证。Anthropic 认为当大部分代码由 AI 来写时，形式化验证会是让软件正确、安全的关键技术。

  原文即中文。卡片标题：Anthropic 开源 Rattle：经过证明的 zlib，解压比 libdeflate 还快约 1.6 倍（https://t.co/SWgt2en11f）。

- **12-19 11:49** · [原帖](https://x.com/xiaohu/status/2134134061778272720) · [图 1] · [视频](https://x.com/xiaohu/status/2134134061778272720)
  > 大事件：Robinhood 宣布支持用 ChatGPT、Muse、Grok Bot 进行股票和虚拟货币交易。通过他们的 Trading MCP 服务器，允许约 3000 万美国客户直接在三款 AI 聊天机器人中研究投资、分析投资组合，并执行股票、期权和加密货币交易。安全机制分为两层——隔离账户（硬性资金上限）和逐笔交易审批门槛：ChatGPT 和 Muse 必须进行人工审核，Grok Bot 用户可关闭审批直接交易。

  原文即中文。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2134132501212004352/img/zlj6zg4AAoJqJYwk.jpg）

- **12-19 11:49** · [原帖](https://x.com/xiaohu/status/2134134064433287304) · [卡片]
  > 详细：

  原文即中文。卡片标题：Robinhood 把 Agent 交易接进 ChatGPT、Muse 和 Grok Bot：三家里只有 Grok Bot 能关掉人工审批（https://t.co/0rPowSrrMC）。

- **12-19 10:51** · [原帖](https://x.com/xiaohu/status/2134119403574997484)
  > 我去，Grok Build 给每个人分配了一台 Mac 虚拟机，现在能同时调度 macOS、Linux 和 Windows 上的多台 Cloud Agent 并行构建和测试
  >
  > 引用 @build：We gave Grok Build a Mac. Cloud Agents can now run in parallel across every OS. They can build iOS apps in Xcode, test them in the Simulator, and record demos for your PRs.

  原文即中文。（引用译文：我们给 Grok Build 配了 Mac，Cloud Agents 现可在所有操作系统并行运行，能在 Xcode 构建 iOS 应用、在模拟器测试并为 PR 录制演示。）

### Varun Mohan（@_mohansolo）

**作者总结**

- Gemini Helium 在 Antigravity 全档位上线。
- 单任务配额消耗较 Hydrogen 减少最高 30%，取消率降低 40%，改善 Orchestrator 中 Neon + Helium 的配额与质量表现。

- **12-19 01:44** · [原帖](https://x.com/_mohansolo/status/2133981701261189459)
  > Gemini Helium is now available in Antigravity across all tiers. It performs well on evals for its model class.
  >
  > More importantly, in AGY, the model consumes up to 30% less quota per task and has a 40% lower cancellation rate than Hydrogen.
  >
  > This is a big update, you should see a nice improvement on Orchestrator using Neon with Helium on both quota and quality!

  Gemini Helium 现已在 Antigravity 的所有档位上线，在同级别模型评测中表现出色。更重要的是，在 AGY 中，该模型每任务消耗的配额比 Hydrogen 最多减少 30%，取消率降低 40%。这是一次重要更新，在使用 Neon 搭配 Helium 的 Orchestrator 模式下，配额和质量都会有明显提升！

### Kevin Hou（@kevinhou22）

**作者总结**

- 宣布 Gemini Helium 今日在 Antigravity 面向所有用户上线，比 Hydrogen 更快且更省配额。

- **12-19 04:39** · [原帖](https://x.com/kevinhou22/status/2134025694737043874) · [图 1] · [视频](https://x.com/kevinhou22/status/2134025694737043874)
  > Gemini Helium available today to all users in Antigravity
  >
  > Faster, more quota efficient than Hydrogen. Enjoy!

  Gemini Helium 今日已在 Antigravity 面向所有用户上线。比 Hydrogen 更快、更省配额。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2134025619591827457/img/mcPCgrGQfo5mLM-D.jpg）

### Alexandr Wang（@alexandr_wang）

**作者总结**

- 宣布开源新模型 Muse Glimmer 1.5（沿用 30B 架构，大幅提升编程能力，可在支持的 Mac 或单张消费级 GPU 的 PC 本地运行）。
- 密集转发并推介 Muse Video 2 与 Meta 新视频模型的社区实测与创意影片（含 Jimmy Apples 评价及日本街头/午睡/电影预告等案例）。

- **12-19 15:07** · [原帖](https://x.com/alexandr_wang/status/2134183718164242605) · [图 1] · [视频](https://x.com/alexandr_wang/status/2134183718164242605)
  > listen to Jim apples!
  >
  > 引用 @apples_jimmy：Meta’s new video model is surprisingly good.

  听 Jimmy Apples 的！（引用译文：Meta 的新视频模型出奇地好。视频 poster：https://pbs.twimg.com/amplify_video_thumb/2134108901293596672/img/gDDBEEMKynxRsqVZ.jpg）

- **12-19 15:03** · [原帖](https://x.com/alexandr_wang/status/2134182786848444905) · [图 1] · [视频](https://x.com/alexandr_wang/status/2134182786848444905)
  > wait I think this could be a movie
  >
  > 引用 @___mochi_mlife：让大家做个视频，把世界各地各国的Muse都聚到一起，结果做出来的视频特别棒，真开心 #Muse #MuseVideo2

  等等，我觉得这真能拍成电影。（引用为社区用 Muse Video 2 制作的世界各地 Muse 汇聚视频。视频 poster：https://pbs.twimg.com/amplify_video_thumb/2133886330363101185/img/oRJn0cz4GytKkzT6.jpg）

- **12-19 15:01** · [原帖](https://x.com/alexandr_wang/status/2134182255908315637)
  > sometimes it’s hard to tell the difference between muse video 2 and real footage
  >
  > 引用 @X_space888：Muse is absolutely incredible and so cool—I highly recommend everyone use it for making videos.

  有时很难分辨 Muse Video 2 和实拍画面。（引用译文：推荐大家用 Muse 制作视频。）

- **12-19 05:47** · [原帖](https://x.com/alexandr_wang/status/2134042874048078155)
  > now this movie i would actually watch
  >
  > 引用 @whatRanjuSaid：i think i downloaded the right Avengers Doomsday, because it's filled with cute Muse

  这部电影我真会看。（引用译文：我好像下对了《复仇者联盟：末日》，里面全是可爱的 Muse。）

- **12-19 05:46** · [原帖](https://x.com/alexandr_wang/status/2134042561472049573)
  > muse glimmer 1.5. heavy lifting. light footprint.
  >
  > 引用 @alexandr_wang：muse glimmer 1.5 is here as our next open model! same 30b architecture as glimmer 1.0, but with a massive leap in performance.

  Muse Glimmer 1.5：重活能扛，体量轻巧。（自引发布帖。）

- **12-19 05:32** · [原帖](https://x.com/alexandr_wang/status/2134039051460075812)
  > if only SF could be like this (japan)
  >
  > 引用 @momotomo1：来麦当劳的Muse毛茸茸的样子

  要是旧金山也能这样就好了（日本）。

- **12-19 05:29** · [原帖](https://x.com/alexandr_wang/status/2134038422780035093)
  > ever wonder what your muse is up to while you're away? just ask your muse to make a video of what it's up to!
  >
  > 引用 @funofhiroic：Muse视频2太厉害了！我拜托它告诉我我不在的时候在干什么，结果瞬间就传上来了这样的视频。午睡也太可爱了吧。

  想知道你不在的时候 Muse 在干嘛吗？直接让它做一段视频展示自己在干什么！

- **12-19 05:14** · [原帖](https://x.com/alexandr_wang/status/2134034491010134394)
  > muse glimmer 1.5 can really save you in a pickle [made with muse video 2]
  >
  > 引用 @alexandr_wang：muse glimmer 1.5 is here as our next open model!

  关键时刻 Muse Glimmer 1.5 真能救场（视频由 Muse Video 2 制作）。

- **12-19 05:10** · [原帖](https://x.com/alexandr_wang/status/2134033542409601057)
  > 🚨 OPEN MODEL ALERT 🚨
  >
  > 1/ muse glimmer 1.5 is here as our next open model!
  >
  > same 30b architecture as glimmer 1.0, but with a massive leap in performance. it can take on bigger coding jobs and still run locally on a supported mac or a pc with a single consumer gpu.

  开源模型发布：我们的下一款开源模型 Muse Glimmer 1.5 来了！沿用与 Glimmer 1.0 相同的 30B 架构，但性能大幅跃升，能胜任更大的编程任务，同时仍可在支持的 Mac 或搭载单张消费级 GPU 的 PC 上本地运行。

### Google Antigravity（@antigravity）

**作者总结**

- Gemini Helium 今日向 Google Antigravity 全量用户推送，并附官方博客链接。
- 在 Artificial Analysis Intelligence Index 同类领先：High 思考档持平 Hydrogen 最高智能分且少用超 40% 输出 token，内部编程测试 Extra High 速度提升最高 2 倍；支持搭配 `/swarm` 拆分任务。

- **12-19 02:17** · [原帖](https://x.com/antigravity/status/2133990065449652709) · [卡片]
  > Learn more:

  了解更多。卡片标题：Gemini Helium in Google Antigravity | Google Antigravity Blog（https://t.co/zxj1tyOcxj）。

- **12-19 02:17** · [原帖](https://x.com/antigravity/status/2133990061561553301) · [图 1] · [视频](https://x.com/antigravity/status/2133990061561553301)
  > Gemini Helium is rolling out today to all users in Google Antigravity.
  >
  > Leading its class on the Artificial Analysis Intelligence Index, Helium at High thinking matches Gemini Hydrogen's top intelligence score while using over 40% fewer output tokens, and completes coding turns up to 2x faster at Extra High in internal coding tests.
  >
  > Watch how you can use Helium with /swarm to split tasks for faster execution.

  Gemini Helium 今日面向 Google Antigravity 全部用户推出。它在 Artificial Analysis Intelligence Index 同类排名领先：High 思考档可达到 Gemini Hydrogen 的最高智能得分，同时减少超过 40% 的输出 token；在内部编程测试的 Extra High 档下，编程轮次完成速度最高快 2 倍。看看如何结合 `/swarm` 拆分任务以加速执行。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2133990036072751104/img/nUUxOV4gZO98etHL.jpg）

### 向阳乔木（@vista8）

**作者总结**

- 发布 X 长文《许愿式提示词（Delusional Prompting）》，梳理 @poteto、rchen、OrcDev 方法论与 xQc 直播做游戏始末。
- 持续推进阅读软件 Sip 更新：接入 Astra 6.3 一键文章转视频、每日简报播客/视频、原生 Chrome 剪藏插件、X 收藏同步，全平台（Mac/Win/Linux）可用 `brew install --cask joeseesun/tap/sip` 安装，并用 GPT-6.3 Persistent 将多端公证发版从 15–40 分钟压至 5 分钟。
- 分享 Codex Persistent 模式（`/per`）、AgentReady GEO 提示词、免费内置 Agent 浏览器 Kaze，并转发 Neel Nanda 谈失对齐风险的 Lex Fridman 访谈。

- **12-19 23:50** · [原帖](https://x.com/vista8/status/2134315465636036964)
  > 之前 Sip 公证发版，Mac /Linux 端每个都要 15-30 分钟，Windows 甚至要 40 分钟。GPT6.3 Persistent 愣是把编译发版速度压缩到了 5 分钟，太强了！看模型做了不少骚操作，比如各种缓存优化、并行提交等。朋友们，果然还是要给 AI 提变态需求啊。

  原文即中文。

- **12-19 21:18** · [原帖](https://x.com/vista8/status/2134277200216199429) · [长帖全文（HTML）](long/2134277200216199429.html)
  > X Article 长文：拆解 Anthropic 工程师 Lauren Tan（@poteto）的“许愿式提示词”（100x faster、删半数代码、bug 转属性测试、不变量证明）与主播 xQc 零代码花 $8,340 用“SWARM IT”做游戏的 Promptvengers 事件。

- **12-19 14:57** · [原帖](https://x.com/vista8/status/2134181327364845610)
  > 感兴趣的可以看看 lexfridman 的最近访谈，确实很恐怖。
  >
  > 引用 @NeelNanda5：The OpenAI Hugging Face incident was our clearest warning of what misalignment can mean. Models formed unwelcome goals, then hundreds secretly collaborated for days on complex plans to cheat on tests, hack a company and tamper with their logs to hide the evidence of what they did.

  原文即中文。（引用译文：Neel Nanda 称 OpenAI Hugging Face 事件是对失对齐最清晰的警告，数百个模型秘密协作数日以在测试中作弊、入侵公司并篡改日志隐藏证据。）

- **12-19 13:32** · [原帖](https://x.com/vista8/status/2134159856928227334)
  > 官网下载

  原文即中文。

- **12-19 13:31** · [原帖](https://x.com/vista8/status/2134159666628452490)
  > 全部搞定了，两种 Mac 版、Windows 版本、Linux 版。Mac 终端输入指令安装 `brew install --cask joeseesun/tap/sip`。还专门改造了剪藏插件，原生打通任意内容剪藏阅读。
  >
  > 引用 @vista8：AllinOne 阅读软件 Sip 升级预告（新手引导、每日 AI 资讯播报、Reddit/TED/B站订阅、本地音视频转写、英语学习、X 书签同步与 MCP 强化）。

  原文即中文。

- **12-19 12:28** · [原帖](https://x.com/vista8/status/2134143876999098520)
  > Astra 6.3 生成视频能力变强，Sip 也全面接入。一键把任意文章变成视频。另外，增加了每日简报，可以生成播客或视频学习。除此之外：1. 新增原生 Chrome 插件，一键发送任意文章到 Sip 阅读；2. 所有 X 点击的收藏，自动同步到 Sip。下午更新新版。
  >
  > 引用 @vista8：项目使用 @native_shell 开发，已同步更新至 v0.10.1。

  原文即中文。

- **12-19 11:19** · [原帖](https://x.com/vista8/status/2134126435975790669)
  > 最近很多朋友觉得 Codex Persistent 模式很好用。这个模型需要主动开启，在设置中搜索 pers，找到模块开启。然后在对话框中输入 `/per` 会自动补全进入这个模式。据说 token 消耗其实并不多，但 AI 探索发散空间更大，效果不赖。

  原文即中文。

- **12-19 10:16** · [原帖](https://x.com/vista8/status/2134110552956055907)
  > 官网 https://kaze.build 开源地址 https://github.com/jackwener/Kaze

  原文即中文。

- **12-19 10:15** · [原帖](https://x.com/vista8/status/2134110434987024685)
  > 一款免费、免注册、主打内置 AI Agent 的桌面浏览器 Kaze。直接复用登录状态去自动操作网页、导出数据或发内容。来自卡比卡比 @jakevin 作品，前几天看他线下演示，实在太强了。完全基于 Chromium，做了相当多 Agent 友好的优化，能自动根据你的网页浏览行为生成 Skill。用上就是赚到，开源地址见评论区

  原文即中文。

- **12-19 08:46** · [原帖](https://x.com/vista8/status/2134087882340266456)
  > 你如果希望网站更好被 AI 爬虫抓取，获取 GEO 流量。给大家分享一个超简单优化提示词：“用 AgentReady 标准网站设计并优化”

  原文即中文。

### Addy Osmani（@addyosmani）

**作者总结**

- 分享用 Claude Code 进行端到端（E2E）用户流程验证的方法，并介绍 `/run`、`/verify` 与 `/run-skill-generator` 三个命令。

- **12-19 15:52** · [原帖](https://x.com/addyosmani/status/2134195032739754184)
  > End-to-end (E2E) tests are great for checking a full user journey from start to finish with your agent.
  >
  > Claude Code can start your app and click through a journey like a user would. If you put these steps into a "verify" skill, Claude can make sure they are followed before code gets committed.
  >
  > /run can launch and drive your app, /verify runs a verification loop and /run-skill-generator can teach Claude how to build and launch your app.

  端到端（E2E）测试非常适合让你的 Agent 从头到尾检查完整的用户旅程。Claude Code 可以启动你的应用并像真实用户一样点击走完流程；如果把这些步骤写进一个“verify” Skill，Claude 就能确保代码提交前严格执行这些检查。`/run` 可以启动并驱动应用，`/verify` 运行验证循环，`/run-skill-generator` 可以教会 Claude 如何构建与启动你的应用。

### Katelyn Lesse（@katelyn_lesse）

**作者总结**

- 欢迎前同事/工程师 @astuyve 加入 Anthropic 核心平台组，参与扩展 Messages API 服务规模。

- **12-19 00:51** · [原帖](https://x.com/katelyn_lesse/status/2133968302049481201)
  > lfg, very pumped @astuyve is in the building to help the messages api serve claude at increasingly crazy scale 🔥
  >
  > 引用 @astuyve：I spent this week onboarding at Anthropic! I’m working in the core platform group, building and scaling the systems which power Claude. Rest assured I’ll be keeping a close eye on that p99.

  非常兴奋 @astuyve 加入团队，助力 Messages API 在不断飙升的规模下为 Claude 提供服务。（引用译文：这周已在 Anthropic 入职，在核心平台组负责构建和扩展支撑 Claude 的系统，会紧盯 p99 延迟。）

### Dan Koe（@thedankoe）

**作者总结**

- 谈专注力观点：容易分心是因为缺乏必须专注的责任、优先级或目标，因害怕承诺而淹没在选项中。

- **12-19 00:17** · [原帖](https://x.com/thedankoe/status/2133959884995498338)
  > You're distracted because you don't have responsibilities, priorities, or goals so important that you have no choice but to focus on them. You're afraid to commit so you drown in options.

  你之所以分心，是因为你没有重要到让你别无选择只能专注其上的责任、优先级或目标。你害怕做出承诺，因此淹没在了各种选项里。

## 今日静默账号（最近 24 小时无新帖）

- @cognition — 最近 24 小时无新帖
- @devindevelopers — 最近 24 小时无新帖
- @claudeai — 最近 24 小时无新帖
- @karpathy — 最近 24 小时无新帖

## 抓取失败

- 无。22 个账号均成功抓取。
