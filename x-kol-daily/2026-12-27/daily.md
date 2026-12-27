# X KOL 日报 · 2026-12-27

> 抓取范围：最近 24 小时（12-26 09:04 ~ 12-27 09:04 北京时间） · 覆盖 22 个账号 · 活跃 8 / 静默 14 / 失败 0 · 共 23 条

## 全局总结

最近 24 小时（12-26 09:04 ~ 12-27 09:04 北京时间），22 个关注账号中共有 8 个活跃、14 个静默、0 个失败，共收录 23 条推文与 3 篇长帖/长文。整体议题聚焦在 Google Antigravity 开放云端远程智能体直连部署与假期应用示例、Addy Osmani 发布的 Claude Code 进阶实践长文、Codex 持续模式与内置浏览器工作流落地，以及 Muse 假期退货提醒和个人创作者品牌观念的讨论。

- **Google Antigravity 开放云端直连部署**：Varun Mohan（@_mohansolo）宣布所有 Antigravity 用户现可直接从托管在 Google Cloud 的远程智能体部署应用，并向分享优秀作品的用户赠送礼品；Google Antigravity（@antigravity）同步推出 Antigravity Apps 假期构建指南，展示将全栈 Web 应用直部署至 `.cloud.run` 域名（原生托管、Firestore 与鉴权），以及 10 分钟构建可投屏电视的交互式虚拟壁炉示例。
- **Claude Code 大任务托管与自我验证长文**：Addy Osmani（@addyosmani）发布 X Article《How to hand Claude Code bigger work》，系统整理 12 条可复制提示词与配置技巧，涵盖 `/run-skill-generator` 与 `/verify` 自我验证、双 subagent 对抗证伪、Stop hook、`CLAUDE.md` 规范沉淀、auto mode `soft_deny`/`allow` 边界、云端任务与 `/rc`、定时杂务（提及 Boris Cherny 数周 388 个 PR 合并 180 个）以及 `/ship` 和 Auto-fix 收尾。
- **Codex 持续模式与 Browser Use 实战**：向阳乔木（@vista8）展示让 Codex 持续模式在夜间运行 12 小时 26 分钟完成 Sip 的 iPad 版，并用 Codex 调用 Browse Use 在 5 分钟内自动填完孩子初中综合素质评价系统；宝玉（@dotey）分享用 Codex + GPT 6.3 Astra 内置浏览器排版发布 X Article 的完整 `publish-x-article` Skill，并跟进 Tibo 关于“连续几天每天重置额度”的回应。
- **开源阅读工具 Sip 与录屏工具 Capwise 迭代**：向阳乔木（@vista8）透露已重做 Sip 新 Logo 与官网、Chrome 插件提交谷歌审核预计下周过审、次日启动 iOS 与安卓开发，同时为 Sip 剪藏顺手制作沉浸式翻译；旗下录屏自动剪辑工具 Capwise（`capwise.qiaomu.ai`）预告新增保留原音轨的 AI 配音功能并修复小问题，另分享每月月底 GEO 商业模式公开课与游戏化项目 `worst-harness`。
- **AI 协作方法论与社区演示**：宝玉（@dotey）分享借 Cuvii 专业排版笔记与前后对比图报告指导 Agent 优化中英文混排样式的经验（并补充低频场景只需发 URL 无需写成 skill），另转发试玩基于 Astra 6.3 开发的动态毛发宠物美容院应用。
- **Muse 假期场景与 Meta 招聘互动**：Muse（@Muse）发布节日退货管理演示视频与配套邮件查询提示词；Alexandr Wang（@alexandr_wang）称赞 Monis 制作的 Muse 动效提案并当场询问面试时间，还发布一条使用 Muse 生成视频改编“假期逛超市偶遇二年级老师”的短片。
- **创作者观念与海外账号假期静默**：Dan Koe（@thedankoe）批评“个人品牌”与“内容创作者”标签，将社交媒体比作可吸引机会的公开笔记本；其余 14 个关注账号在过去 24 小时内保持静默。

