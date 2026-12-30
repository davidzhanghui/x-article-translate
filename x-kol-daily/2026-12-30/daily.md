# X KOL 日报 · 2026-12-30

> 抓取范围：最近 24 小时（12-29 09:02 ~ 12-30 09:02 北京时间） · 覆盖 22 个账号 · 活跃 10 / 静默 12 / 失败 0 · 共 33 条

## 全局总结

最近 24 小时（12-29 09:02 ~ 12-30 09:02 北京时间），22 个关注账号中有 10 个活跃、12 个静默、0 个失败，共收录 33 条推文（含 6 篇长帖，其中 1 篇为 X Article 播客精编全文）。本轮动态围绕 Anthropic 与 Google 两起安全/信任事件回应、Alexandr Wang 就私密言论致歉、Google Antigravity 跨端四项更新、端侧超轻量 TTS 与本地模型热潮，以及 AI 视频剪辑实测、启发式学习与新模型上线展开。

- **安全、隐私与信任危机集中回应**：Addy Osmani（@addyosmani）就 Claude Desktop 反欺诈系统指纹检查代码范围过宽且缺乏透明度公开致歉，确认测试已对所有人关闭并公布支持文档；宝玉（@dotey）披露谷歌于 12 月 29 日公告 12 月 24–25 日有攻击者利用员工凭证漏洞从云端测试环境拷走 Gemini 4 Hydrogen 与 Gemini 4 Carbon 代码副本（公告与 8-K 均未说明权重是否泄露）；Alexandr Wang（@alexandr_wang）发表长帖就夏季私密创始人活动上的不当措辞致歉，同时称《纽约时报》节选断章取义并重申 Meta 聚焦风险缓解与 Muse 等产品赋能个体。
- **Google Antigravity 与年底额度重置后续**：Google Antigravity（@antigravity）通过 5 条串推发布四项更新——桌面端新增增强版文件查看器、网页端上线远程对话分叉（Fork in New Sandbox）、网页端支持交互式 MCP 应用以及桌面与网页端插件同步（含 hooks 插件激活前本地审核）；歸藏（@op7418）则分享 AntiGravity 与 Codex 重置后的遭遇——因未及时点击 Computer Use 授权，任务整晚未运行。
- **新模型与工具密集接入**：Command Code（@CommandCodeAI）接连宣布 Kimi K3.2 Flash 与 SubQ Snap 1.3 决策模型上线，并发布 Crux Alpha 配合 `/design` 与 `Three.js` 的演示视频；Google Gemini（@GeminiApp）介绍通过 “Images” 标签或 “+” 菜单中的 “Create images” 无需复杂提示词即可变换照片风格；Muse（@Muse）宣布 Muse Voice 登陆 Apple CarPlay。
- **端侧轻量模型与开发效率优化**：向阳乔木（@vista8）将不到 100MB 的离线语音模型 NeuTTS 与 Rust/Wasm 模型 Pokka Mini 整合进 Sip，又关注到仅 5.1MB 的开源商用端侧中文 TTS `mili-tts` 并计划测试内置；同时介绍 Sip 用 Shift 键按段翻译的交互，并称苹果电脑开发加装 `sccache` 后 Worktree 编译耗时从 10 分钟降至不到 4 秒，开发体验仍首选 Gemini Neon 或 Opus 5.6（认为 Astra 6.3 偏慢且常误解意图）。
- **AI 视频剪辑工作台实测**：小互（@xiaohu）发布 5 条串推实测桌面端 Flova Koda，展示可视化时间线、点选改字与画框标注的局部重渲、15 条无关素材自动混剪预告片，以及支持单平台积分和直连自带 Opus 5.6 / Claude Code / Codex / OpenCode 订阅额度的工作流。
- **启发式学习与长文研究**：宝玉（@dotey）连发 3 条串推推介翁家翌（@Trinkle23897）提出的“启发式学习（Heuristic Learning）”——通过大模型持续演化并固化代码替代部分神经网络任务（援引 5KB 代码解 JEPA、2000 行 C++ 围棋胜率 75%、365 字节 Python 解宇树转笔等案例），同时发布长篇 X Article 精编 David Senra 专访 Bending Spoons 联合创始人 Luca Ferrari 的实录（Evernote 从 350 人精简至 20 人、年营收增至 1–2 亿美元）。
- **开源 Agent 编排与跨界动态**：宝玉（@dotey）转发开源项目 Paseo 创始人动态，称自己在 BaoCut 中加入多 Agent 支持时借鉴了 Paseo 架构，此外点评 Dify 涉职场歧视诉讼及“GPT-6.3 Astra 找到 MH370”应仅属模拟；小互（@xiaohu）转发 SpaceX 申请月球与地月卫星网络 Lunarlink 的 FCC 文件，并演示小互形象迁移进 TRAE 赠送的 ESP32 硬件。

