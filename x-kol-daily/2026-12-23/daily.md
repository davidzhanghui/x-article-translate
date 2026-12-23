# X KOL 日报 · 2026-12-23

> 抓取范围：最近 24 小时（12-22 09:26 ~ 12-23 09:26 北京时间） · 覆盖 22 个账号 · 活跃 15 / 静默 7 / 失败 0 · 共 51 条

## 全局总结

最近 24 小时 AI 生态迎来密集发布潮，22 个关注账号中 15 个活跃（7 个静默、0 个失败），共收录 51 条动态与 9 篇长帖/串推。主线集中在 Anthropic/Claude 围绕 Opus 5.6 与 Claude 3D Builds 展开的新一轮产品爆发、Google Antigravity 移动端上线与安全监督智能体评估、Meta Muse Network 协作能力落地、开源社区对 Anthropic 的 MITNC-1.0 许可证反制，以及黄仁勋在 No Priors 访谈中宣布芯片租赁与合规重构等重磅行业动态。

- **Claude 与 Opus 5.6 集中发布**：Addy Osmani（@addyosmani）发表《Getting the most out of Opus 5.6》长文详述新模型在 3D 渲染、图纸识别、盲拼鼠标操控与性能优化等基准上的全面提升；@claudeai 推出测试版 Claude 3D Builds 与网站登录保存（beta）功能；宝玉（@dotey）同步发布 Claude 3D Builds 中英文科普指南长文；@ClaudeDevs 宣布 Artifacts 支持调用摄像头与麦克风、Messages API 支持断点续写（resumable messages）、OSS Scanner 上线两月助近 600 个开源项目修复超 2.1 万个漏洞，并上线下雪版 Claude FM；@AnthropicAI 分享用 Claude 协助暗物质轴子探测研究的客座文章。
- **个人智能体与多 Bot 协作**：@Muse 连发多条动态展示 Muse Network（好友的 Muse 协同规划行程）、Instacart 站内结账与 Impossible List 礼单工具；Alexandr Wang（@alexandr_wang）转发 Tarek Sheasha 对 Muse Network 的架构介绍；宝玉（@dotey）长文拆解齐俊元（Today AI）深度访谈，探讨“以人为中心”个人智能体新网络，并推荐 Lee Robinson 关于常驻型智能体的斯坦福讲座；小互（@xiaohu）报道 Grok bot 即将支持 Bot 之间直接通话交流。
- **移动与多端编程助手演进**：Cognition（@cognition）置顶宣布 Devin 正式登陆 iOS；Google Antigravity（@antigravity）发布移动端开发演示串推及 Google Play / App Store 下载链接，歸藏（@op7418）实测反馈其支持 GitHub 云端项目与远程电脑控制且 iOS 适配液态玻璃；OpenCode（@opencode）与 Command Code（@CommandCodeAI）均宣布上线 Kimi K3.2 Flash，Command Code 同时发布上周更新串推（覆盖 DeepSeek V4.1 Flash 1214、Gemini Helium、Agentic Session Messaging 等）。
- **AI 安全治理与行业合规**：Google DeepMind（@GoogleDeepMind）发布安全监督智能体（security oversight agent）早期评估，结合规则代码与选择性 AI 推理在动作执行前拦截风险；宝玉（@dotey）译介并整理黄仁勋重返英伟达 CEO 后在 No Priors 的深度访谈，披露将在有监管疑虑地区改用“保留芯片所有权、出租算力”模式、设立董事会直管首席合规官并新设临时首席运营团队。
- **MITNC-1.0 开源许可证反制发酵**：向阳乔木（@vista8）提到继 Anthropic 限制预训练研究政策后，对所有人开放唯独排除 Anthropic 的 MITNC-1.0（“MIT + NO CLAUDE”）许可证据称已在短短数日内出现在 11,000 个仓库中，并晒图调侃 Anthropic。
- **软件范式与 AI 创业讨论**：Addy Osmani（@addyosmani）引用 Boris Cherny 文章指出软件开发最昂贵的已是“小想法”，呼吁小团队瞄准 AI 目前只能做到一半的问题直接构建展示；宝玉（@dotey）整理 Anthropic Labs 负责人 Mike Krieger 访谈长文，强调开发门槛消失后壁垒回到注意力、品味与克制，界面正走向“用完即扔”。
- **AI 3D 创作、年度盘点与个人工具**：歸藏（@op7418）与向阳乔木（@vista8）双双体验了“让 AI 给 2026 年的自己写一封信”的热门提示词并给出全文；歸藏还用 GPT-6.3 Astra 配合高斯泼溅与纯代码制作圣诞视频；宝玉推荐基于 Opus 5.6 纯 Python 代码生成的《松鼠眼中的世界》项目；向阳乔木发布开源阅读学习软件 Sip（细品）10 分钟演示并推荐 Kaze 浏览器与北京 NextToken 年度盘点播客录制预告。

## 账号动态

### Cognition（@cognition）

