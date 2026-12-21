# X KOL 日报 · 2026-12-21

> 抓取范围：最近 24 小时（12-20 09:02 ~ 12-21 09:02 北京时间） · 覆盖 22 个账号 · 活跃 7 / 静默 15 / 失败 0 · 共 20 条

## 全局总结

最近 24 小时适逢周日，官方账号整体较静默（15 个账号无新帖），讨论主线集中在 Google Antigravity 与 OpenCode 等开发工具密集更新、Anthropic 预训练研究限制引发的开源许可反制、AI 网络安全与编程范式演进，以及视频与产品实践。Google Antigravity 推送 5 项界面体验更新串推，Varun Mohan（@_mohansolo）宣布向免费、Plus 与 Pro 试用用户开放远程 Agent 并预告次日有更多发布，歸藏也展示了基于网页场景自制的 Antigravity 主题；Anthropic 此前关于下代 Opus 拦截预训练研究的政策催生出禁止 Anthropic 训练与研究的 MITNC 协议（小互报道）；宝玉密集输出 7 条，译介 Satya Nadella 关于 AI 网络安全攻守不对称的长文与 Boris Cherny 在 Lex Fridman 播客中关于“人人做软件”的论述，并分享 Claude Code Sub Session 协作、fxtwitter API 与 C++ 3D 视频生成对比；产品与工具端，OpenCode 上线 OpenCode Go 模型并置顶 v2.6.6 侧栏改进，向阳乔木更新 Sip 并分享抖音兴趣卡 CLI 小游戏，小互关注 Elad Gil 2027 预测与创业思路。

- Antigravity 生态密集更新：Varun Mohan（@_mohansolo）宣布 Antigravity 远程 Agent 向所有 Free、Plus 和 Pro 试用用户开放（此前仅付费 Pro/Ultra 可用），可在无本地机器下用 Helium 运行 swarm；Google Antigravity 发布 5 项 UI 体验更新串推（侧边栏重构、对话分支+Git worktree 并排对比、最大化面板悬浮输入框、浏览器元素选择器与 HTML 制品 Add to Chat、拖拽对话引用）；歸藏（@op7418）使用前几日网页场景制作了一套包含四色与对应场景的 Antigravity 主题。
- AI 安全与“纵火犯买灭火器”争论：宝玉（@dotey）全文译介微软 CEO Satya Nadella 的文章《火的不对称与网络安全的新物理》，回应 Jamie Dimon 比喻，指出 AI 攻击已将补丁测试窗口从一周压至几分钟，并主张让防守方抢占先机、按算力成本定价降低“安全税”及建立隔离与加密敏捷性运行基准。
- Anthropic 政策反制：继 12 月 18 日 Anthropic 宣布下代 Opus 将限制公众进行 LLM 预训练研究后，小互（@xiaohu）报道社区出现基于 MIT 修改的 MITNC 开源协议（github.com/the-shop/mitnc），允许所有人免费使用但唯独禁止 Anthropic 用于训练与研究。
- Agent 工程与工具链：宝玉（@dotey）分享近期使用 Claude Code 改用 Sub Session 而非 SubAgent（可实时监控干预、调整模型与推理强度，支持贵模型设计、便宜模型执行、贵模型验收，Codex 同样支持），并推荐免费开源的 fxtwitter API（每 IP 每分钟 1000 次请求，可拉取包括 X Article 在内的内容）；OpenCode（@opencode）宣布 Kimi K3.1 Pro Fast 与 GLM-5.3 Fast 亦已上线 OpenCode Go，并置顶展示 OpenCode v2.6.6 侧栏改进视频。
- 编程范式与平台变化：宝玉（@dotey）摘译 Claude Code 负责人 Boris Cherny 在 Lex Fridman 播客中的发言，以 1400 年抄写员与古腾堡印刷机类比“人人都能做软件”的未来；同时引用 Elon Musk 回帖指出 X 主信息流将隐藏阅读、点赞与转发数字指标（点开帖子仍可见）。
- AI 视频、游戏与科研演示：宝玉（@dotey）对比 GPT-6.3 Astra 编写 C++ 3D 数学公式生成的视频与当年 Sora 宣传片，指出无须建模软件但不擅长写实人脸与复杂衣物；小互（@xiaohu）分享 Renoise+Kling 4.5 制作动画短片，以及 GPT-6.3 Astra 模拟马桶流体降低“波塞冬之吻”溅水 53% 的案例；歸藏（@op7418）更新《雾锁山门》开发进展称已持续 19 小时。
- 创业与趋势观点：小互（@xiaohu）引用 Brian Armstrong 总结马斯克、彼得·蒂尔与保罗·格雷厄姆三种创业思路，并转发 Elad Gil 关于 2027 年 AI 十倍加速、世界分化为 99%、1% 与 0.0001% 三类人的卡片文章。
- 独立产品与玩法：向阳乔木（@vista8）发布 Sip 更新（左侧栏自定义隐藏、option+command+o 抓链接保存、强化 MCP 与 CLI），并体验抖音兴趣卡 CLI 在抖音内游玩自研游戏。