## 账号动态

### Command Code（@CommandCodeAI）

**作者总结**

- 宣布 Kimi K3.2 Flash 与 SubQ Snap 1.3 决策模型先后在 Command Code 上线。
- 发布使用 Crux Alpha 配合 `/design` 与 `Three.js` 的实测演示视频，并提示仍可免费试用数天。

- **12-30 09:00** · [原帖](https://x.com/CommandCodeAI/status/2138077618645954987) · [视频]
  > Tested Crux Alpha with /𝚍𝚎𝚜𝚒𝚐𝚗 and 𝚃𝚑𝚛𝚎𝚎.𝚓𝚜 (still free for a few more days).

  用 `/design` 和 `Three.js` 测试了 Crux Alpha（目前还可免费使用几天）。视频 poster：`https://pbs.twimg.com/amplify_video_thumb/2137990566994661376/img/4t9qyoQz5geu-Tdf.jpg`

- **12-30 02:39** · [原帖](https://x.com/CommandCodeAI/status/2137981943363121411)
  > SubQ Snap 1.3 decision model is now available in Command Code.

  SubQ Snap 1.3 决策模型现已在 Command Code 上线。

- **12-29 11:20** · [原帖](https://x.com/CommandCodeAI/status/2137750664642244988)
  > Kimi K3.2 Flash is live in Command Code.

  Kimi K3.2 Flash 已在 Command Code 上线。

### Google Gemini（@GeminiApp）

**作者总结**

- 演示在 Gemini 的 “Images” 标签或 “+” 菜单中的 “Create images” 功能，无需复杂提示词即可为照片套用全新美学风格。

- **12-29 10:05** · [原帖](https://x.com/GeminiApp/status/2137731721760227552) · [视频] · [卡片]
  > Select the “Images” tab or “Create images” in the “+” menu in Gemini to apply a whole new aesthetic to your photos without complex prompting.

  在 Gemini 中选择 “Images” 标签页或 “+” 菜单里的 “Create images”，无需复杂提示词即可为照片换上全新的美学风格。视频 poster：`https://pbs.twimg.com/media/Haq_ODHaoAAunAG.jpg`

### Muse（@Muse）

**作者总结**

- 宣布 Muse Voice 现已登陆 Apple CarPlay。

- **12-30 01:34** · [原帖](https://x.com/Muse/status/2137965537661682158) · [图 1]
  > you don’t just give anyone the aux.
  >
  > bring Muse Voice along for the ride. now on Apple CarPlay.

  音频线的控制权可不会随便交给别人。带上 Muse Voice 一起上路吧，现已登陆 Apple CarPlay。

### 歸藏(guizang.ai)（@op7418）

**作者总结**

- 感慨 AntiGravity 与 Codex 双双额度重置，但因夜间布置任务后未点击 Codex 的 Computer Use 授权弹窗，导致早上醒来任务完全未执行。

- **12-29 10:16** · [原帖](https://x.com/op7418/status/2137734497718428013) · [图 1]
  > AntiGravity 和 Codex 都重置了，这几天可太爽了！
  >
  > 但是倒霉的是，昨天晚上布置任务之后，Codex 需要一个 Computer Use 的授权，我没点。早上起来一看，啥都没跑

  原文即中文。

### 宝玉（@dotey）

**作者总结**

- 关注翁家翌（@Trinkle23897）提出的“启发式学习”，发表长帖与后续串推解读如何用大模型演化代码替代部分神经网络任务及三项局限。
- 发布 X Article 长文精编 David Senra 专访 Bending Spoons 联合创始人 Luca Ferrari 的实录（Evernote 从 350 人精简至约 20 人，核心团队人均年营收超 400 万美元）。
- 披露谷歌公告于 12 月 24–25 日发生云端测试环境员工凭证漏洞失窃事件，涉及 Gemini 4 Hydrogen 与 Gemini 4 Carbon 代码副本，但公告和 8-K 均未说明权重是否泄露。
- 转发 Paseo（29k+ stars、1,200+ plugins、约 38k 并发 daemon）并称 BaoCut 多 Agent 设计曾借鉴其架构；另评论 Dify 诉讼、“GPT-6.3 Astra 找到 MH370”仅为模拟，并称赞 Yann LeCun 敢于公开认错。

- **12-30 07:29** · [原帖](https://x.com/dotey/status/2138054766072910128)
  > 用代码击败神经网络
  >
  > （引用 Jiayi Weng @Trinkle23897：No neural nets. No gradient descent. Just code.
  > On ImageNet, heuristic classifier beats AlexNet by 10 percentage points.
  > At Go, the LLM itself won 19% of its games against Pachi. The 2000 lines of C++ it wrote won 75%.
  > My bet is that the first AGI will be a neural net. And it’ll）

  原文即中文。（引用 @Trinkle23897 译文：没有神经网络，没有梯度下降，只有代码。在 ImageNet 上，启发式分类器比 AlexNet 高出 10 个百分点。在围棋上，LLM 本身对阵 Pachi 胜率为 19%，它写出的 2000 行 C++ 代码胜率为 75%。我的判断是，第一个 AGI 会是神经网络，而且它会……）

- **12-30 07:28** · [原帖](https://x.com/dotey/status/2138054552997798119) · [长帖全文（HTML）](long/2138054552997798119.html)
  > 推荐关注翁家翌（@Trinkle23897）并结合 3 条串推解读“启发式学习（Heuristic Learning）”：让大模型持续演化代码以替代部分神经网络任务，列举 5KB 解 JEPA、2000 行 C++ 下围棋与 365 字节 Python 解宇树转笔等案例及其三项局限。

- **12-30 06:19** · [原帖](https://x.com/dotey/status/2138037118332977420)
  > Dify 怎么还搞这种事 😲
  >
  > （引用 Vince He @iarrp：本月，我委托 Valerian Law 律师事务所，向加州圣马特奥县高等法院提起诉讼，以捍卫自己同工同酬的权利，并坚决反对职场歧视与报复。
  >
  > 我相信，每一位劳动者，
  >
  > 都不应因自己的出身、种族、国籍或肤色而获得更低的薪酬；
  >
  > 都不应因争取平等对待而失去工作与生计；）

  原文即中文。

- **12-30 03:25** · [原帖](https://x.com/dotey/status/2137993430240219217)
  > 谷歌 12 月 29 日披露，有人在 12 月 24 日和 25 日利用员工凭证漏洞，闯进它的云端测试环境，拷走了 Gemini 4 Hydrogen 和 Gemini 4 Carbon 的代码副本。
  >
  > 吃瓜群众最关心的是模型权重有没有泄露。谷歌博客和母公司 Alphabet 交给美国证监会的 8-K 文件，通篇只写“代码副本”，没提“权重”两个字，既没说丢了，也没说没丢。
  >
  > 至于怎么丢的，谷歌只说：攻击者利用了一个“涉及员工凭证的漏洞”，进入一个独立的云端测试环境，把代码拷了出去。
  >
  > 谷歌公告：
  > https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/
  > Alphabet 8-K：
  > https://sec.gov/Archives/edgar/data/1652044/000165204426000091/goog-20261224.htm

  原文即中文。

- **12-30 00:27** · [原帖](https://x.com/dotey/status/2137948729605075168)
  > Paseo 做的相当好，从中学习到很多，我最早在 BaoCut 中加入多 Agent 支持，直接使用系统本地 Agent 就是借鉴的 Paseo，少走了很多弯路。
  >
  > Paseo 的架构相对轻量简洁，设计合理，没有太多乱七八糟的东西，很适合二次开发或者使用它的内核做你自己的 Agent 编排 App。
  >
  > https://github.com/getpaseo/paseo
  >
  > （引用 mo @moboudra：i started building Paseo in September 2025 as a small phone app to talk to my agents on walks
  >
  > a year later it's at 29k+ GitHub stars, 1,200+ plugins and ~38k concurrent daemons on the opt-in relay
  >
  > i'm genuinely proud of how far it's come, and very thankful to all contributors）

  原文即中文。（引用 @moboudra 译文：我于 2025 年 9 月开始做 Paseo，最初只是个散步时用来跟智能体对话的小手机应用。一年后，它已拥有 29k+ GitHub star、1,200+ 插件，以及在可选中继上约 38k 个并发守护进程。我真心为它走到今天感到自豪，也非常感谢所有贡献者。）

- **12-29 15:30** · [原帖](https://x.com/dotey/status/2137813452408414581) · [图 1]
  > 号称 GPT-6.3 Astra 找到 MH370 应该只是模拟了下，并不是真找到了，希望真的能通过 AI 找到吧🙏

  原文即中文。

- **12-29 14:54** · [原帖](https://x.com/dotey/status/2137804473707757581) · [长帖全文（HTML）](long/2137804473707757581.html)
  > X Article 播客精编全本实录：David Senra 对话 Bending Spoons 联合创始人兼 CEO Luca Ferrari，拆解这家累计收购超 50 项业务、营业利润率 54%–55% 的公司如何靠自研操作系统、人才科学、取消职级奖金及 AI 工具把 Evernote 从 350 人精简至约 20 人。

- **12-29 11:20** · [原帖](https://x.com/dotey/status/2137750470873510194)
  > Yann LeCun 这样挺好的，经常在 X 上和大家互动，有错也认 👍
  >
  > （引用 Yann LeCun @ylecun：For people who said that I claimed to never be wrong, here are a few examples where I was wrong:
  > 1. until about 2005, I though unsupervised (or self-supervised) learning was too ill-defined to be useful. I was wrong, and completely changed my mind about this, in part because）

  原文即中文。（引用 @ylecun 译文：对于那些说我自称从未犯错的人，这里举几个我判断错的例子：1. 直到大约 2005 年，我都认为无监督（或自监督）学习定义过于模糊而难以发挥作用。我错了，后来完全改变了看法，部分原因在于……）

### 小互（@xiaohu）

**作者总结**

- 发布 5 条串推实测 AI 视频剪辑工具 Flova Koda，展示可视化时间线、点选改字与画框局部重渲、15 条素材自动混剪预告片及生态订阅接入。
- 转发 @poteto 分享的 3 个项目 skills（`/design-principles`、`/project-goals`、`/empirical-research`），称不担心 token 时能做很多突破。
- 转发 SpaceX 向 FCC 提交 Lunarlink 申请的消息（月球轨道 288 颗与地月空间 317 颗卫星，及月球电磁弹射器等设想），并展示把小互放进 TRAE 赠送的 ESP32 硬件。

- **12-29 22:57** · [原帖](https://x.com/xiaohu/status/2137925902281609267)
  > 前提是
  > 无限 token
  >
  > 这几天我已经发现这种情况了
  > 只要你不担心 token，你就会干出很多奇迹
  >
  > （引用 lauren @poteto：i've been enjoying using these 3 skills in my new project
  >
  > - /design-principles: durable principles that you use to make decisions
  > - /project-goals: how do you measure success of the overall project and its subsystems?
  > - /empirical-research: research new asks and ideas against）

  原文即中文。（引用 @poteto 译文：我在新项目里很喜欢用这三个 skills：`/design-principles` 用于决策的长期原则；`/project-goals` 衡量整体项目与子系统成功的标准；`/empirical-research` 对照既有实践调研新需求与新想法……）

- **12-29 20:21** · [原帖](https://x.com/xiaohu/status/2137886766959145238)
  > SpaceX 已向美国联邦通信委员会（FCC）提交
  > 拟在月球轨道部署 288 颗卫星
  > 在地月空间部署 317 颗卫星
  >
  > 用于地月之间的通信
  >
  > 他们甚至还申请了月球电磁弹射器和前往其他恒星的航天器...
  >
  > （引用 Lunar Citizen @LunarCitizens：BREAKING: SpaceX has filed an FCC application for Lunarlink, a proposed network of 288 satellites in lunar orbit and 317 in cislunar space.
  >
  > They even put lunar mass drivers and spacecraft bound for other stars in the opening paragraph of an FCC application
  >
  > The opening）

  原文即中文。（引用 @LunarCitizens 译文：突发：SpaceX 已就 Lunarlink 提交 FCC 申请，拟在月球轨道部署 288 颗卫星、在地月空间部署 317 颗卫星。他们甚至把月球质量投射器和飞往其他恒星的航天器写进了申请书开头段落。）

- **12-29 20:12** · [原帖](https://x.com/xiaohu/status/2137884407843430489) · [视频]
  > 小互从我的笔记本跳到
  > TRAE 送给我的一个 ESP32 硬件里😏

  原文即中文。视频 poster：`https://pbs.twimg.com/amplify_video_thumb/2137884386473410560/img/ELhvM1xZyw2mfuaA.jpg`

- **12-29 16:56** · [原帖](https://x.com/xiaohu/status/2137835225745121495) · [视频]
  > 所见即所得修改：
  >
  > 改字直接点选修改，画面当场变动；两段内容互换说一句就行；画面有瑕疵可以直接在屏幕上画框标注，指哪改哪

  原文即中文。（为 Flova Koda 5 条实测串推第 2 条，全文见上方长帖。）视频 poster：`https://pbs.twimg.com/amplify_video_thumb/2137828689656315904/img/zOD4hOVb8rfC4VB6.jpg`

- **12-29 16:56** · [原帖](https://x.com/xiaohu/status/2137835220246351882) · [长帖全文（HTML）](long/2137835220246351882.html)
  > 5 条串推实测桌面端 AI 视频剪辑工具 Flova Koda：可视化时间线、点选改字与画框局部重渲、15 条无关素材自动混剪预告片，并支持接入自带 Opus 5.6 / Claude Code / Codex / OpenCode 订阅额度。

- **12-29 10:47** · [原帖](https://x.com/xiaohu/status/2137742377905487955)
  > holy shit
  >
  > （引用 vogel @ryanvogel：break it on down  x.com/ryanvogel/stat…）

  真厉害。（引用 @ryanvogel 译文：拆解一下 / 放慢分解一下。）

### Alexandr Wang（@alexandr_wang）

**作者总结**

- 就此前在夏季小型私密创始人活动上的不当言论公开致歉，承认责任在自己并指责《纽约时报》节选断章取义。
- 强调 Meta 认真对待 AI 风险并相信风险可被缓解，同时继续看好 Muse 等产品在个人赋能方面的积极作用。

- **12-30 06:36** · [原帖](https://x.com/alexandr_wang/status/2138041488231879045) · [长帖全文（HTML）](long/2138041488231879045.html)
  > 就夏季私密活动言论致歉并回应《纽约时报》报道，称节选断章取义，强调 Meta 聚焦缓解 AI 风险及通过 Muse 等产品赋能用户。

### Google Antigravity（@antigravity）

**作者总结**

- 以 5 条串推发布网页端与桌面端四项更新：桌面端上线增强版文件查看器、网页端上线远程对话分叉（Fork in New Sandbox）、网页端支持交互式 MCP 应用，以及桌面端与网页端插件双向同步。
- 四项功能均面向个人 Google 账号开放，其中增强版文件查看器同时面向 Workspace 与 Enterprise 套餐推出；含 hooks 的同步插件在桌面端激活前会暂停供本地审核。

- **12-30 04:14** · [原帖](https://x.com/antigravity/status/2138005702023004354) · [视频]
  > 1/ Enhanced File Viewer in the Antigravity app: Rich side-panel previews from remote agents on the web (HTML, charts, tables, Markdown, notebooks, images/SVGs) are now on desktop too.

  1/ Antigravity 应用内置增强版文件查看器：此前网页端远程智能体支持的富媒体侧栏预览（HTML、图表、表格、Markdown、笔记本、图片/SVG），现在在桌面端同样可用。（完整 5 条更新串推见上方长帖。）视频 poster：`https://pbs.twimg.com/amplify_video_thumb/2138005678828441601/img/zYXfW1PQQ-KeHbKQ.jpg`

- **12-30 04:14** · [原帖](https://x.com/antigravity/status/2138005673271075090) · [长帖全文（HTML）](long/2138005673271075090.html)
  > 5 条串推发布 Antigravity 网页端与桌面端四项更新：桌面增强版文件查看器、网页远程对话分叉、交互式 MCP 应用及跨端插件同步。

### 向阳乔木（@vista8）

**作者总结**

- 持续推进 Sip 的端侧本地模型能力：已整合不到 100MB 的离线语音模型 NeuTTS 与 Rust/Wasm 模型 Pokka Mini，又关注到仅 5.1MB 的开源商用中文端侧 TTS `mili-tts` 并计划测试内置；同时演示 Shift 键按段翻译、记生词与 YouTube 双语字幕。
- 分享苹果电脑开发体验：加装 `sccache` 后 Worktree 编译时间从 10 分钟降至不到 4 秒；模型选择仍偏好 Gemini Neon 或 Opus 5.6，认为 Astra 6.3 偏慢且常理解错意图。
- 提出对 AI 时代做事逻辑的思考：先找到正反馈循环并缩短加速，最终人跳出来交给 AI 执行、自己去寻找下一个兴趣点。

- **12-29 21:17** · [原帖](https://x.com/vista8/status/2137900773090734300)
  > 太强了，等测试下，打算内置到 Sip 中。
  >
  > （引用 kevinzhow @kevinzhow：最近端侧 TTS 非常火热，借机发布一个米粒大小的中文 TTS：mili-tts 🌾
  >
  > 一个声音只有 5.1 MB，在浏览器里就能跑的纯端侧模型
  >
  > 视频里的旁白就是它自己念的 👀
  >
  > 代码、模型、声音全部开源，可以商用
  >
  > 模型链接和 Demo 见回复）

  原文即中文。

- **12-29 18:02** · [原帖](https://x.com/vista8/status/2137851752682779075)
  > 然后人去找下一个兴趣点。

  原文即中文。

- **12-29 18:02** · [原帖](https://x.com/vista8/status/2137851653491654727)
  > 朦胧有个感觉，AI 时代的做事逻辑可能是：
  >
  > 找到自己的正反馈循环，缩短加速循环，最后人跳出来，交给 AI 做。

  原文即中文。

- **12-29 15:55** · [原帖](https://x.com/vista8/status/2137819773337825575) · [图 1]
  > 发现我的 neon 在加了sccache后，情绪也变的很亢奋乐观...

  原文即中文。

- **12-29 15:52** · [原帖](https://x.com/vista8/status/2137819027703730199) · [图 1]
  > 再次感慨，开发还是用 Gemini neon 或 opus 5.6
  >
  > Astra 6.3 太墨迹了，而且经常理解错意思。
  >
  > 最可气的是它的 follow-up 提示词也知道它理解了...
  >
  > 另外，如苹果电脑开发 ，一定要安装 sccache。
  >
  > 编译 Worktree 代码从 10 分钟降到不到 4 秒！
  >
  > 开发小白刚知道有这东西，早知道省多少时间啊！

  原文即中文。

- **12-29 11:08** · [原帖](https://x.com/vista8/status/2137747580637577600) · [视频]
  > 一开双语对照，我就只看中文了。
  >
  > 所以我把翻译藏进了 Shift 键。读英文网页时，鼠标移到看不懂的段落，按一下，只翻这一段。
  >
  > 3 分钟演示 Sip 怎么记生词、翻译 X 帖子、给 YouTube 视频加双语字幕。
  >
  > 下载安装
  > https://sip.qiaomu.ai

  原文即中文。视频 poster：`https://pbs.twimg.com/amplify_video_thumb/2137746302431887360/img/rQ6UQmq-MGcIj0A2.jpg`

- **12-29 10:30** · [原帖](https://x.com/vista8/status/2137737938264080648) · [卡片]
  > 安装 sip 体验这两个本地模型效果

  原文即中文。（卡片：Sip 细品 — macOS 原生全模态 AI 信息学习与创作工作台）

- **12-29 10:24** · [原帖](https://x.com/vista8/status/2137736564067451099) · [视频]
  > 发现个趋势，各本地模型越来越多，越来越小，越来越好用！
  >
  > 昨天说的语音朗读 TTS 模型，只有不到一百兆，叫 NeuTTS
  >
  > 另外还发现一个叫 Pokka Mini 的模型，也超级强，而且 Rust 写的，支持 Wasm
  >
  > 两个模型已整合到 Sip，帮大家实现文章朗读自由。
  >
  > 虽还比不上豆包等商业模型，但基本能用了。
  >
  > （引用 向阳乔木 @vista8：实测了一下，太牛逼了，这个离线语音合成模型 NeuTTS。
  >
  > NeuTTS 的生成速度约为 M5 的 10 倍！
  >
  > 合成的音质也不差，果然 X 上多交流是王道。
  >
  > 开源地址如下，不过HF登录同意授权才能用权重。
  >
  > https://huggingface.co/neuphonic/neutts-mini-1）

  原文即中文。视频 poster：`https://pbs.twimg.com/amplify_video_thumb/2137735633175281664/img/ghB7ubOWNKfX8n4Z.jpg`

### Addy Osmani（@addyosmani）

**作者总结**

- 发布关于 Claude Desktop 反欺诈设备检查的官方更新说明，并链接至移除该测试的支持文档。
- 发表长帖公开致歉，承认系统指纹检查缺乏透明度、采集范围过宽，确认测试已对所有人关闭，并表示将加强发布前变更审查、把重建信任作为新年首要任务。

- **12-29 13:27** · [原帖](https://x.com/addyosmani/status/2137782466043654191) · [长帖全文（HTML）](long/2137782466043654191.html)
  > 就 Claude 应用中的系统指纹检查代码范围过宽与缺乏透明度公开致歉，确认测试已对所有人关闭，并将加强发布前审查与重建信任。

- **12-29 09:10** · [原帖](https://x.com/addyosmani/status/2137717905844519226) · [图 1]
  > An update on the anti-fraud device check we tested in the Claude Desktop app:
  >
  > https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude

  关于我们在 Claude 桌面应用中测试的反欺诈设备检查的更新说明：`https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude`

## 今日静默账号（最近 24 小时无新帖）

- @cognition — 最近 24 小时无新帖
- @devindevelopers — 最近 24 小时无新帖
- @opencode — 最近 24 小时无新帖
- @AnthropicAI — 最近 24 小时无新帖
- @ClaudeDevs — 最近 24 小时无新帖
- @claudeai — 最近 24 小时无新帖
- @GoogleDeepMind — 最近 24 小时无新帖
- @karpathy — 最近 24 小时无新帖
- @_mohansolo — 最近 24 小时无新帖
- @kevinhou22 — 最近 24 小时无新帖
- @katelyn_lesse — 最近 24 小时无新帖
- @thedankoe — 最近 24 小时无新帖

## 抓取失败

- 无。22 个账号均成功抓取。