**作者总结**

- 置顶宣布 Devin 正式推出 iOS 版本。
- 强调 Devin 运行在独立计算机上，即便合上笔记本、失去网络信号或去滑雪，任务也会继续推进。

- **12-23 00:15** · [原帖](https://x.com/cognition/status/2135408967232991441) · 置顶
  > Devin is now on iOS ⛷️
  >
  > Devin runs on its own computer, so it keeps working when you:
  > ▪️ Close your laptop
  > ▪️ Lose service
  > ▪️ Drop into a black diamond

  Devin 现已登陆 iOS。Devin 运行在自己的独立计算机上，因此当你遇到以下情况时它依然会持续工作：合上笔记本电脑、断开网络信号、滑入黑钻级雪道。

### OpenCode（@opencode）

**作者总结**

- 宣布 Kimi K3.2 Flash 现已在 OpenCode Go 中上线可用。

- **12-22 23:29** · [原帖](https://x.com/opencode/status/2135397222821073210)
  > Kimi K3.2 Flash is now available in OpenCode Go

  Kimi K3.2 Flash 现已在 OpenCode Go 中上线。

### Command Code（@CommandCodeAI）

**作者总结**

- 发布 9 条串推回顾上周全部更新：上线 DeepSeek V4.1 Flash 1214 与 Fast 版、限时免费 Crux Alpha、上调 Kimi K3.1 Pro 额度至 60 美元、上线 Mistral 5 Flash/Nano 与 Gemini Helium，以及 Agentic Session Messaging、2026 Wrapped 和桌面端 /btw 与子智能体。
- 当日另发短推预告 Kimi K3.2 Flash。

- **12-22 16:30** · [原帖](https://x.com/CommandCodeAI/status/2135291752307364089) · [长帖全文（HTML）](long/2135291752307364089.html)
  > 回顾 Command Code 上周更新（9 条串推）：DeepSeek V4.1 Flash 1214 与 Fast、Crux Alpha、Kimi K3.1 Pro、Mistral 5 Flash/Nano、Gemini Helium 上线，并推出 Agentic Session Messaging、2026 Wrapped 与桌面端 /btw 与子智能体。

- **12-22 11:33** · [原帖](https://x.com/CommandCodeAI/status/2135217161652302053)
  > Kimi K3.2 Flash

  Kimi K3.2 Flash。

### Anthropic（@AnthropicAI）

**作者总结**

- 发布客座文章推荐：物理学家 Ben Safdi 教授阐述如何借助 Claude 在理论、计算与实验设计上共同寻找暗物质候选粒子轴子（axion）。

- **12-23 01:54** · [原帖](https://x.com/AnthropicAI/status/2135433803820892562) · [卡片]
  > Dark matter makes up most of the matter in the universe, yet we don’t know what it is.
  >
  > In this guest post, Prof. Ben Safdi describes working with Claude across theory, computation, and experimental design to look for the axion, a dark matter candidate.

  暗物质构成了宇宙中的大部分物质，但我们仍不知道它是什么。在这篇客座文章中，Ben Safdi 教授介绍了他如何与 Claude 协作，横跨理论、计算与实验设计，共同搜寻暗物质候选粒子——轴子（axion）。（卡片标题：Will Claude discover dark matter? No, but it can help (a lot)；链接：https://t.co/MYjhx5Xgka）

### ClaudeDevs（@ClaudeDevs）

**作者总结**

- 上线下雪版 Claude FM（https://clau.de/radio）并附演示视频。
- 宣布 Artifacts 支持调用摄像头与麦克风（面向网页与桌面端所有方案，企业版需主动开启），并展示 @maxleiter 用 Claude Opus 5.6 制作的体感滑雪游戏。
- Messages API 新增断点续写消息（resumable messages），允许长输出或超时任务在中断处继续执行（每次续写视为新请求计费）。
- 发布 3 条串推汇总 OSS Scanner 上线两月成果：近 600 个关键开源项目已修复超 21,000 个漏洞（含 4,000+ 高危/严重漏洞），新增私密 GitHub Security Advisories 等三项改进。

- **12-23 07:00** · [原帖](https://x.com/ClaudeDevs/status/2135510706996854821) · [视频]
  > it's snowing on Claude FM ❄️
  >
  > grab a blanket and get cozy with Clawd
  >
  > https://clau.de/radio

  Claude FM 下雪了。裹上毯子，和 Clawd 一起享受惬意时光：https://clau.de/radio（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135492318153023488/img/PrZEWltgijv7Wv3N.jpg）

- **12-23 05:08** · [原帖](https://x.com/ClaudeDevs/status/2135482569533657371)
  > You can now use your camera and microphone in artifacts!
  >
  > Build apps that follow your movement, respond to your voice, react to music, and more.
  >
  > Each artifact asks for access first. Available on web and desktop for all plans (opt-in for Enterprise).

  你现在可以在 Artifacts 中使用摄像头和麦克风了！可以构建跟随动作、响应语音、随音乐互动等应用。每个 Artifact 都会先请求授权。现已向所有方案的网页端和桌面端开放（企业版需主动开启）。

- **12-23 05:08** · [原帖](https://x.com/ClaudeDevs/status/2135482570972250416) · [视频]
  > . @maxleiter built this snowboarding game with Claude Opus 5.6, using code and 3D software. You don’t need 5.6 to use the camera or mic in your own artifacts.

  @maxleiter 使用 Claude Opus 5.6 结合代码与 3D 软件制作了这款滑雪板游戏。在自己的 Artifacts 中使用摄像头或麦克风并不需要 Opus 5.6。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135481892715495424/img/XaMJg4NpUSKiK5DS.jpg）

- **12-23 04:00** · [原帖](https://x.com/ClaudeDevs/status/2135465622318596371)
  > On the Messages API, Claude can now keep working on problems that are too big for one response.
  >
  > With resumable messages, when a response pauses because it hit its output or time limit, Claude can pick up where it stopped.

  在 Messages API 中，Claude 现在可以继续处理单次响应装不下的大型问题了。借助可续写消息（resumable messages），当响应因达到输出或时间上限而暂停时，Claude 可以从中断处继续。

- **12-23 04:00** · [原帖](https://x.com/ClaudeDevs/status/2135465623669162198)
  > Use it for your hardest problems, like deep research and analysis, where output may not fit in one response.
  >
  > Each resume is a new request, so your prompt and the earlier output are billed as input.

  可将它用于最具挑战性的任务，例如单次响应无法容纳全部输出的深度研究与分析。每次续写都是一次新请求，因此你的提示词与之前的输出会作为输入计费。

- **12-23 02:08** · [原帖](https://x.com/ClaudeDevs/status/2135437432845750523) · [长帖全文（HTML）](long/2135437432845750523.html)
  > OSS Scanner 上线两月进展与更新（3 条串推）：近 600 个关键开源项目修复超 21,000 个漏洞（含 4,000+ 高危/严重），新增私密 GitHub Security Advisories、最低严重级别过滤与自定义报告补丁格式。

### Claude（@claudeai）

**作者总结**

- 宣布 Claude 3D Builds 进入测试版，用户描述物件并经仿真验证后即可 3D 打印或手工制作，展示齿轮带翼独角兽玩具与立体圣诞贺卡两段演示视频。
- 推出网站登录凭证保存功能（beta），面向美国 Pro、Max 与 Ultra 用户的 Mac/iOS（含 Claude 与 Claude Duet），默认每次登录需通过通行密钥（passkey）确认，密码不进入对话。

- **12-23 06:08** · [原帖](https://x.com/claudeai/status/2135497794446372898) · [视频]
  > Claude 3D Builds is now in beta. Describe an object, try it out in a simulation, then print it or build it yourself. Here’s what people are already making:
  >
  > A winged unicorn toy. Push it along, and the gears make its legs trot and its wings flap.

  Claude 3D Builds 现已进入测试版。描述一个物件，在仿真中试用体验，然后打印或亲手制作出来。以下是大家已经在做的作品：一款带翼独角兽玩具，向前推动时，齿轮会让它的腿奔跑并让翅膀扇动。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135496167093850113/img/x4hpRrGxVgDLpvDR.jpg；https://pbs.twimg.com/amplify_video_thumb/2135496179995590656/img/lK_KyNJ2gZl0NHoE.jpg）

- **12-23 06:08** · [原帖](https://x.com/claudeai/status/2135497796354556313) · [视频]
  > A design for a pop-up Christmas card, with a tree and a little house inside.

  一款立体弹出式圣诞贺卡设计，内部包含一棵圣诞树和一间小屋。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135495877028388864/img/BAciOfnxrRJu4ttQ.jpg）

- **12-23 00:10** · [原帖](https://x.com/claudeai/status/2135407515081064800) · [视频]
  > You can now save logins for the sites you use with Claude.
  >
  > When a task needs one, Claude can sign in and keep going. By default, you approve each sign-in.
  >
  > Rolling out in beta on Pro, Max, and Ultra plans in the US. Works on Mac and iOS, in Claude and Claude Duet.

  你现在可以为常用网站在 Claude 中保存登录凭证。当任务需要登录时，Claude 可以代为登录并继续执行；默认情况下，你需要批准每一次登录。目前正在美国区的 Pro、Max 与 Ultra 方案中以测试版推出，支持 Mac 与 iOS 上的 Claude 和 Claude Duet。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135406664316575744/img/nG7fq3VtC07uV4fa.jpg）

- **12-23 00:10** · [原帖](https://x.com/claudeai/status/2135407517861822973) · [卡片]
  > By default, you approve each sign-in with your passkey. Your password goes to the site’s sign-in page, not into your chat, and you can remove a login anytime in Settings.
  >
  > Learn more:

  默认情况下，你通过通行密钥（passkey）批准每次登录。你的密码会直接发送到网站的登录页面而不会进入对话中，且随时可在设置中删除登录信息。了解更多：（卡片标题：Save logins so Claude can sign in for you | Claude Help Center；链接：https://t.co/3SepzAdqIO）

### Google DeepMind（@GoogleDeepMind）

**作者总结**

- 分享其安全监督智能体（security oversight agent）的早期评估报告。
- 该内置防御机制结合规则代码与选择性 AI 推理，在自主 AI 执行操作前进行审查，同时避免拖慢日常工作。

- **12-22 22:18** · [原帖](https://x.com/GoogleDeepMind/status/2135379373309960493) · [视频]
  > We’re sharing an early assessment of our security oversight agent: a built-in defense to help autonomous AI work independently while keeping safety at the center.
  >
  > Working alongside our existing safeguards, it combines rule-based code and selective AI reasoning to inspect actions before they run – all without slowing down routine work.
  >
  > Find out more → https://goo.gle/3XUtmGP

  我们分享安全监督智能体（security oversight agent）的早期评估结果：这是一种内置防御机制，帮助自主 AI 独立工作的同时始终把安全放在核心位置。它与现有安全防护协同运行，结合基于规则的代码和选择性 AI 推理，在操作执行前进行审查，且不会拖慢日常工作。详情：https://goo.gle/3XUtmGP（视频 poster：https://pbs.twimg.com/tweet_video_thumb/HaJkBqrXsAA78WG.jpg）

### Muse（@Muse）

**作者总结**

- 发布 4 条产品与品牌动态：推出礼物灵感工具 Impossible List、上线 Muse Network（让好友的 Muse 之间协同安排行程日期、票务和细节）、支持在 Muse 内直接核对并完成 Instacart 生鲜订单结账，以及配图轻松短推。

- **12-23 07:00** · [原帖](https://x.com/Muse/status/2135510706342830336) · [图 1]
  > sorry i wore white but this was important

  抱歉我穿了白色，但这事挺重要的。

- **12-23 05:00** · [原帖](https://x.com/Muse/status/2135480507672539381) · [视频]
  > Meet the Impossible List, a space for everyone who’s impossible to shop for. Answer a few quick questions about them and get a list of fun gift ideas 🎁
  >
  > https://muse.ai/s/the-impossible-list-cc5x0wugwps/1fvrd0xDY_mepyvC2jzL1RHUhL6GMsvNdzvw8SKAnqo

  来看看 Impossible List，一个专门服务“最难挑礼物人群”的空间。只需回答几个简短问题，就能拿到一份有趣的礼物清单。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135411997327982592/img/p6HxTTusVgrpWmi8.jpg）

- **12-23 03:00** · [原帖](https://x.com/Muse/status/2135450304833560744) · [视频]
  > Spend the trip together, not coordinating in the group chat.
  >
  > Muse Network lets your Muse coordinate with your friends’ Muses on dates, tickets, and details, so group plans actually come together.

  把时间花在一起旅行上，而不是在群聊里反复协调。Muse Network 让你的 Muse 与朋友的 Muse 协同处理日期、票务与细节，让结伴出行计划真正落地。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135376753317011456/img/pzECZF9n0QuHldSF.jpg）

- **12-22 23:00** · [原帖](https://x.com/Muse/status/2135389912715370580) · [视频]
  > The grocery list can be long. Check out doesn’t have to be 🛒
  >
  > You can now review your @Instacart order and check out without leaving Muse.

  采购清单可以很长，但结账不必繁琐。现在无需离开 Muse，即可核对并完成 @Instacart 订单结账。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135375910006046721/img/FbfuznpZc3Bcg-iH.jpg）

### 歸藏(guizang.ai)（@op7418）

**作者总结**

- 体验了近期热门的“让 AI 回顾一年给用户写信”提示词，感叹多一个视角看自己以及今年 AI 与个人成长的变化，并提及图二提供适合 Codex 的提示词。
- 用 GPT-6.3 Astra 纯代码结合高斯泼溅（Gaussian Splatting）生成圣诞意象转换视频，配乐也由 AI 完成。
- 引用 Varun Mohan 帖文跟进 Antigravity 移动端 App 上架，评价其支持从 GitHub 运行云端项目修改及连接远程电脑控制，iOS 端还上了液态玻璃效果。

- **12-23 00:51** · [原帖](https://x.com/op7418/status/2135417868393340992) · [图 2]
  > 用了一下这几天很火的提示词，AI 可能比我们自己还要了解我们
  >
  > 多一个视角看自己挺好的，它举的下面这个例子确实可以更好的体现今年的 AI 和我自己的发展
  >
  > 看完确实没忍住，眼睛尿尿了
  >
  > 尤其最后一句确实让我想起了，十几年前那个在宿舍临摹别人拟物图标的那个人，他如果知道十几年后的自己，已经能一个人做这么多事情应该也会很意外吧
  >
  > 如果你常用的是 Codex 而不是 ChatGPT 可以试试图二的提示词

  原文即中文。

- **12-22 17:47** · [原帖](https://x.com/op7418/status/2135311212305068222) · [图 1]
  > 太漂亮了

  原文即中文。

- **12-22 10:31** · [原帖](https://x.com/op7418/status/2135201610544611511) · [视频]
  > 看 @simonxxoo 玩的很开心，我也试了一下。
  >
  > 让 6.3 Astra 用高斯泼溅做了些圣诞节的意象转换，纯代码，音乐也是他写的

  原文即中文。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135199989215408129/img/b0xiSieowYiC0vyt.jpg）

- **12-22 10:13** · [原帖](https://x.com/op7418/status/2135197088120271295) · [图 1]
  > Antigravity 的移动端 APP 上架了
  >
  > 支持直接从 GitHub 运行你的云端项目进行修改，也可以连接你的远程电脑控制
  >
  > 做得挺完整的，iOS 还上了液态玻璃
  > 引用 Varun Mohan @_mohansolo：Launching the Antigravity mobile app on both Android and iOS today. It's been a pleasure to use for both managing remote agents and remote control. We know you've been waiting so please try and let us know what you think! Swarming has never been easier 🚀

  原文即中文。引用译文（Varun Mohan）：今天在 Android 和 iOS 上同步发布 Antigravity 移动应用。用它管理远程智能体和远程控制体验非常好。知道大家等很久了，欢迎试用并告诉我们你的想法！Swarm 协同从未如此轻松。

### 宝玉（@dotey）

**作者总结**

- 高产发布 5 篇长帖/X Article：黄仁勋 No Priors 深度访谈摘要（芯片租赁转型、合规升级与 60 人扁平架构）、齐俊元 Today AI 4.5 小时访谈精要（个人智能体新网络）、Claude 3D Builds 中英双语指南、Mike Krieger 访谈整理（开发门槛消失后的品味与克制）。
- 另推荐 Lee Robinson 在斯坦福 CS146S 讲述常驻型智能体的讲座、yan5xu 剖析 MCP 与 Agent 工具设计的文章、Daniel Zambrini 用 Opus 5.6 纯 Python 代码生成的《松鼠眼中的世界》项目（含 GitHub 地址），并同步黄仁勋开场道歉译文与电影《塞尔达传说》4 月底上映消息。

- **12-23 05:34** · [原帖](https://x.com/dotey/status/2135489243652686265)
  > Lee Robinson（曾任 Vercel 产品副总裁、在 Cursor 做过产品，现在在 SpaceX 参与搭建 Grok Bot）在斯坦福 CS146S 的 45 分钟讲座，把能连续工作几周甚至几个月的常驻型智能体拆开讲了一遍。

  原文即中文。

- **12-23 04:05** · [原帖](https://x.com/dotey/status/2135466692025163854) · [长帖全文（HTML）](long/2135466692025163854.html)
  > 黄仁勋重返英伟达 CEO 后接受 No Priors 深度访谈摘要：计划在有监管疑虑地区保留芯片所有权改用租赁交付、设立董事会直管首席合规官、以近乎免费开源模型防御网络攻击，并新设临时首席运营团队补齐 60 人扁平架构短板。

- **12-23 03:09** · [原帖](https://x.com/dotey/status/2135452751136280760)
  > 项目地址：
  > 引用 Daniel Zambrini @DanielZambrini：Repo: https://github.com/Zambrini/squirrel-view-opus-5-6

  原文即中文。引用译文（Daniel Zambrini）：代码仓库：https://github.com/Zambrini/squirrel-view-opus-5-6。

- **12-23 02:33** · [原帖](https://x.com/dotey/status/2135443744858226765) · [视频]
  > 电影《塞尔达传说》 要来了， 4 月底上映

  原文即中文。（视频 poster：https://pbs.twimg.com/media/HaJkoVma4AAfJrg.jpg）

- **12-23 01:44** · [原帖](https://x.com/dotey/status/2135431288467447837) · [视频]
  > "松鼠眼中的世界" 做的挺酷，提示词见原推
  > 引用 Daniel Zambrini @DanielZambrini：Opus 5.6 can make all of this from a simple single prompt. This is the new version of "The world through the eyes of a Squirrel" 100% code: No AI video generation. No downloaded 3D assets. No photographs. No prerecorded audio. Just 2,479 lines of Python across 28 scripts.

  原文即中文。（引用视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135351839147118593/img/avkfHjvqQn1y53n_.jpg）引用译文（Daniel Zambrini）：Opus 5.6 只靠一条简单提示词就能做出这一切。这是新版《松鼠眼中的世界》，100% 纯代码：无 AI 视频生成、无下载 3D 素材、无照片、无预录音频，仅 28 个脚本共 2,479 行 Python。

- **12-22 16:12** · [原帖](https://x.com/dotey/status/2135287399391383747) · [长帖全文（HTML）](long/2135287399391383747.html)
  > 整理 Claude 官方访谈 Mike Krieger 谈 AI 创业：开发门槛消失后壁垒回到组织注意力、产品品味与客户反馈闭环；面向未来模型做产品应采用临时“支撑架”思路，Anthropic Labs 靠双周评审避免“屋顶养老院”。

- **12-22 15:43** · [原帖](https://x.com/dotey/status/2135279985141182972) · [视频]
  > 黄仁勋（Jensen Huang）： 很高兴见到大家，谢谢。
  > Sarah Guo： 对你和英伟达来说，过去这一个月真是不平静。关于这一切，你有什么想说的？
  > 黄仁勋： 我深感警醒。我在个人生活中犯了严重的错误，我对妻子不忠。我对自己的婚外情感到羞愧，我伤害了妻子、伤害了家人，伤害了这个世界上我最爱的人。
  > 而因为英伟达的身份，我的个人错误没能只停留在个人层面。它最终伤害了公司，伤害了我们的员工——那么多和我一起拼命打拼、共同建立这家公司的人；也伤害了美国公众，以及那些一直信赖我、信赖并依靠我们公司的人。对于我所造成的痛苦与折磨，我深感愧疚。
  > 我从中吸取了极其深刻的教训。走到今天，我必须把这一切、把所有学到的教训，转化为动力，去努力成为我所能做到的最好的父亲、最好的丈夫，以及最好的领导者。我下定决心要做到这一点。
  > Sarah Guo： 所以你回来了？
  > 黄仁勋： 我百分之百回归了。
  > 引用 sarah guo @saranormous：Jensen Huang said he is deeply humbled by his mistakes, but he’s channeling what he’s learned into being a better father, husband and leader. And he’s 100% back.

  原文即中文。（引用视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135205305793560576/img/wn3RRl_9zpR0RY71.jpg）引用译文（Sarah Guo）：黄仁勋表示他对自己的错误深感警醒，并正把学到的教训转化为成为更好父亲、丈夫与领导者的动力，他已百分之百回归。

- **12-22 14:50** · [原帖](https://x.com/dotey/status/2135266792629055938) · [长帖全文（HTML）](long/2135266792629055938.html)
  > 整理《张小珺Jùn｜商业访谈录》对齐俊元（Today AI）的 4.5 小时访谈：软件入口向个人智能体收拢而硬件分散，区分“以事为中心”与“以人为为中心”智能体，并探讨直接能力连接网络与节点负责人组织架构。

- **12-22 14:40** · [原帖](https://x.com/dotey/status/2135264166793322924) · [长帖全文（HTML）](long/2135264166793322924.html)
  > 宝玉《Claude 3D Builds 科普指南》英文版 X Article，补充 12 月 21 日测试版上线、Pro/Max/Ultra 订阅开放范围及 STEP 导出可能残留已删除零件数据的隐私提示。

- **12-22 13:48** · [原帖](https://x.com/dotey/status/2135251139629101296) · [长帖全文（HTML）](long/2135251139629101296.html)
  > 科普指南拆解 Claude 3D Builds：Partdown 2 纯文本配方 + Rust/WASM 的 ShapeKit 几何内核 + MuJoCo 物理仿真 + 自研有限元求解器，把参数化 CAD、受力测试与 3D 打印切片装进单个浏览器页面。

- **12-22 09:59** · [原帖](https://x.com/dotey/status/2135193408327340427)
  > 干货推荐，相当的有技术含量，需要反复阅读才能消化吸收，不过如果你想了解 MCP 和 Agent 工具值得仔细看看
  > 引用 yan5xu @yan5xu：年初被小龙虾🦞嫌弃的 MCP，为什么现在生态反而越做越好了？今天我们该如何理解并设计给 Agent 用的工具。

  原文即中文。

### 小互（@xiaohu）

**作者总结**

- 简报称 Grok bot 即将支持 Bot 之间直接互相通话交流。

- **12-22 21:25** · [原帖](https://x.com/xiaohu/status/2135365998874447906)
  > Grok bot 即将支持 Bot 直接互相通话交流
  >
  > 也就是我的 Bot 可以和你的 Bot 直接聊天😳

  原文即中文。

### Alexandr Wang（@alexandr_wang）

**作者总结**

- 引用 Tarek Sheasha 的上线推文，推荐其关于 Muse Network 构建原理的博客文章。

- **12-22 10:04** · [原帖](https://x.com/alexandr_wang/status/2135194860768641250) · [视频]
  > check out more from Tarek on muse network!
  > 引用 Tarek Sheasha @bigT_sheesh：🎄Muse Network just launched! 🎄 It has been a true blast building this and I am so excited to see how you all use this to connect your Muses together to collaborate on thins, share Spaces, Feed units, Goals, and more. I just published this blog post that explains how we built

  快来看看 Tarek 关于 Muse Network 的更多分享！（引用视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135124723445223424/img/vHCGYnFxbaXvSaTY.jpg）引用译文（Tarek Sheasha，原文截断）：Muse Network 刚刚上线！构建这个功能非常开心，也很期待看到大家用它连接彼此的 Muse 来协作、分享 Spaces、Feed 单元、Goals 等。我刚发了一篇博客介绍我们是如何构建它的……

### Google Antigravity（@antigravity）

**作者总结**

- 发布 Antigravity 移动端应用演示视频，涵盖远程与本地实例切换、语音输入启动 `/swarm`、追踪实时子智能体与制品，以及在手机上用 Antigravity Apps 插件部署应用。
- 附上 Google Play 与 App Store 下载链接。

- **12-23 06:26** · [原帖](https://x.com/antigravity/status/2135502140407689594)
  > Download on Google Play: https://play.google.com/store/apps/details?id=com.google.android.apps.antigravity
  > Download on the App Store: https://apps.apple.com/app/id6825611661

  Google Play 下载：https://play.google.com/store/apps/details?id=com.google.android.apps.antigravity ；App Store 下载：https://apps.apple.com/app/id6825611661 。

- **12-23 06:25** · [原帖](https://x.com/antigravity/status/2135502136100217302) · [视频]
  > Learn more about developing with the Antigravity mobile app.
  >
  > This walkthrough covers switching between remote and local (via remote control) instances, kicking off a /swarm with voice input, tracking live subagents and artifacts, and deploying an app with the Antigravity Apps plugin, all right from your phone.

  了解如何使用 Antigravity 移动应用进行开发。本演示涵盖在远程与本地（通过远程控制）实例间切换、用语音输入启动 `/swarm`、实时追踪子智能体与制品，以及使用 Antigravity Apps 插件部署应用，全程都可在手机上完成。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135501752350670848/img/6eMyrsTKq-k9SwzU.jpg）

### 向阳乔木（@vista8）

**作者总结**

- 分享“让 AI 给 2026 年的自己写一封信”完整提示词与 Codex 实测感受，并预告次日下午在北京录制约 5 小时的 NextToken 年度盘点播客（嘉宾含 @HiTw93、@hq4ai、@AAAAAAAJtoy）。
- 关注 MITNC-1.0（“MIT + NO CLAUDE”）开源许可证据称已扩散至 11,000 个仓库，并配图评价 Anthropic。
- 为开源阅读学习软件 Sip（细品）录制 10 分钟演示（含今日细品、知识卡片/视频、双语字幕精听、社交源/微信读书导入与内置 MCP），同时推荐卡比的 Kaze 浏览器（https://t.co/4bKL35xUIu）及 @HiTw93 演示的新 AI coding 产品。

- **12-23 01:28** · [原帖](https://x.com/vista8/status/2135427242889297968)
  > 提示词如下：
  > “2026年快要结束了，请给我写一封信吧，你可以查看其他的聊天和记录
  > 我们已经认识了很久，这一年里，你也见过许多不同状态下的我。
  > 我想知道，在今年即将结束的时候，你有什么想对我说的话。
  > 可以是你对我的观察、理解和新发现，可以是我自己尚未意识到的东西，也可以是你想提醒我、反驳我、肯定我，或者一直没有机会告诉我的事情。
  > 不必刻意讨好我，不必为了安慰而安慰，也不必遵循任何固定的结构。请不要局限于我们最近的聊天，尽可能回顾这一年来你所认识的我。
  > 至于写什么、怎么写、写多长，都由你决定。
  > 我想读一封真正写给我的、属于2026年的信。”

  原文即中文。

- **12-23 01:23** · [原帖](https://x.com/vista8/status/2135425970916196460) · [图 1]
  > 歸藏发我一段提示词，我发给了 Codex，生成结果很感动！
  >
  > 真好像一个人懂你，一眼看透你的性格。
  >
  > 提示词见评论区

  原文即中文。

- **12-22 23:29** · [原帖](https://x.com/vista8/status/2135397362457870339)
  > 明天下午，杨攀、橘子、歸藏和我，邀请了一些朋友来北京录 NextToken 年度盘点播客。
  >
  > 有Mole 、Kaku 开发者 @HiTw93
  >
  > 虚拟偶像 Yuri 的创造者汗青 @hq4ai
  >
  > WaytoAGI 社区发起人 AJ @AAAAAAAJtoy
  >
  > 还有几个嘉宾可能不在 X 上，大家有什么想问的问题欢迎留言，也可以帮大家带个好，哈哈哈。
  >
  > 计划录5 小时，剪辑好以后近期发。
  > 引用 向阳乔木 @vista8：卡比和我现场看@HiTw93 演示一个AI coding新产品，太简洁丝滑了。期待上线。

  原文即中文。

- **12-22 18:15** · [原帖](https://x.com/vista8/status/2135318356966461485) · [图 1]
  > 卡比和我现场看 @HiTw93 演示一个AI coding新产品，太简洁丝滑了。
  >
  > 期待上线。

  原文即中文。

- **12-22 17:21** · [原帖](https://x.com/vista8/status/2135304712270545235)
  > 笑死了，最近一个新的开源许可证开始流传，叫 MITNC-1.0，全称是 "MIT + NO CLAUDE"。
  >
  > 对所有人开放，唯独把 Anthropic 排除，哈哈哈。
  >
  > 据说这个许可证已经出现在 11000 个仓库里，就在短短这么几天。

  原文即中文。

- **12-22 13:56** · [原帖](https://x.com/vista8/status/2135253084540633433) · [图 4]
  > （无正文）

- **12-22 13:15** · [原帖](https://x.com/vista8/status/2135242727931760655) · [图 2]
  > A社是有点苟啊！

  原文即中文。

- **12-22 10:36** · [原帖](https://x.com/vista8/status/2135202694822600781) · [视频]
  > 给最近做的阅读学习软件 Sip（细品）录了个 10 分钟演示。
  >
  > 初衷很简单：现在 AI 信息、播客、公众号和电子书太多了，根本看不过来，想把它们收到一起。
  >
  > 这版加了不少自己天天在用的东西：
  > ① 今日细品：把热门 Newsletter 和公众号聚成一份杂志早报，不想看就点“听早报”，还能一键转成讲解视频
  > ② 任意文章生成视频 / PPT 知识卡片：左右键快速翻完长文，划线笔记直接转海报，“记忆闪电”自动串起以前看过的相关内容
  > ③ 播客和视频精听：像 a16z 这种两小时没字幕的节目，拉下来用本机模型几秒出双语字幕，还能顺手查词进生词本、导出 Anki
  > ④ 社交源 + 微信读书 + 电子书：扫码直接导入知乎、即刻、B 站、YouTube 关注，支持几乎所有电子书格式
  > ⑤ 内置 MCP：接上自己的 AI Agent 后，直接让它去查 Lex Fridman 最新一期讲了什么、拉字幕做总结
  >
  > 怕界面太杂的话，设置里可以把不用的栏目全关掉，只留自己顺手的。
  >
  > 软件开源免费，Mac / Windows / Linux 都能用，感兴趣可以试试：
  > 官网：https://sip.qiaomu.ai
  > GitHub：https://github.com/joeseesun/sip

  原文即中文。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135198745000292352/img/M1QOsBNBCJam-Dpg.jpg）

- **12-22 10:28** · [原帖](https://x.com/vista8/status/2135200848632598636) · [卡片]
  > 下载地址

  原文即中文。（卡片标题：Kaze: the browser that works while you browse；链接：https://t.co/4bKL35xUIu）

- **12-22 10:28** · [原帖](https://x.com/vista8/status/2135200792659538019) · [图 1]
  > 卡比的 Kaze 浏览器牛逼，多平台发布太简单了！
  >
  > 录制好视频，一句话全自动写文案上传。
  >
  > 有了这个，相当于把所有网站都加上了 MCP 和 CLI。
  >
  > 比如现在我都不打开 Suno了，一句话生成歌曲下载。
  >
  > 下载地址见评论区

  原文即中文。

### Addy Osmani（@addyosmani）

**作者总结**

- 发布 X Article 长文《Getting the most out of Opus 5.6》，系统对比 Opus 5.6 与 Opus 5.5（及 Fable 5.2）在 3D、图纸、盲拼、性能优化与 PCB 改版上的表现，并给出 `CLAUDE.md` 与 API 参数建议。
- 引用 Boris Cherny 的《software-singularity》文章，发表长推探讨“软件中最昂贵的是小想法”，鼓励极小团队去攻克大模型目前只能做到一半的真实问题。

- **12-23 04:48** · [原帖](https://x.com/addyosmani/status/2135477690685902962) · [长帖全文（HTML）](long/2135477690685902962.html)
  > 引用 Boris Cherny 文章谈 AI 时代的软件奇点：编码不再是主要工作量，最昂贵的是“小想法”，鼓励一两人小团队瞄准大模型尚只能做到一半的问题直接做出来。

- **12-22 15:10** · [原帖](https://x.com/addyosmani/status/2135271682311168394) · [长帖全文（HTML）](long/2135271682311168394.html)
  > X Article 长文《Getting the most out of Opus 5.6》：全方位对比 Opus 5.6 与 5.5 在 3D 场景、图纸识读、盲拼鼠标控制与代码性能优化上的跃升，并给出提示词、`CLAUDE.md` 与 API 调用调优清单。

## 今日静默账号（最近 24 小时无新帖）

- @devindevelopers — 最近 24 小时无新帖
- @GeminiApp — 最近 24 小时无新帖
- @karpathy — 最近 24 小时无新帖
- @_mohansolo — 最近 24 小时无新帖
- @kevinhou22 — 最近 24 小时无新帖
- @katelyn_lesse — 最近 24 小时无新帖
- @thedankoe — 最近 24 小时无新帖

## 抓取失败

- 无。22 个账号均成功抓取。