## 账号动态

### OpenCode（@opencode）

**作者总结**

- 宣布 Kimi K3.1 Pro Fast 与 GLM-5.3 Fast 继上线 OpenCode API 后，现也已在 OpenCode Go 中可用。
- 置顶预告正在构建中的 OpenCode v2.6.6，重点改进了侧边栏体验并附演示视频。

- **12-20 16:29** · [原帖](https://x.com/opencode/status/2134566744224362592)
  > also available in OpenCode Go now
  > 引用 OpenCode @opencode：Kimi K3.1 Pro Fast and GLM-5.3 Fast are now available in OpenCode API

  现也已在 OpenCode Go 中上线。引用译文（OpenCode）：Kimi K3.1 Pro Fast 和 GLM-5.3 Fast 现已在 OpenCode API 中上线。

- **12-20 13:25** · [原帖](https://x.com/opencode/status/2134520605877604531) · 置顶 · [视频]
  > in OpenCode v2.6.6 (building now) we made the sidebar a lot better

  在正在构建的 OpenCode v2.6.6 中，我们对侧边栏做了大幅改进。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2134520051633942528/img/263ViGvkAG5v4bjO.jpg）

### 歸藏(guizang.ai)（@op7418）

**作者总结**

- 引用 Google Antigravity 主题功能公告，展示了用前几日网页场景制作的 Antigravity 主题（含四套配色与对应场景）。
- 引用此前《雾锁山门》游戏开发帖，简短更新称已持续运行十九个小时。

- **12-20 17:20** · [原帖](https://x.com/op7418/status/2134579582925991951) · [视频]
  > Antigravity 可以换主题了，用我前几天做的网页场景给 Antigravity 做了个主题，包含四套颜色和对应的场景
  > 引用 Google Antigravity @antigravity：Build your own themes in the Antigravity app. Type /theme to turn a prompt, mood board, or screenshot into a shareable theme: light and dark palettes, syntax highlighting, and animated Home and Chat wallpapers you can apply in one click.

  原文即中文。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2134374135992078336/img/WrDVnjp6JQBUgWk7.jpg）引用译文（Google Antigravity）：在 Antigravity 应用中构建你自己的主题。输入 `/theme` 即可将提示词、情绪板或截图转换为可分享的主题：包含浅色与深色配色、语法高亮以及可一键应用的动态 Home 和 Chat 壁纸。

- **12-20 11:01** · [原帖](https://x.com/op7418/status/2134484227244851574)
  > 十九个小时了
  > 引用 歸藏(guizang.ai) @op7418：GPT-6.3 Astra 做游戏这块还是太强了！刚才让它用持续模式，把我用 Fable 5.2 做的《雾锁山门》做成完整的游戏，基本上一个现代的 Roguelike 俯视角游戏该有的东西，它都给做了，而且对这些工具的调用非常合理，整个表现力也强了超级多

  原文即中文。（引用原帖：https://x.com/op7418/status/2134233716138615116）

### 宝玉（@dotey）

**作者总结**

- 发布 2 篇长帖：摘译 Boris Cherny 在 Lex Fridman 播客中将 AI 编程比作古腾堡印刷机的发言，以及全文译介 Satya Nadella《火的不对称与网络安全的新物理》。
- 分享 Claude Code 使用习惯从 SubAgent 转向可实时干预与并行协作的 Sub Session（Codex 同样支持），并推荐免费开源的 fxtwitter API（每 IP 每分钟 1000 次请求，支持抓取 X Article）。
- 点评 X 主信息流将隐藏数字互动指标的变化，并对比 GPT-6.3 Astra 用 C++ 生成 3D 视频与 Sora 宣传片的效果与局限。

- **12-21 08:49** · [原帖](https://x.com/dotey/status/2134813498555392303)
  > 这个功能其实早就有了，使用习惯改过来需要一点时间
  > 引用 howie.serious @howie_serious：🤝 我也发现自己的使用习惯不知不觉变了🤣 x.com/i/status/21347…

  原文即中文。

- **12-21 08:17** · [原帖](https://x.com/dotey/status/2134805460108947810) · [长帖全文（HTML）](long/2134805460108947810.html)
  > 摘译 Claude Code 负责人 Boris Cherny 在 Lex Fridman 播客中的发言：以 1400 年抄写员和古腾堡印刷机（50 年内文献增长 100 倍、书价降 100 倍）类比“人人都能做软件”的未来。

- **12-21 07:49** · [原帖](https://x.com/dotey/status/2134798315673796919)
  > 以后 X 信息流看不到阅读数、点赞数、转发数等数字互动指标，点开都可以看到。这样挺好的，可以更多关注内容本身。
  > 引用 Elon Musk @elonmusk：You can still see them when you tap in the post. If you didn’t like this, you really won’t like when take all engagement metrics out of the main feed. But my prediction is that the reduction in pixel noise in the main feed is worth it.

  原文即中文。引用译文（Elon Musk）：点开帖子后你仍然能看到这些指标。如果你不喜欢现在这个改动，那等我们把所有互动指标都从主信息流移走时你会更不喜欢。但我预测，减少主信息流中的像素噪声是值得的。

- **12-21 06:28** · [原帖](https://x.com/dotey/status/2134778081307173318)
  > 如果你的 Agent 需要访问 Twitter 内容，包括 X Article 都可以，可以试试 fxtwitter API，开源免费，API 限制是每个 IP 地址每分钟 1000 次请求，普通用途足够了。
  > 只要告诉你的 Agent 用 fxtwitter 请求即可。
  > 相关文档：https://docs.fxembed.com/api/introduction/
  > 顺便说一下，其实我本来都不知道还可以这么做，之前把 X 链接扔给 Antigravity，居然直接给我抓下来了，回头看了下会话历史，原来是主动用了 fxtwitter 的 API。
  > 不过有的模型并不知道，可能需要主动说一下。

  原文即中文。

- **12-21 05:12** · [原帖](https://x.com/dotey/status/2134758973353886068) · [长帖全文（HTML）](long/2134758973353886068.html)
  > 全文译介微软 CEO Satya Nadella 文章《火的不对称与网络安全的新物理》，回应 Jamie Dimon“向纵火犯买灭火器”的比喻，并提出防守方先机、按算力成本定价及隔离自愈基准三项主张。

- **12-21 04:16** · [原帖](https://x.com/dotey/status/2134744715446645061)
  > 最近有个 Claude Code 使用习惯上的改变：更多用 Sub Session 而不是 SubAgent，主要差别在于 Sub Session 可以更好的监控和干预，它和普通 Session 会话差不多，你可以随时去追加提示词，调整模型类型和推理强度。
  > 另外根据需要并行起多个会话也没问题的，Codex 也支持。
  > 一个常见的场景是用贵的模型做设计，设计完了后交给便宜一点的模型去执行，执行完了贵一点的再验收。

  原文即中文。

- **12-20 14:09** · [原帖](https://x.com/dotey/status/2134531631582941345) · [视频]
  > 看这条 C++ 3D 做的视频和当年 Sora 的官方宣传视频的对比，已经很接近了。如果最终通过代码也能做出高质量的视频而不需要抽卡，那么可以解锁很多视频制作场景。
  > C++ 3D 视频，就是让 AI 写一段 C++ 代码，用数学公式直接算出 3D 场景的每一帧画面和配乐，再拼成一段 MP4 视频。
  > 整个过程不用打开 Blender 这类专业 3D 建模软件，也不靠视频大模型去逐像素生成画面。
  > 这种纯代码做 3D 视频现阶段也有明显局限。它不擅长表现高度写实的人脸、细微情绪和复杂的毛发衣物。
  > 人物效果不行也是当前 AI 做 3D 视频的通病，感觉随着模型进化可以很快解决这个问题。
  > 引用 Peter Gostev @petergostev：They tried to kill it but we brought it back - with Astra 6.3 & C++ we now have Sora at home

  原文即中文。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2134444259814064128/img/Ll4zQxABvuiMDN0d.jpg）引用译文（Peter Gostev）：他们想干掉它，但我们把它带回来了——用 Astra 6.3 和 C++，我们现在家里也有了 Sora。

### 小互（@xiaohu）

**作者总结**

- 报道社区为反制 Anthropic 下代 Opus 限制公众预训练研究而推出的 MITNC 开源协议（禁止 Anthropic 用于训练与研究）。
- 分享使用 Renoise 与 Kling 4.5 制作宝可梦风格动画短片的视频，以及 GPT-6.3 Astra 设计 48 种马桶几何结构并将“波塞冬之吻”溅水降低 53% 的案例。
- 总结 Brian Armstrong 提出的三种创业思路，并转发 Elad Gil 2027 年 AI 十倍加速预测文章卡片。

- **12-20 18:20** · [原帖](https://x.com/xiaohu/status/2134594692692197528)
  > 牛逼了
  > 对抗Anthropic
  > 一个基于 MIT 修改的全新 MITNC 协议
  > 这个协议号召大家大家的仓库允许所有人免费使用代码，但唯一禁止 Anthropic 用于训练和研究
  > 起因是 Anthropic 在 2026 年 12 月 18 日宣布下代 Opus 将限制公众进行预训练研究，但自家保留无上限模型😅
  > 引用 Brian Cardarella @bcardarella：MIT license for everybody but @anthropics https://github.com/the-shop/mitnc

  原文即中文。引用译文（Brian Cardarella）：对所有人开放的 MIT 协议，唯独不含 @anthropics（https://github.com/the-shop/mitnc）。

- **12-20 15:05** · [原帖](https://x.com/xiaohu/status/2134545807131193692) · [视频]
  > 参考一位抖音创作者的提示词
  > 扩充成了一个短片
  > 使用 Renoise+Kling 4.5 制作，非常轻松
  > 大大降低了我的创作门槛
  > 聊天就行
  > 引用 小互 @xiaohu：我去，这效果也太猛了 我通过 Renoise @renoiseai 使用 Kling 4.5模型制作了一部模仿宝可梦打斗动画短片 非常的惊人….⬇️

  原文即中文。（外层视频 poster：https://pbs.twimg.com/amplify_video_thumb/2134545465807093760/img/THyMLnr27OLHc5Mk.jpg；引用视频 poster：https://pbs.twimg.com/amplify_video_thumb/2133777158355156992/img/sfLJd6r-Gxx3Mwh-.jpg）

- **12-20 14:41** · [原帖](https://x.com/xiaohu/status/2134539729379209338)
  > 这个说的很好
  > 当下的三种创业思路：
  > 1、埃隆•马斯克的思路：改变世界的宏大构想，野心要足够大，大到很多人认为你是疯子
  > 2、彼得•蒂尔的思路：绝大多数人不认可的，孤独的只有你坚信的
  > 3、保罗・格雷厄姆的思路：打造一个你想要的产品，然后找到和你一样的一群人，服务他们
  > 引用 Brian Armstrong @brian_armstrong：Someone recently asked me how to come up with startup ideas. I'd say there are generally three approaches: Elon Musk’s approach: Start with a big change you want to see in the world (e.g., becoming multiplanetary, or shifting to a post-fossil-fuel economy). Work backward from...

  原文即中文。引用译文（Brian Armstrong，部分截断）：最近有人问我如何找到创业点子。我认为大体有三种思路：埃隆·马斯克的思路：从你想在世界上看到的重大改变出发（例如成为多行星物种，或转向后化石燃料经济），然后从……倒推。

- **12-20 13:54** · [原帖](https://x.com/xiaohu/status/2134527821607489554) · [卡片]
  > 知名投资人Elad Gil 的 2027 预测：
  > AI 进入 10 倍加速
  > 世界会分成 99%、1% 和 0.0001% 三种人

  原文即中文。（卡片标题：Elad Gil 的 2027 预测：AI 再加速 10 倍，你是哪一种人？；链接：https://t.co/UBhtovGMfW）

- **12-20 10:39** · [原帖](https://x.com/xiaohu/status/2134478709164032453) · [视频]
  > 波塞冬之吻😅
  > 引用 noclipepe @noclipepe：GPT-6.3 Astra may have just solved Poseidon's Kiss. It modeled 6 toilet bowl geometries, designed 48 new ones, and ran 888 fluid simulations. The winning design reduced high splashes by 53% in 120 paired tests. we've been sitting on a design flaw this whole time

  原文即中文。（引用视频 poster：https://pbs.twimg.com/amplify_video_thumb/2134341300992311296/img/0jEnSt81iJ3ydsj-.jpg）引用译文（noclipepe）：GPT-6.3 Astra 可能刚刚解决了“波塞冬之吻”（如厕溅水）。它建立了 6 种马桶几何模型，设计出 48 种新造型，并运行了 888 次流体仿真。获胜方案在 120 组对照测试中将高飞溅减少了 53%。我们一直坐在一个设计缺陷上。

### Varun Mohan（@_mohansolo）

**作者总结**

- 宣布 Antigravity 的远程 Agent 现已向全部 Free、Plus 和 Pro 试用用户开放（此前仅限付费 Pro 和 Ultra 用户），无需本地机器即可配合 Helium 使用 swarm。
- 预告次日还有更多更新发布。

- **12-21 00:24** · [原帖](https://x.com/_mohansolo/status/2134686491343569189)
  > We’ve rolled out remote agents in Antigravity to all free, plus, and pro trial users  (previously paid pro and ultra only)!
  > Enjoy swarming with Helium without a local machine 🙂
  > Lots more to come tomorrow 👀

  我们已将 Antigravity 中的远程 Agent 推送给所有 Free、Plus 和 Pro 试用用户（此前仅面向付费 Pro 和 Ultra 用户）。无需本地机器即可使用 Helium 体验 swarm 协同。明天还会有更多内容发布。

### Google Antigravity（@antigravity）

**作者总结**

- 发布 6 条连续串推，汇总 Antigravity 应用近期上线的 5 项界面体验更新，每项更新均附演示视频。
- 更新包括重构左侧边栏、对话分支至 Git worktree 与 Split View 并排对比、最大化面板悬浮输入框、浏览器元素选择器与 HTML 制品“Add to Chat”，以及拖拽历史会话引用。

- **12-21 04:01** · [原帖](https://x.com/antigravity/status/2134741051776565532) · [长帖全文（HTML）](long/2134741051776565532.html)
  > 汇总 Antigravity 应用近期上线的 5 项界面体验更新（6 条串推，含 5 段演示视频）：左侧边栏重构、对话分支+Git worktree 并排对比、最大化面板悬浮输入框、浏览器元素选择器与 HTML 制品 Add to Chat、拖拽对话作为引用。

### 向阳乔木（@vista8）

**作者总结**

- 发布 Sip 更新：支持左侧栏自定义隐藏、复制任意链接按 `option+command+o` 自动抓取保存，并强化了 MCP 和 CLI（不打开软件也能查询总结）；后续将继续优化性能并在稳定后做手机版。
- 体验抖音兴趣卡 CLI 开放后的玩法，在抖音内运行游玩自己开发的小游戏。

- **12-20 17:53** · [原帖](https://x.com/vista8/status/2134587969009017200)
  > Sip 今天更新了：
  > 1. 左侧栏支持自定义，不要功能隐藏，瞬间清爽。
  > 2. 复制任意链接，按 option+command+o，自动抓页面保存。
  > 3. 强化了 MCP 和 CLI，不打开软件也可以做任意资料查询总结。
  > 后续持续做性能优化，等功能稳定后开始做手机版。
  > 引用 𝑾.𝑱. @JJ820775179：很清爽！效率非常高 ！😄

  原文即中文。（引用原帖：https://x.com/JJ820775179/status/2134561460567318931）

- **12-20 16:19** · [原帖](https://x.com/vista8/status/2134564225507029494)
  > 在抖音里玩自己开发的游戏，哈哈哈。
  > 抖音兴趣卡cli开放后，真好玩。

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
- @karpathy — 最近 24 小时无新帖
- @kevinhou22 — 最近 24 小时无新帖
- @alexandr_wang — 最近 24 小时无新帖
- @addyosmani — 最近 24 小时无新帖
- @katelyn_lesse — 最近 24 小时无新帖
- @thedankoe — 最近 24 小时无新帖

## 抓取失败

- 无。22 个账号均成功抓取。