## 账号动态

### Muse（@Muse）

**作者总结**

- 发布假期退货管理功能宣传短视频及配套提示词，演示让 Muse 从订单邮件中查找退货截止时间与说明并在到期前提醒。
- 底部注明演示中的商家与商品均为生成式建议，与 Meta 无赞助、背书或关联关系。

- **12-26 23:00** · [原帖](https://x.com/Muse/status/2136839465457135800) · [视频]
  > Holiday returns, made simple. 📦
  >
  > Ask Muse to help manage your holiday returns and keep track of deadlines.

  让假期退货变得更简单。让 Muse 帮你管理假期退货并跟踪截止日期。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135831917979193345/img/Lm-SiVLF_Q7irBDL.jpg）

- **12-26 23:00** · [原帖](https://x.com/Muse/status/2136839466065273148)
  > Try this prompt:
  >
  > “Help me return [product] using my order email. Find the return deadline and instructions, and remind me before it’s due.”
  >
  > Businesses and products shown are generated suggestions, not sponsored, endorsed by, or affiliated with Meta.

  试试这个提示词：“帮我用订单邮件办理 [商品] 退货。找出退货截止日期和退货说明，并在到期前提醒我。” 展示的商家与商品均为生成式建议，未受 Meta 赞助、背书，亦无关联关系。

### 宝玉（@dotey）

**作者总结**

- 分享用 Codex + GPT 6.3 Astra 内置浏览器排版发布 X Article 的完整 `publish-x-article` Skill 长帖，以及借专业排版文章与修改前后对比图报告优化中英文混排样式的经验（补充低频场景只需发 URL，无需封装 skill）。
- 跟进 Tibo（@thsottiaux）关于“连续几天每天都重置一次额度”的圣诞推文。
- 转发试玩基于 Astra 6.3 开发的动态毛发宠物美容院作品。

- **12-26 14:50** · [原帖](https://x.com/dotey/status/2136716259178012854) · [视频]
  > 试玩了下，做的还挺不错的 👍
  >
  > （引用 LerSent @LerSentAI：我用Astra6.3做了一个宠物美容院，模拟了动态毛发，你可以对小猫小狗或者兔子进行随意的修剪和DIY，搭配染色剂和生发剂，无论莫西干还是圆滚滚都能做到！）

  原文即中文。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2136403770707734528/img/bKmWjOvdp7OFemU1.jpg）

- **12-26 14:45** · [原帖](https://x.com/dotey/status/2136714939167576495)
  > Tibo 此话当真？连续几天每天都重置？
  >
  > （引用 Tibo @thsottiaux：How about I reset every single day for a few days. Also, merry Christmas Chubby.）

  原文即中文。（引用 @thsottiaux 译文：要不我接下来几天每天都重置一次怎么样。另外，圣诞快乐，Chubby。）

- **12-26 10:59** · [原帖](https://x.com/dotey/status/2136658233972457855) · [长帖全文（HTML）](long/2136658233972457855.html)
  > 分享搭配 Codex + GPT 6.3 Astra 内置浏览器排版发布 X Article 的完整 `publish-x-article` Skill，默认只保存草稿并详述 Open Artifacts 解析、原生代码块/表格/引用插入、媒体字幕与验收流程。

- **12-26 10:57** · [原帖](https://x.com/dotey/status/2136657640268689741)
  > 之所以没写成 skill，是因为我并不需要经常用，偶尔用一下的话，我只要继续发 URL 就够了

  原文即中文。（系下一条排版经验贴的补充回复。）

- **12-26 10:27** · [原帖](https://x.com/dotey/status/2136650169361772612) · [长帖全文（HTML）](long/2136650169361772612.html)
  > 分享借专业排版文章与修改前后对比图报告指导 Agent 优化 Open Artifacts docs 中英文混排样式的经验，并归纳“专业指导 + 可视化验收 + 举一反三迁移”的工作流。

### Varun Mohan（@_mohansolo）

**作者总结**

- 宣布所有 Antigravity 用户现可直接从托管在 Google Cloud 的远程智能体部署应用。
- 鼓励用户在假期制作并分享应用送给亲友，并将向分享最酷作品的开发者赠送礼品。

- **12-27 02:55** · [原帖](https://x.com/_mohansolo/status/2136898716070227969)
  > All Antigravity users can now deploy their apps straight from their remote agents hosted on Google Cloud!
  >
  > Give the gift of an app to your friends and family for the holidays ❤️
  >
  > Will also give some presents to folks who build and share the coolest apps here 🙂

  所有 Antigravity 用户现在都可以直接从托管在 Google Cloud 上的远程智能体部署应用了！在这个假期把一款应用作为礼物送给亲友吧。我也会给在这里做出并分享最酷应用的朋友送出一些礼物。

### Alexandr Wang（@alexandr_wang）

**作者总结**

- 转发点赞 Monis（@Monisburst）为 @Muse 制作的动效展示视频，并直接询问面试时间。
- 发帖调侃假期回家逛超市偶遇二年级老师，随后使用 Muse 视频工具改编出该场景短片。

- **12-27 08:28** · [原帖](https://x.com/alexandr_wang/status/2136982551881527329) · [视频]
  > damn this is pretty good
  >
  > when can you interview?
  >
  > （引用 Monis @Monisburst：This is how I would present @Muse if @Meta hired me . #motionGraphics #cleanwork）

  这做得相当不错，你什么时候能来面试？（引用 @Monisburst 译文：如果 @Meta 雇佣我，我会这样展示 @Muse。`#motionGraphics` `#cleanwork`）（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2136501574864400384/img/qrs3Va82hbRnc3Qf.jpg）

- **12-27 07:46** · [原帖](https://x.com/alexandr_wang/status/2136971960081117596) · [视频]
  > muse video adaptation of the scene
  >
  > https://muse.ai/share/m/eVvE5boa3uC6
  >
  > （引用 Alexandr Wang @alexandr_wang：no interaction ever hits quite like running into your 2nd grade teacher at the grocery store while home for the holidays）

  用 Muse 视频工具对该场景做的改编版本：https://muse.ai/share/m/eVvE5boa3uC6（引用本人上一条推文：没有什么互动比假期回家在超市偶遇二年级老师更有冲击力了。）（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2136971909611069440/img/cPHCUbsvmpcSNMbL.jpg）

- **12-27 06:06** · [原帖](https://x.com/alexandr_wang/status/2136946710433898583)
  > no interaction ever hits quite like running into your 2nd grade teacher at the grocery store while home for the holidays

  没有什么互动比假期回家在超市偶遇二年级老师更有冲击力了。

### Google Antigravity（@antigravity）

**作者总结**

- 发布 Antigravity Apps 假期构建博客指引：支持从 Antigravity 直接将全栈 Web 应用部署到 `.cloud.run` 实时 URL，内置 Google Cloud 托管、Firestore 与身份验证。
- 引用 Timothy Jordan（@timothyjordan）的示例，展示如何在 10 分钟内构建并投屏到客厅电视的交互式虚拟壁炉。

- **12-27 01:11** · [原帖](https://x.com/antigravity/status/2136872651951903176) · [视频]
  > https://x.com/timothyjordan/status/2136154751415021604
  >
  > Build a custom interactive virtual fireplace you can cast to your TV in 10 minutes.
  >
  > （引用 Timothy Jordan @timothyjordan：Want to skip the looping yule log video this year? If you have 10 minutes over the holidays, you should build your own interactive virtual fireplace, host it on a live .cloud.run URL, and cast it to your living room TV with Antigravity Apps. With Antigravity Apps, Remote Agents）

  10 分钟构建一个可投屏到电视的自定义交互式虚拟壁炉。（引用 @timothyjordan 译文：今年想跳过循环播放的圣诞壁炉视频吗？假期如果有 10 分钟，你可以用 Antigravity Apps 打造自己的交互式虚拟壁炉，托管到实时 `.cloud.run` 网址，并投屏到客厅电视上。）（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2136154631134908416/img/uCRQbeUI1cn0szeg.jpg）

- **12-27 01:11** · [原帖](https://x.com/antigravity/status/2136872647807922298) · [卡片]
  > Happy holidays to everyone still building.
  >
  > Ship full-stack web apps straight from Antigravity to a live .cloud.run URL, with native Google Cloud hosting, Firestore, and auth handled for you.
  >
  > Full walkthrough and starter prompts:

  祝所有仍在坚持构建的开发者假期愉快。直接从 Antigravity 将全栈 Web 应用发布到实时 `.cloud.run` 网址，原生的 Google Cloud 托管、Firestore 和身份验证都会为你打理好。完整教程与入门提示词见卡片链接（Google Antigravity Blog：Build a holiday virtual fireplace with Antigravity Apps）。

### 向阳乔木（@vista8）

**作者总结**

- 用 Codex 持续模式夜间运行 12 小时 26 分钟完成 Sip 的 iPad 版；重做 Sip 新 Logo 与官网，Chrome 插件已提交谷歌审核预计下周过审，次日启动 iOS 与安卓版开发，并顺手为剪藏做了沉浸式翻译。
- 预告录屏自动剪辑工具 Capwise（`capwise.qiaomu.ai`）新版本新增保留旧音轨的 AI 配音功能并修复小问题。
- 分享用 Codex 调用 Browse Use 在 5 分钟内自动填完孩子初中综合素质评价系统的实用案例，并推荐游戏化项目 `npx worst-harness` 与预告每月月底 GEO 商业模式公开课。

- **12-27 08:23** · [原帖](https://x.com/vista8/status/2136981197972742645) · [视频]
  > 昨天睡觉前，开 Codex 持续模式让给 Sip 做一个 iPad 版。
  >
  > 早上醒来，累计运行 12 小时 26 分钟
  >
  > iPad 搞定了，不仅功能完整，设计感也相当不赖。
  >
  > Astra 持续模式 YYDS

  原文即中文。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2136979732470382592/img/isJRHnNQRhANfbSv.jpg）

- **12-26 16:41** · [原帖](https://x.com/vista8/status/2136744196543549901) · [图 1]
  > 重新让 codex 设计了 Sip 的 Logo，官网也重新设计了。
  >
  > Chrome 插件也已经提交谷歌审核，预计下周就 OK。
  >
  > 明天开始启动 iOS 和安卓版开发。
  >
  > 下载安装：https://sip.qiaomu.ai
  >
  > 开源地址：https://github.com/joeseesun/sip

  原文即中文。

- **12-26 16:18** · [原帖](https://x.com/vista8/status/2136738283250168309) · [卡片]
  > 下载地址：https://capwise.qiaomu.ai
  >
  > 预计今晚更新新版本，也修了一些小 bug

  原文即中文。（卡片标题：灵录 Capwise · 录屏结束，剪辑自动搞定。）

- **12-26 16:13** · [原帖](https://x.com/vista8/status/2136737080147587202) · [图 1]
  > Capwise 下个版本增加 AI 配音功能。
  >
  > 如果觉得自己音色不好听，可一键换成 AI 配音。
  >
  > 每个音色都会新增音轨，保留旧音轨（静音即可）。

  原文即中文。

- **12-26 14:37** · [原帖](https://x.com/vista8/status/2136713113017909366) · [图 1]
  > 每月月底最后一个周六都会和老姚 @yaojingang 开 GEO 公开课。
  >
  > 今晚上 8 点讲 GEO 商业模式，扫码进群等直播。

  原文即中文。

- **12-26 14:36** · [原帖](https://x.com/vista8/status/2136712703377072328) · [图 1]
  > 哇，有点意思，这么游戏化无用的 Harness 第一次见。
  >
  > 安装指令，在终端输入：
  > npx  worst-harness
  >
  > （引用 HD ast-grepper @hd_nvim：everyone is building an AI harness everyone is building a game so i built both, as Xmas feat! introducing World-Worst-Harness: AI agent inside a game world it's so bad: zero ergonomics zero readability zero human code but 100% fun! npx worst-harness https://worst-harness.pages.dev）

  原文即中文。（引用 @hd_nvim 译文：大家都在做 AI harness、也都在做游戏，所以我干脆趁圣诞把两者合二为一，推出 World-Worst-Harness：游戏世界里的 AI 智能体——零人体工学、零可读性、零人类代码，但 100% 好玩。）

- **12-26 13:09** · [原帖](https://x.com/vista8/status/2136690941448855563) · [图 1]
  > 为了让 Sip 剪藏更方便点，又顺手做了个沉浸式翻译，哈哈哈。

  原文即中文。

- **12-26 12:22** · [原帖](https://x.com/vista8/status/2136678913946599875)
  > 孩子学校让填写初中综合素质评价，一大堆图片和资料，网上的系统也特别烂。
  >
  > 建个文件夹，都图片资料丢进去，加上老师给填写说明word 文档。
  >
  > 让 Codex 调 Browse Use 自动填写，5 分钟搞定。
  >
  > 最后人工核对即可，AI 改变生活，哈哈哈。

  原文即中文。

### Addy Osmani（@addyosmani）

**作者总结**

- 发布 X Article《How to hand Claude Code bigger work》，总结 12 条赋予 Claude Code 自我验证能力与托管大任务的实操技巧。
- 内容涵盖 `/run-skill-generator` 与 `/verify`、目标驱动提示、先采访后开发、双 subagent 对抗审查、Stop hook、`CLAUDE.md` 与 auto mode 边界、云端会话与定时杂务、`/ship` 和 Auto-fix，以及高风险改动优先审查策略。

- **12-26 15:18** · [原帖](https://x.com/addyosmani/status/2136723307953262903) · [长帖全文（HTML）](long/2136723307953262903.html)
  > 发布 X Article《How to hand Claude Code bigger work》，详解 12 条赋予 Claude 自我验证能力、托管大任务与控制审查风险的实操技巧与配置片段。

### Dan Koe（@thedankoe）

**作者总结**

- 反对“个人品牌”与“内容创作者”标签，认为社交媒体本质上是公开笔记本，用以表达兴趣、信念与想法并吸引雇佣或付费机会。

- **12-27 00:32** · [原帖](https://x.com/thedankoe/status/2136862661157822773)
  > I hate the words "personal brand" and "content creator."
  >
  > Social media simply gave you a way to talk about your interests, beliefs, and ideas and attract an audience for doing so.
  >
  > Like a public notebook that anyone can read, and then choose to hire you or pay you.

  我讨厌“个人品牌”和“内容创作者”这两个词。社交媒体不过是给了你一个方式去谈论自己的兴趣、信念和想法，并借此吸引受众——就像一本任何人都可以翻阅的公开笔记本，读完再决定要不要雇佣你或为你付费。

## 今日静默账号（最近 24 小时无新帖）

- @cognition — 最近 24 小时无新帖
- @devindevelopers — 最近 24 小时无新帖
- @opencode — 最近 24 小时无新帖
- @CommandCodeAI — 最近 24 小时无新帖
- @AnthropicAI — 最近 24 小时无新帖
- @ClaudeDevs — 最近 24 小时无新帖
- @claudeai — 最近 24 小时无新帖
- @GeminiApp — 最近 24 小时无新帖
- @GoogleDeepMind — 最近 24 小时无新帖
- @op7418 — 最近 24 小时无新帖
- @xiaohu — 最近 24 小时无新帖
- @karpathy — 最近 24 小时无新帖
- @kevinhou22 — 最近 24 小时无新帖
- @katelyn_lesse — 最近 24 小时无新帖

## 抓取失败

- 无。22 个账号均成功抓取。
