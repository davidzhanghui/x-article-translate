# X KOL 日报 · 2026-12-28

> 抓取范围：最近 24 小时（12-27 09:07 ~ 12-28 09:07 北京时间） · 覆盖 22 个账号 · 活跃 8 / 静默 14 / 失败 0 · 共 15 条

## 全局总结

最近 24 小时（12-27 09:07 ~ 12-28 09:07 北京时间），22 个关注账号中共有 8 个活跃、14 个静默、0 个失败，共收录 15 条推文与 2 篇长帖。整体讨论聚焦在“shift left（检查前置）”的 AI Agent 工程化纠错方法论、OpenAI Codex 假期连续重置额度进展、Google Antigravity 免费托管名额规则与企业 CLI 智能体讨论，以及开源阅读产品 Sip 手机/iPad 端接近完成并集成 M5-TTS 离线语音。

- **Shift Left 检查前置方法论引发中英文双语联动**：Addy Osmani（@addyosmani）引用 lauren（@poteto）观点撰写长帖，阐述“发现智能体错误后立即补上类型/lint/测试/TLA+ 前置检查，并验证去掉修复后检查确实失败”，同时指出 `CLAUDE.md` 只是请求而构建失败才是检查；宝玉（@dotey）随后发布中文长帖梳理该概念的 2001 年软件工程来源并改写通用中文提示词。
- **Codex 假期额度连续重置**：歸藏（@op7418）与宝玉（@dotey）先后跟进 Tibo（@thsottiaux）发布的重置动态，包括此前 Plus 用户重置卡顿修复完成、12 月 27 日再补一次节日重置，以及 12 月 28 日北京时间凌晨 Tibo 表示“太平洋时间下午 4 点已按下开关，10–15 分钟后全球可见”，目前尚未明确次日是否继续重置。
- **Google Antigravity 部署额度与企业场景提问**：宝玉（@dotey）整理 Antigravity 免费托管规则（Pro/Ultra 订阅最多同时在线 10 个应用，与 AI Studio 共享名额池，删除时须同步清理 `.cloud.run` 网址绑定）；Varun Mohan（@_mohansolo）面向大型 F500 企业开发者公开征询：采购的企业级 AI Agent 产品相比在 VM 内运行 AGY CLI 配合多智能体蜂群有哪些优势。
- **Sip 多端开发推进与 M5-TTS 离线语音选型**：向阳乔木（@vista8）表示经一整天开发后 Sip 的 iOS、安卓与 iPad 客户端已基本成型，后续完善 WebDAV 与 iCloud 同步即可开源（配套 Safari/Chrome 插件支持 YouTube/B 站双语翻译、文章剪藏与单词复习）；离线 TTS 调研后选定 5000 万参数的开源项目 `ASLP-lab/M5-TTS`（支持六种语言及粤语、四川话）。
- **其他品牌互动与日常动态**：Command Code（@CommandCodeAI）发起年底构建话题互动；Muse（@Muse）发布“让 Muse 代为跟进回环”的图文宣传；宝玉（@dotey）转发 GPT-3 发布前的 OpenAI 团建旧照；小互（@xiaohu）以“我是美国人”幽默回应网友要求封号；其余 14 个账号过去 24 小时无新帖。

## 账号动态

### Command Code（@CommandCodeAI）

**作者总结**

- 发布年底社区互动提问，询问开发者在 2026 年最后一周正在构建什么项目。

