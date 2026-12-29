# X KOL 日报 · 2026-12-29

> 抓取范围：最近 24 小时（12-28 09:03 ~ 12-29 09:03 北京时间） · 覆盖 22 个账号 · 活跃 6 / 静默 16 / 失败 0 · 共 25 条

## 全局总结

最近 24 小时（12-28 09:03 ~ 12-29 09:03 北京时间），22 个关注账号中有 6 个活跃、16 个静默、0 个失败，共收录 25 条推文（含 4 篇长帖，其中 1 篇为 X Article 精编长文）。整体话题围绕年底各家 AI 工具额度密集翻倍与重置、Google Antigravity 移动端设计复盘、AI 视频剪辑工作流路径之争、端侧离线 TTS 实测迭代，以及出口管制新法与 AI 安全隐私检测展开。

- **年底额度重置与限额翻倍**：Varun Mohan（@_mohansolo）宣布在不改变每周刷新时间的前提下为全部 Antigravity 用户再次重置 Gemini 额度（面向 Neon 和 Helium），Google Antigravity（@antigravity）与宝玉（@dotey）转发跟进；OpenCode（@opencode）宣布 OpenCode Go 中 SubQ Savant 1.4 与 1.5 用量上限翻倍；歸藏（@op7418）与宝玉（@dotey）继续追踪 Tibo（@thsottiaux）的 Codex 额度重置动态（含 12 月 29 日清晨最新一次按太平洋时间下午 4 点前的重置）。
- **Google Antigravity 移动端设计幕后**：Google Antigravity（@antigravity）发布 Android 与 iOS 客户端设计回顾视频，介绍 Needs You 过滤、配对机器与远程环境统一切换器、输入框上方单手审批、行内计划评论与代码 diff 以及折叠屏和平板自适应并排布局，并附 Google Play 与 App Store 下载链接。
- **AI 视频剪辑的两条路径碰撞**：向阳乔木（@vista8）体验新发布的桌面端 AI 剪辑工作台 Flova Koda（演示一句话移除《权力的游戏》穿帮星巴克杯子，认为精细化编辑与可控性愈发关键）；宝玉（@dotey）则撰长帖评述影视飓风 Tim 用 MCP 操控 AE/Blender 仍属 GUI 路径依赖，主张由 Agent 直接写代码编排剪辑与动效并自行抽帧检查。
- **离线 TTS 方案升级与 Sip 项目体量披露**：向阳乔木（@vista8）在前一日选型 M5-TTS 后，根据网友建议实测 `neuphonic/neutts-mini-1`（NeuTTS），称生成速度约为 M5 的 10 倍且音质不错（附实测数据截图）；同时透露 Sip 相关代码已达 73 万行，并分享了 Tailscale DNS 冲突规避与 Skydive 远程配置越南 Mac mini 的经验。
- **播客精编长文与摘要工作流**：歸藏（@op7418）与向阳乔木（@vista8）推荐 Next Token 年度复盘视频播客（嘉宾涵盖 AJ、汗青、庄明浩、Tw93 与阴明，后者提到全片由 Astra 6.3 持续模式剪辑）；宝玉（@dotey）发布 Sierra CEO Bret Taylor 69 分钟播客的 X Article 精编长文，并推广 Open Artifacts 插件的播客精华摘要模板（配合 Antigravity + Gemini Neon 将 YouTube 播客转为带截图和信息图的文稿）。
- **提示词实测与 Anthropic 客户端检测关注**：宝玉（@dotey）发布长帖用 Opus 5.6 对照实测 Thariq 防 AI slop 提示词（思考 Token +70%、费用 +36%、耗时 +14%，报告列出更多备选项但产出本身无明显变化，且 133 个备选项中仅约两成出现在动手前思考中）；此外转发野生变量（@WildVariable01）披露的 Claude Desktop 内置 Umber Finch 设备检查模块信息（Windows 离线测试执行 153 次系统查询、生成 136 个字段报告）。
- **出口管制立法动态**：宝玉（@dotey）撰长帖解读特朗普 12 月 27 日宣布既不签署也不否决《2026 年出口管制现代化法案》后的影响，指出法案仍将于 1 月 1 日自动生效，涉及顶级芯片（含 Blackwell 等）强制禁售、荷日盟友设备 150 天跟进期与已装机维修许可，以及海外算力租赁与 AI 模型蒸馏公开名单。