- **12-28 09:01** · [原帖](https://x.com/CommandCodeAI/status/2137353085496225841)
  > What are you building this last week of 2026.

  你在 2026 年的最后一周正在构建什么。

### Muse（@Muse）

**作者总结**

- 发布单图宣传推文，强调可由 Muse 代劳“跟进回环”（circling back）类事务。

- **12-27 22:30** · [原帖](https://x.com/Muse/status/2137194288631161306) · [图 1]
  > Let your Muse do the circling back.

  让你的 Muse 来帮你做跟进回环。

### 歸藏(guizang.ai)（@op7418）

**作者总结**

- 跟进 Tibo（@thsottiaux）关于 Codex 额度再次重置及修复 Plus 用户重置卡顿的消息，提到明日（12 月 27 日）还将有一次假期重置，将于太平洋时间下午 4 点前到账。

- **12-27 09:34** · [原帖](https://x.com/op7418/status/2136999080434008348)
  > 又重置了，刚才充值 plus 用户没有完成，他们修复了一下
  >
  > 估计不少人昨晚都开着持续模式死命蹬呢
  >
  > （引用 Tibo @thsottiaux：Plus reset got a bit stuck, but done now. Tomorrow there is another one to celebrate the holidays. Lands by 4pm PST. x.com/i/status/21369…）

  原文即中文。（引用 @thsottiaux 译文：Plus 的重置刚才卡了一下，现在已经完成。明天为了庆祝假期还会有一次重置，太平洋时间下午 4 点前到账。）

### 宝玉（@dotey）

**作者总结**

- 连续追踪 Tibo（@thsottiaux）的 Codex 假期额度重置消息，最新一条确认 12 月 28 日清晨已完成新一轮重置，但未明示次日是否继续。
- 介绍 Google Antigravity 网页应用免费发布托管规则：Pro 或 Ultra 订阅最多同时在线 10 个，与 AI Studio 共用名额池；补充删除单个应用时需连带清理 `.cloud.run` 网址绑定。
- 发布中文长帖解读 Addy Osmani 的 “shift left”（检查前置）概念及其 2001 年软件工程来源，并改写包含“验证报错”步骤的通用中文提示词。
- 转发 François 分享的 GPT-3 发布前 OpenAI 团建旧照（附图 3 张）。

- **12-28 08:38** · [原帖](https://x.com/dotey/status/2137347475476185477)
  > Codex 已经重置了，不过没说明天是否重置，期待继续重置
  >
  > （引用 Tibo @thsottiaux：At 4pm PST today, something was pressed. It takes 10-15 minutes for the world to notice.）

  原文即中文。（引用 @thsottiaux 译文：今天太平洋时间下午 4 点，按下了某个按钮。全世界大概需要 10 到 15 分钟才能察觉到。）

- **12-27 17:46** · [原帖](https://x.com/dotey/status/2137122953053749354) · [图 3]
  > GPT-3 发布前的 OpenAI 团建合影
  >
  > （引用 François @Francoisbuilds：Found an old gem: Open AI offsite pic pre GPT 3 launch）

  原文即中文。（引用 @Francoisbuilds 译文：翻到一张老照片珍品：GPT-3 发布前的 OpenAI 团建合影。）

- **12-27 16:53** · [原帖](https://x.com/dotey/status/2137109582929449404) · [长帖全文（HTML）](long/2137109582929449404.html)
  > 结合 Addy Osmani 推文与 2001 年 Larry Smith 原文，发布中文长帖阐释 “shift left”（前置检查）的方法论与三步通用提示词。

- **12-27 15:11** · [原帖](https://x.com/dotey/status/2137084006529151313)
  > 27 日还有一次重置
  >
  > （引用 Tibo @thsottiaux：Plus reset got a bit stuck, but done now. Tomorrow there is another one to celebrate the holidays. Lands by 4pm PST. x.com/i/status/21369…）

  原文即中文。（引用 @thsottiaux 译文：Plus 的重置刚才卡了一下，现在已经完成。明天为了庆祝假期还会有一次重置，太平洋时间下午 4 点前到账。）

- **12-27 13:46** · [原帖](https://x.com/dotey/status/2137062480333390260)
  > 删除能删除 10 个名额。这 10 个名额算的是同时在线的应用，官方文档写明，到了上限，删掉一个不用的就能再发新的。在 AI Studio 里发布的也占同一份名额，下线或删除同样能腾出来。
  >
  > 要删的是单个应用，直接在对话里让 Antigravity 删就行，记得让它把绑定的 .cloud.run 网址一起删掉。如果去 Google Cloud 控制台手动删，网址绑定不会自动清除，得另外删一次。
  >
  > （引用 WEEX AI Labs @WEEXAILabs：这10个名额删掉项目能腾出来吗）

  原文即中文。（补充回复：说明同时在线 10 个名额与 AI Studio 共用，控制台手动删除后需额外清除 `.cloud.run` 网址绑定。）

- **12-27 13:34** · [原帖](https://x.com/dotey/status/2137059469611630721)
  > Google Antigravity 能把 AI 写好的网页应用直接发布上线：最多 10 个免费托管，要 Pro 或 Ultra 订阅
  >
  > 你在 Antigravity 开发好网页应用后，在对话里说一声“发布”，它就给你一个能直接分享的网址。
  >
  > （引用 Varun Mohan @_mohansolo：All Antigravity users can now deploy their apps straight from their remote agents hosted on Google Cloud! Give the gift of an app to your friends and family for the holidays. Will also give some presents to folks who build and share the coolest apps here.）

  原文即中文。（引用 @_mohansolo 译文：所有 Antigravity 用户现在都可以直接从托管在 Google Cloud 上的远程智能体部署应用！假期把应用作为礼物送给亲友吧，我也会给分享最酷应用的朋友送礼物。）

### 小互（@xiaohu）

**作者总结**

- 针对网友要求封号的引用推文，简短幽默回复“哥 我是美国人”。

- **12-27 22:35** · [原帖](https://x.com/xiaohu/status/2137195630674211140)
  > 哥
  > 我是美国人😳
  >
  > （引用 Datou @Datou：@大料 这个号封一下）

  原文即中文。

### Varun Mohan（@_mohansolo）

**作者总结**

- 向大型世界 500 强（F500）企业从业者公开提问：当前采购的企业级软件开发 AI Agent 产品有哪些，以及它们相比在 VM 中直接运行 AGY CLI 并调度多智能体蜂群有何优势。

- **12-28 05:36** · [原帖](https://x.com/_mohansolo/status/2137301538158874675)
  > Honest question for folks working at large F500 companies. 
  >
  > What are all the enterprise AI agent products you are buying for software and how are they better than using a CLI like AGY CLI inside a VM and asking it to work on the task with a swarm of agents?

  真诚请教在大型世界 500 强（F500）公司工作的朋友们。你们在软件开发方面采购的企业级 AI 智能体产品都有哪些？相比在虚拟机里直接运行类似 AGY CLI 的命令行工具，并让它用一群智能体（swarm of agents）协作完成任务，它们好在哪里？

### 向阳乔木（@vista8）

**作者总结**

- 宣布经过一整天开发，Sip 的 iOS、安卓与 iPad 客户端已基本成型，后续打磨并完善 WebDAV 与 iCloud 同步后即可开源。
- 说明 Sip 同步配套了 Safari 与 Chrome 插件，支持 YouTube 与 B 站沉浸式双语翻译、任意文章剪藏以及单词收藏复习（附图 4 张）。
- 为给 Sip 移动端与 iPad 端接入低成本离线朗读，调研后选用 5000 万参数的开源模型 `ASLP-lab/M5-TTS`（支持六种语言及粤语、四川话两种方言），并在评论区附出 GitHub 开源地址卡片。

- **12-28 01:26** · [原帖](https://x.com/vista8/status/2137238796102254694) · [图 4]
  > 奋战整整一天！
  >
  > Sip 的手机版（iOS+安卓）、iPad 客户端开发差不多了。
  >
  > 这两天再打磨下，完善 webdav 和 icloud 同步，就可以开源了。
  >
  > 同时配套了 Safari  和 Chrome 插件，沉浸式 Youtube、B双语翻译，任意文章剪藏、单词收藏复习。
  >
  > 可能 AI 帮开发的最全面的产品了。

  原文即中文。

- **12-27 23:38** · [原帖](https://x.com/vista8/status/2137211455972024346) · [卡片]
  > 开源地址

  原文即中文。（附 GitHub 卡片：`ASLP-lab/M5-TTS` — 轻量级 5000 万参数 TTS 语言模型，链接 https://t.co/YTnFjQQRBp 。）

- **12-27 23:37** · [原帖](https://x.com/vista8/status/2137211393887855058)
  > 为了给 Sip 手机版和 iPad 版加上离线 TTS，这样朗读文章更省钱。
  >
  > 调研对比了很多家，最后选了M5-TTS。
  >
  > 只有5000万参数，支持六种语言和粤语、四川话两种方言，效果相对自然，就是音调有点诡异，但在离线 TTS 中算很不错。
  >
  > 开源地址见评论区

  原文即中文。

### Addy Osmani（@addyosmani）

**作者总结**

- 发布英文长帖详解 AI Agent 协作中的 “shift left”（检查前置）原则，强调用类型、lint 规则、CI 测试乃至 TLA+ 设计验证替代仅写在 `CLAUDE.md` 中的口头请求。
- 提供可复制提示词模板，提醒只有亲眼验证“去掉修复后检查确实会失败”，一道检查才算真正有效。

- **12-27 14:21** · [原帖](https://x.com/addyosmani/status/2137071457217786299) · [长帖全文（HTML）](long/2137071457217786299.html)
  > 详解遇到 AI Agent 错误时如何将检查前置（shift left）到类型/lint/测试/TLA+ 环节，并强调必须验证去掉修复后检查会真实报错。

## 今日静默账号（最近 24 小时无新帖）

- @cognition — 最近 24 小时无新帖
- @devindevelopers — 最近 24 小时无新帖
- @opencode — 最近 24 小时无新帖
- @AnthropicAI — 最近 24 小时无新帖
- @ClaudeDevs — 最近 24 小时无新帖
- @claudeai — 最近 24 小时无新帖
- @GeminiApp — 最近 24 小时无新帖
- @GoogleDeepMind — 最近 24 小时无新帖
- @karpathy — 最近 24 小时无新帖
- @kevinhou22 — 最近 24 小时无新帖
- @alexandr_wang — 最近 24 小时无新帖
- @antigravity — 最近 24 小时无新帖
- @katelyn_lesse — 最近 24 小时无新帖
- @thedankoe — 最近 24 小时无新帖

## 抓取失败

- 无。22 个账号均成功抓取。