## 账号动态

### OpenCode（@opencode）

**作者总结**

- 宣布 OpenCode Go 中 SubQ Savant 1.4 与 1.5 的用量上限现已翻倍。

- **12-29 05:11** · [原帖](https://x.com/opencode/status/2137657622224634331)
  > SubQ Savant 1.4 and 1.5 usage limits are now doubled in OpenCode Go

  OpenCode Go 中的 SubQ Savant 1.4 和 1.5 用量上限现已翻倍。

### 歸藏(guizang.ai)（@op7418）

**作者总结**

- 推荐 Next Token 年度复盘播客（时长超过 6 小时），邀请多位 AI 垂类代表回顾 2026 年并探讨应对 2027 年的思路。
- 继续跟进 Tibo（@thsottiaux）确认的 Codex 额度再次重置动态。

- **12-28 11:06** · [原帖](https://x.com/op7418/status/2137384620060823777)
  > Next Token 年终播客上线了，这一期足足有 6 个多小时！
  >
  > 我们找来了 AI 领域各个垂类比较有代表性的人物，跟他们聊了一下他们和 AI 的 2026.
  >
  > 如果你觉得去年 AI 的一些东西你看不懂，明年又不知道该怎么办的话，推荐你在元旦放假前这几天听一听
  >
  > 我聊完之后焦虑少了很多
  >
  > （引用 Next Token｜词元之外 @nexttokentv：2026 年马上就要过去了 / 我们邀请好朋友们，AJ 、汗青、庄明浩、汤威、阴明 / 来到北京，来到线下，一起回顾整个 2026 年 / NEXT TOKEN 年度巨制，6 小时的时长，让你一次听够，听到元旦 / 我们 2027 再见👋 ！ https://youtube.com/watch?v=bQD8CGqMg0s…）

  原文即中文。

- **12-28 09:53** · [原帖](https://x.com/op7418/status/2137366336552718404)
  > 🐂🍺 果然又重置了
  >
  > （引用 Tibo @thsottiaux：At 4pm PST today, something was pressed. It takes 10-15 minutes for the world to notice.）

  原文即中文。（引用 @thsottiaux 译文：今天太平洋时间下午 4 点，按下了某个按钮。全世界大概需要 10 到 15 分钟才能察觉到。）

### 宝玉（@dotey）

**作者总结**

- 持续追踪年底额度重置：跟进 Tibo（@thsottiaux）宣布于太平洋时间下午 4 点前再次重置 Codex，并转发 Varun Mohan（@_mohansolo）宣布 Antigravity 重置 Gemini 额度的消息。
- 推广 Open Artifacts 插件的播客精华摘要模板，配合 Antigravity + Gemini Neon 将 YouTube 播客生成带截图与信息图的精华摘要和完整文稿（附 4 张配图），并发布 Sierra CEO Bret Taylor 69 分钟播客的 X Article 精编长文。
- 发布三篇技术与政策长帖：评析为何 Agent 直接写代码剪辑视频优于用 MCP 操控 AE/Blender；用 Opus 5.6 对照实测 Thariq 防 AI slop 提示词（思考 Token +70%、费用 +36%、耗时 +14%）；解读《2026 年出口管制现代化法案》自动生效后的芯片、设备与 AI 蒸馏条款。
- 转发野生变量（@WildVariable01）关于 Claude Desktop 内置设备检查模块 Umber Finch（153 次系统查询、136 字段报告）的帖子，认为可能是 Anthropic 封号精准的原因之一。

- **12-29 08:47** · [原帖](https://x.com/dotey/status/2137712075468353798)
  > 这 Codex 重置也不预告一下，那明天还重置吗？
  >
  > （引用 Tibo @thsottiaux：We thought about shipping some spyware, but instead we're going to stick to the script and ship a reset by 4pm PST. Enjoy.）

  原文即中文。（引用 @thsottiaux 译文：我们本来考虑过发点间谍软件，不过还是决定按原剧本走，在太平洋时间下午 4 点前发一次重置。请享用。）

- **12-29 06:58** · [原帖](https://x.com/dotey/status/2137684698880966895) · [图 4]
  > 如果你 Token 用不完的话，可以用它把播客视频转成文字稿
  >
  > （引用 宝玉 @dotey：如果你更喜欢看文字版的播客视频摘要，可以试试用 Open Artifacts 的播客精华摘要模板，安装 Open Artifacts 插件后，输入下面的提示词，把占位符的内容替换为 YouTube URL 就可以，配合 Antigravity + Gemini Neon 效果最佳。默认会生成一份精华摘要和一份精华文稿，前者是总结，后者是完整全文。）

  原文即中文。

- **12-29 06:56** · [原帖](https://x.com/dotey/status/2137684072419696924) · [图 4]
  > 如果你更喜欢看文字版的播客视频摘要，可以试试用 Open Artifacts 的播客精华摘要模板，安装 Open Artifacts 插件后，输入下面的提示词，把占位符的内容替换为 YouTube URL 就可以，配合 Antigravity + Gemini Neon 效果最佳。
  >
  > 默认会生成一份精华摘要和一份精华文稿，前者是总结，后者是完整全文。
  >
  > 会自动对视频内容截图放在正文中，尤其是 Slides，基本都会抓下来，还可以配合着画一些信息图。
  >
  > 参考提示词：
  > /open-artifacts podcast-digest@open-artifacts 【Video URL, subtitle or transcript】 Output language: Simplified Chinese
  >
  > Open Artifacts 插件：
  > https://github.com/openartifactsai/open-artifacts…
  > 示例文档：
  > https://openartifacts.net/a/uj2w7yixx8j8oax53vf4#c0f1beb6-5acb…

  原文即中文。

- **12-29 05:34** · [原帖](https://x.com/dotey/status/2137663394484515049)
  > Antigravity 重置了，这次没用完有点亏😄
  >
  > （引用 Varun Mohan @_mohansolo：Resetting Gemini quota again for all Antigravity users without changing weekly refresh time! Want to give you all one final push with Neon and Helium for the end of the year! Once again, very thankful to all our users for building with us and trusting us 🙂）

  原文即中文。（引用 @_mohansolo 译文：再次为所有 Antigravity 用户重置 Gemini 额度，且不改变每周刷新时间！希望在年底用 Neon 和 Helium 给各位最后推一把！再次非常感谢所有与我们一同构建并信任我们的用户。）

- **12-29 02:33** · [原帖](https://x.com/dotey/status/2137618016510570693) · [长帖全文（HTML）](long/2137618016510570693.html)
  > 评析影视飓风 Tim 用 MCP 操控 AE/Blender 仍属围绕 GUI 工程的路径依赖，主张由 Agent 直接写代码编排视频剪辑与动效并自行抽帧检查。

- **12-28 15:23** · [原帖](https://x.com/dotey/status/2137449297092243533) · [长帖全文（HTML）](long/2137449297092243533.html)
  > X Article 精编长文：整理 David Senra 对话 Sierra CEO、OpenAI 董事会主席 Bret Taylor 的 69 分钟播客，探讨 AI 数字前门、百年电话网数字化、护城河回归品牌信任与技术扩散摩擦。

- **12-28 14:36** · [原帖](https://x.com/dotey/status/2137437601707487394) · [长帖全文（HTML）](long/2137437601707487394.html)
  > 用 Opus 5.6 对照实测 Thariq 防 AI slop 提示词：思考 Token 平均 +70%、费用 +36%、耗时 +14%，报告列出更多备选项但产出本身变化不明显，且仅约两成备选项出现于动手前的思考摘要。

- **12-28 13:47** · [原帖](https://x.com/dotey/status/2137425104686489671)
  > 这可能就是 Anthropic 封号能那么准的原因之一
  >
  > （引用 野生变量 @WildVariable01：去他妈的，Anthropic ！！！ / Claude Desktop 内置了一个名为 Umber Finch 的设备检查模块。 在 Windows 版离线测试中，该模块执行了 153 次系统查询，生成了包含 136 个字段的报告。 / 以下是目前公开披露的具体采集和检查项目。 / 一、地理位置与语言 / 1. 系统语言 2. 系统国家及地区设置 3. 系统时区）

  原文即中文。

- **12-28 11:13** · [原帖](https://x.com/dotey/status/2137386314773266721) · [长帖全文（HTML）](long/2137386314773266721.html)
  > 解读特朗普宣布不签也不否决《2026 年出口管制现代化法案》后的走向：法案仍将于 1 月 1 日自动生效，涵盖顶级芯片禁售、荷日盟友设备 150 天跟进期与已装机维修许可，以及海外算力租赁与 AI 蒸馏名单条款。

### Varun Mohan（@_mohansolo）

**作者总结**

- 宣布在不改变每周刷新时间的前提下，为所有 Antigravity 用户再次重置 Gemini 额度，助力年底使用 Neon 和 Helium 进行开发。

- **12-29 05:11** · [原帖](https://x.com/_mohansolo/status/2137657618319728735)
  > Resetting Gemini quota again for all Antigravity users without changing weekly refresh time!
  >
  > Want to give you all one final push with Neon and Helium for the end of the year!
  >
  > Once again, very thankful to all our users for building with us and trusting us 🙂

  再次为所有 Antigravity 用户重置 Gemini 额度，且不改变每周刷新时间！希望在年底用 Neon 和 Helium 给各位最后推一把！再次非常感谢所有与我们一同构建并信任我们的用户。

### Google Antigravity（@antigravity）

**作者总结**

- 转发 Varun Mohan（@_mohansolo）的 Gemini 额度重置公告，并向用户征集正在构建的项目。
- 发布 Google Antigravity 移动端（Android 与 iOS）设计回顾视频，展示 Needs You 过滤、配对设备切换、单手审批、行内评论/diff 及折叠屏与平板自适应布局，并在跟帖附 Google Play 和 App Store 下载链接。

- **12-29 05:16** · [原帖](https://x.com/antigravity/status/2137659072765911178)
  > Share what you are building below!
  >
  > （引用 Varun Mohan @_mohansolo：Resetting Gemini quota again for all Antigravity users without changing weekly refresh time! Want to give you all one final push with Neon and Helium for the end of the year! Once again, very thankful to all our users for building with us and trusting us 🙂）

  在下方分享你正在构建的项目！（引用 @_mohansolo 译文：再次为所有 Antigravity 用户重置 Gemini 额度，且不改变每周刷新时间！希望在年底用 Neon 和 Helium 给各位最后推一把！再次非常感谢所有与我们一同构建并信任我们的用户。）

- **12-28 09:14** · [原帖](https://x.com/antigravity/status/2137356593087877282)
  > Download on Google Play:
  > https://play.google.com/store/apps/details?id=com.google.android.apps.antigravity…
  > Download on the App Store:
  > https://apps.apple.com/app/id6825611661…

  Google Play 下载地址与 App Store 下载地址（接上一条移动端设计幕后视频的跟帖链接）。

- **12-28 09:14** · [原帖](https://x.com/antigravity/status/2137356588222460088) · [视频]
  > Go behind the scenes on how we designed the Google Antigravity mobile app for Android and iOS.
  >
  > When agents take on longer tasks, you shouldn't have to stay tied to your desk just to unblock a run or review progress. This video walks through how we built a quiet Home view with a Needs You filter, one switcher for paired machines and remote environments, one-handed approvals above the composer, inline plan comments and code diffs, and adaptive side-by-side layouts for foldables and tablets.

  带你了解我们设计 Google Antigravity 的 Android 与 iOS 移动应用背后的故事。当智能体承担耗时更长的任务时，你不应该仅仅为了解除运行阻塞或查看进度就被拴在办公桌前。本视频介绍了我们如何打造带有 Needs You 过滤器的简洁主页视图、统一管理配对设备与远程环境的切换器、位于输入框上方的单手审批操作、行内计划评论与代码 diff，以及面向折叠屏和平板电脑的自适应并排布局。（视频 poster：`https://pbs.twimg.com/amplify_video_thumb/2137356434450841600/img/vJ5327IeZg76E1ow.jpg`）

### 向阳乔木（@vista8）

**作者总结**

- 实测开源离线语音合成模型 `neuphonic/neutts-mini-1`（NeuTTS），称生成速度约为前一天所选 M5 的 10 倍且音质不差，并在跟帖发出实测数据截图（提示需登录 Hugging Face 同意授权下载权重）。
- 披露 Sip 相关代码量已达 73 万行，并分享两个工程运维经验：让 Tailscale 自带 DNS 仅负责内网设备解析以避免干扰 AI 工具网络访问，以及借助 Skydive 配合 UU 远程配置放在越南的 Mac mini。
- 两次点评桌面端 AI 剪辑工具 Flova Koda（包括一句话去掉《权力的游戏》中穿帮星巴克杯子的视频演示），认为 AI 视频下半场将更看重精细化编辑与可控性。
- 推荐 NextToken 年底复盘视频播客（称全片剪辑由 Astra 6.3 持续模式完成），并调侃社区里“百倍提示词”流行现象。

- **12-28 23:29** · [原帖](https://x.com/vista8/status/2137571623075229972) · [图 1]
  > 实测数据如下

  原文即中文。（接上一条 NeuTTS 实测帖子，附 1 张实测数据截图。）

- **12-28 23:27** · [原帖](https://x.com/vista8/status/2137571187857469549)
  > 实测了一下，太牛逼了，这个离线语音合成模型 NeuTTS。
  >
  > NeuTTS 的生成速度约为 M5 的 10 倍！
  >
  > 合成的音质也不差，果然 X 上多交流是王道。
  >
  > 开源地址如下，不过HF登录同意授权才能用权重。
  >
  > https://huggingface.co/neuphonic/neutts-mini-1…
  >
  > （引用 wilkinson @wilkinsonylx6：我用NeuTTS做了听书软件，iPhone都能跑，效果很不错。）

  原文即中文。

- **12-28 21:09** · [原帖](https://x.com/vista8/status/2137536428158644665) · [图 2]
  > 笑死了，全是百倍提示词，土豆姐传教太成功了。

  原文即中文。

- **12-28 21:01** · [原帖](https://x.com/vista8/status/2137534481690993146) · [视频] · [图 1]
  > 《权力的游戏》著名穿帮场景，龙妈桌前摆了一杯星巴克，哈哈哈！
  >
  > Flova Koda 拿这个梗做演示，一句话去掉视频中的杯子，效果相当不赖！
  >
  > 做视频后期都知道，从图片里擦掉一个杯子很简单。
  >
  > 但从一段运动的视频里擦掉，就涉及遮罩追踪、逐帧修复、背景重建，还要保证前后帧的光影和画面连贯性。
  >
  > 得益于 AI 技术进步，现在一句话就能让 Agent 把桌上的咖啡杯去掉。
  >
  > Flova Koda 本身还是一个带多轨时间轴的 AI 剪辑工作台，支持局部精修、AE 动效复刻、智能剪辑和特效加工。
  >
  > 感觉 AI 视频的下半场，精细化编辑和可控性会越来越重要
  >
  > https://koda.flova.ai
  > #FlovaKoda

  原文即中文。（视频 poster：`https://pbs.twimg.com/amplify_video_thumb/2137531547507208193/img/ZLJn_jjWvmBsb_Q-.jpg`）

- **12-28 21:00** · [原帖](https://x.com/vista8/status/2137534224928538933) · [图 1]
  > Tailscale 自带的 DNS 有可能会影响你的其他 AI 工具的网络访问。
  >
  > 让它只负责内网设备的 DNS 解析，其他交给专业魔法工具。

  原文即中文。

- **12-28 19:20** · [原帖](https://x.com/vista8/status/2137508900656353371) · [图 1]
  > 没想到啊，sip 相关代码已经 73 万行了。

  原文即中文。

- **12-28 19:14** · [原帖](https://x.com/vista8/status/2137507497409991022)
  > skydive的妙用，帮我uu远程配置了一台看不懂文字的放在越南的 mac mini
  >
  > 双端安装配置好orca和tailscale
  >
  > 终端访问claude，真TMD的难。
  >
  > 不过，skydive确实是最佳IT辅助工具

  原文即中文。

- **12-28 13:30** · [原帖](https://x.com/vista8/status/2137420908801425463) · [视频]
  > AI 时代需要新的 AI 剪辑工具，剪映的竞争对手越来越多了啊。
  >
  > Flova 这个功能演示有点意思。
  >
  > （引用 FlovaAI @Flovaai：Day 1 🚀 Flova Koda for Desktop is here! A professional AI editing workspace. Pro-level post-production made effortless. Exclusive Launch Offers - Flova Opus 5.6 & Flova 6.3 Astra at up to 90% off official API rates - Members get 100% credits back for up to 365 days Follow +）

  原文即中文。（引用 @Flovaai 译文：首日发布，桌面端 Flova Koda 来了！专业 AI 剪辑工作台，轻松实现专业级后期制作。首发专属优惠：Flova Opus 5.6 与 Flova 6.3 Astra 最高较官方 API 价格立减 90%；会员最长 365 天享 100% 积分返还。视频 poster：`https://pbs.twimg.com/amplify_video_thumb/2137384243286384640/img/cXqkN_BCpg3AF-JP.jpg`）

- **12-28 11:28** · [原帖](https://x.com/vista8/status/2137390203027562704)
  > NextToken 年底复盘来了，长达 5 个多小时，信息密度超高，推荐先收藏再看。
  >
  > 邀请了多位重磅嘉宾一起聊：
  >
  > 1. WaytoAGI 主理人AJ @AAAAAAAJtoy
  > 2. 第一个有身份证的数字人 Yuri 创造者汗青 @hq4ai
  > 3. 著名投资人、播客屠龙之术主理人庄明浩 @wuqingsubstack
  > 4. 最受 X 网友爱戴的独立开发者Tw93 @HiTw93
  > 5. 稀土掘金社区创始人、VibeCafé 发起人 @kalasoo
  >
  > 整个视频播客剪辑全部由 Astra 6.3 持续模式完成，B-roll内容丰富。
  >
  > 邀请朋友来北京聊天吃海底捞实在太开心了！
  >
  > 下一期要等到明年了。
  >
  > （引用 Next Token｜词元之外 @nexttokentv：2026 年马上就要过去了 / 我们邀请好朋友们，AJ 、汗青、庄明浩、汤威、阴明 / 来到北京，来到线下，一起回顾整个 2026 年 / NEXT TOKEN 年度巨制，6 小时的时长，让你一次听够，听到元旦 / 我们 2027 再见👋 ！ https://youtube.com/watch?v=bQD8CGqMg0s…）

  原文即中文。

## 今日静默账号（最近 24 小时无新帖）

- @cognition — 最近 24 小时无新帖
- @devindevelopers — 最近 24 小时无新帖
- @CommandCodeAI — 最近 24 小时无新帖
- @AnthropicAI — 最近 24 小时无新帖
- @ClaudeDevs — 最近 24 小时无新帖
- @claudeai — 最近 24 小时无新帖
- @GeminiApp — 最近 24 小时无新帖
- @GoogleDeepMind — 最近 24 小时无新帖
- @Muse — 最近 24 小时无新帖
- @xiaohu — 最近 24 小时无新帖
- @karpathy — 最近 24 小时无新帖
- @kevinhou22 — 最近 24 小时无新帖
- @alexandr_wang — 最近 24 小时无新帖
- @addyosmani — 最近 24 小时无新帖
- @katelyn_lesse — 最近 24 小时无新帖
- @thedankoe — 最近 24 小时无新帖

## 抓取失败

- 无。22 个账号均成功抓取。
