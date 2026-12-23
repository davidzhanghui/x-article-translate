# X KOL 日报 · 2026-12-22

> 抓取范围：最近 24 小时（12-21 09:02 ~ 12-22 09:02 北京时间） · 覆盖 22 个账号 · 活跃 21 / 静默 1 / 失败 0 · 共 87 条

## 全局总结

最近 24 小时迎来重磅发布潮，22 个监测账号中有 21 个活跃、仅 1 个静默，累计产出 87 条动态。主线围绕三大焦点展开：一是 Anthropic 正式发布 Claude Opus 5.6 与 Sonnet 5.6（定价不变、强制开启思考模式、视觉与空间能力大幅跃升、上线 Claude 3D Builds 并提供至 1 月 3 日最高 2 倍额度），同步试点 14 天 AI 自我改进“限速”并披露对齐技术与安全降级机制；二是 OpenAI 推出面向少数合作伙伴与企业的 Voyager 计划及内部前沿模型 GPT-Ada，引发社区对“高额优先访问权”与 RSI 的热议；三是 Google Antigravity 原生移动端上线 Android/iOS、Meta 推出 Muse Network 与 Shared Spaces、Gemini 上线跨应用记忆导入及 DeepMind 公布科研与量子物理突破，同时开发工具侧（OpenCode、Command Code、Devin）火速完成 5.6 模型日零接入。

- Claude Opus 5.6 与 Sonnet 5.6 全面上线（Anthropic、Claude、ClaudeDevs、Addy Osmani、Katelyn Lesse、宝玉、小互）：API 维持上代定价（Opus $4/$20、Sonnet $2/$10），Sonnet 5.6 成为网页免费版默认模型，Thinking 改为强制开启；FrontierCode 2.0 中 Opus 5.6 达 57.6%、Sonnet 5.6 达 52.1%（超越 Opus 5.5 的 47.3%、GPT-6.3 Astra 的 44.1% 与 Gemini 4 Neon 的 46.2%），540 页文档审查错漏检出率从 65% 升至 94%；同步推出 Claude 3D Builds（beta）、更新 `/doctor prompt-audit` 与 `/claude-api` 系列迁移审计指令，并向现有 Pro/Max/Ultra/Team 账号提供至 1 月 3 日最高 2 倍用量（及重置卡）。
- 生态日零接入与假期补贴（OpenCode、Command Code、Cognition、Devin Developers）：OpenCode 与 Command Code 均上线 Opus 5.6 与 Sonnet 5.6，Command Code 另首发 SubQ Savant 1.5（4M 上下文、价格为 Haiku 5.5 的五分之一）；Cognition 与 Devin Developers 将双模型接入 Devin Desktop 与 Devin CLI，介绍目标+预算模式 Devin Outcomes，并面向初创公司提供至 1 月 3 日每位工程师 $1,000 加个人账号 $1,000 的节日额度。
- AI 安全治理与自我改进限速（Anthropic、宝玉、小互）：Anthropic 公布对内部新前沿模型实施的 14 天自我改进“限速”试点（仅限安全等非能力放大用途）、最新 AI 改变自身研究的数据以及对齐训练与评估技术综述；针对近期发现的部分互联网加密算法漏洞，5.6 首次对大部分密码学、数论、量子算法及 Opus 5.6 大模型预训练研发启用自动降级至 5.5。
- OpenAI Voyager 计划与 GPT-Ada（歸藏、小互、向阳乔木）：OpenAI 宣布通过 Voyager 计划向部分企业与研究者开放内部前沿模型 GPT-Ada（报道称可设计芯片与操控机器人，优先访问费用高达九位数，且 Anthropic 也在推进类似计划）；歸藏引用了 Higgsfield 用 GPT-Ada 4 小时开发游戏的视频与 Blender 渲染案例，小互另推荐 OpenAI 公开的 ChatGPT Intelligent UI 技术方案（改用 Markdown + JSX）。
- Google Antigravity 与 Gemini 动态（Google Antigravity、Varun Mohan、Kevin Hou、Google DeepMind、Gemini）：原生 Antigravity 移动端今日登陆 Android（Google Play）与 iOS，支持脱离电脑启动远程 Agent、配对桌面/CLI 实时查看进度与审阅 diff；Gemini 新增从其他 AI 应用导入记忆与聊天历史的流程；DeepMind 分享科学家在 Antigravity 中用 Gemini 加速前 10 大开源仿真工具中的 9 个，并辅助斯坦福教授 Patrick Hayden 解决数十年量子物理难题且在 Lean 4 完成形式化验证。
- Meta Muse 协作更新（Muse、Alexandr Wang）：Muse 今日开始推送 Muse Network（授权连接亲友/同事的 Muse 协作处理排班、约会与接送冲突）与 Shared Spaces（共享旅行、清单与追踪器）；Alexandr Wang 转发了 Similarweb 流量增长图、Muse Realtime Voice 1.0 在 EQ Arena 幽默（82.1%）与调情（81%）均居第一的评测，以及 Glimmer 1.5 30B 评价。
- 软件奇点与创意视频实践（宝玉、歸藏、向阳乔木、Dan Koe）：宝玉摘译 Boris Cherny《我们正在进入软件奇点》，并汇总 Opus 5.6 3D 滑板、代码生成视频、500 城市雪花球与鹈鹕骑车等案例及 Claude Code `/letter` 送贴纸彩蛋；歸藏分享 6.3 Astra 37 小时持续模式游戏《雾隐山门》入选 B站 TOY 每周必玩及运行中可实时干预不损缓存的心得；向阳乔木展示火山引擎 FORCE 大会 Seedance 2.6 短片、Sip Code2Video、上架 TapTap 三消小游戏与 21st.dev 动效库；Dan Koe 发出关于全力以赴与完成困难事务满足感的思考。

## 账号动态

### Cognition（@cognition）

**作者总结**

- 实测 Claude Opus 5.6 在 FrontierCode 2.0 得分 57.6%（领先此前第一 7.4 个百分点），Sonnet 5.6 得分 52.1%，两款模型现已在 Devin 上线并附公告链接。
- 面向使用 Devin Bots 的初创公司推出假期额度活动（截止 1 月 3 日）：每位工程师 $1,000，外加每人个人 Devin 账号 $1,000。

- **12-22 03:44** · [原帖](https://x.com/cognition/status/2135099163721240932)
  > Claude Opus 5.6 is the best coding model we’ve ever measured, and it isn’t close. It scores 57.6% on FrontierCode 2.0, 7.4 points ahead of the previous lead.
  >
  > Claude Sonnet 5.6 also sets a new standard on price performance with a score of 52.1%.
  >
  > Both are available now in Devin.

  Claude Opus 5.6 是我们评测过的最强的编程模型，且优势悬殊。它在 FrontierCode 2.0 上得分 57.6%，领先此前第一名 7.4 个百分点。Claude Sonnet 5.6 也以 52.1% 的得分树立了新的性价比标杆。两款模型现已在 Devin 中上线。

- **12-22 03:44** · [原帖](https://x.com/cognition/status/2135099165692866622) · [卡片]
  > Read more:

  了解更多：（卡片：Claude Opus 5.6 and Claude Sonnet 5.6 are now available in Devin | Devin，来自 devin.ai，链接：https://t.co/2ftCVRKNda）

- **12-22 02:46** · [原帖](https://x.com/cognition/status/2135084513458086000)
  > Apply here:
  > https://devin.ai/startups
  >
  > Already at a startup on Devin? Both budgets are automatically added to your accounts!
  >
  > Check your email for details.

  在此申请：https://devin.ai/startups。已经是使用 Devin 的初创公司？两笔预算已自动添加到你们的账号中！请查收邮件了解详情。

- **12-22 02:46** · [原帖](https://x.com/cognition/status/2135084510580785450)
  > Happy Holidays from Devin!
  >
  > We're offering startups $1,000 for every engineer, plus $1,000 for everybody’s personal Devin account. Available through January 3 every startup using Devin Bots.
  >
  > Not on Devin yet? Apply to the startup program, link in the reply 🦦🎄

  Devin 祝大家节日快乐！我们向初创公司提供每位工程师 1,000 美元额度，外加每人个人 Devin 账号 1,000 美元额度。即日起至 1 月 3 日面向所有使用 Devin Bots 的初创公司开放。还未使用 Devin？可申请初创计划，链接见回复。

### Devin Developers（@devindevelopers）

**作者总结**

- 介绍 Devin Outcomes：给出清晰目标与预算即可让 Devin 自主完成任务，并附博客链接与演示视频。
- 宣布 Claude Opus 5.6 与 Sonnet 5.6 在 FrontierCode 2.0 排名前二，今日已在 Devin Desktop 与 Devin CLI 上线。

- **12-22 08:24** · [原帖](https://x.com/devindevelopers/status/2135169578951135702) · [视频]
  > With Devin Outcomes, you give Devin a clear goal and a budget, and let it figure out the rest.
  >
  > https://devin.ai/blog/outcomes-and-budgets
  >
  > Here's how it works:

  使用 Devin Outcomes，你只需给 Devin 一个清晰的目标和预算，其余部分交给它自行解决。https://devin.ai/blog/outcomes-and-budgets 以下是具体工作方式：（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135169299069235200/img/JZXhEG-gOAeAJgOw.jpg）

- **12-22 03:45** · [原帖](https://x.com/devindevelopers/status/2135099446945894457) · [卡片]
  > Try Devin Desktop:

  体验 Devin Desktop：（卡片：Devin Desktop | Devin，链接：https://t.co/3GW52opXfI）

- **12-22 03:45** · [原帖](https://x.com/devindevelopers/status/2135099445393944689)
  > Claude Opus 5.6 and Claude Sonnet 5.6 are now the top two models on FrontierCode 2.0, our benchmark for real-world engineering tasks that grades mergeability and quality.
  >
  > Both are available today in Devin Desktop and Devin CLI!
  > 引用 Cognition @cognition：Claude Opus 5.6 is the best coding model we’ve ever measured, and it isn’t close. It scores 57.6% on FrontierCode 2.0, 7.4 points ahead of the previous lead. Claude Sonnet 5.6 also sets a new standard on price performance with a score of 52.1%. Both are available now in Devin.

  Claude Opus 5.6 和 Claude Sonnet 5.6 现已位列我们评估真实工程任务可合并性与质量的基准 FrontierCode 2.0 前两名。两款模型今日已在 Devin Desktop 和 Devin CLI 中上线！引用译文（Cognition）：Claude Opus 5.6 是我们评测过的最强编程模型，FrontierCode 2.0 得分 57.6%，领先此前第一名 7.4 个百分点；Sonnet 5.6 得分 52.1%；两款均已在 Devin 上线。

### OpenCode（@opencode）

**作者总结**

- 宣布 Opus 5.6 与 Sonnet 5.6 现已在 OpenCode 中上线。

- **12-22 04:38** · [原帖](https://x.com/opencode/status/2135112670953255207)
  > Opus 5.6 and Sonnet 5.6 now available in OpenCode

  Opus 5.6 和 Sonnet 5.6 现已在 OpenCode 中可用。

### Command Code（@CommandCodeAI）

**作者总结**

- 宣布 Claude Opus 5.6 与 Sonnet 5.6 均已在 Command Code 上线。
- 作为首发合作伙伴上线 @subquadratic 的 SubQ Savant 1.5（4M 上下文窗口、支持多模态、价格为 Haiku 5.5 的五分之一），限时半价并在 GOAT 赠送 $30 额度（3 倍用量）。

- **12-22 06:25** · [原帖](https://x.com/CommandCodeAI/status/2135139715829616697)
  > Claude Opus 5.6 & Sonnet 5.6 both live in Command Code.

  Claude Opus 5.6 与 Sonnet 5.6 均已在 Command Code 上线。

- **12-22 02:27** · [原帖](https://x.com/CommandCodeAI/status/2135079813677523017)
  > SubQ Savant 1.5 now live in Command Code.
  >
  > 50% off for limited time.
  > $30 credits in GOAT (3x usage).
  >
  > · 4M context window
  > · Multimodal support
  > · 5x cheaper than Haiku 5.5
  >
  > Available on all plans + MOAT members via API

  SubQ Savant 1.5 现已在 Command Code 上线。限时 5 折，GOAT 提供 30 美元额度（3 倍用量）。支持 4M 上下文窗口、多模态，价格比 Haiku 5.5 便宜 5 倍。所有套餐可用，MOAT 成员可通过 API 调用。

- **12-22 02:27** · [原帖](https://x.com/CommandCodeAI/status/2135079814776389731)
  > Congrats to the entire @subquadratic team for a great model ship. We're very excited to partner as day 0 launch partners. 🤝

  祝贺整个 @subquadratic 团队成功发布新模型。很高兴作为首发合作伙伴参与此次上线。

- **12-21 17:42** · [原帖](https://x.com/CommandCodeAI/status/2134947581814054938)
  > exciting new model launching tomorrow.

  明天将有一款令人期待的新模型上线。

### Anthropic（@AnthropicAI）

**作者总结**

- 公布对新内部前沿模型实施的 14 天 AI 自我改进“限速”试点（可用于安全等工作，但禁止用于构建更强模型），并发布 AI 改变自身研究的最新数据。
- 正式宣布 Claude Opus 5.6 与 Sonnet 5.6 发布，并发表模型对齐训练与效果评估方法的技术综述。

- **12-22 08:01** · [原帖](https://x.com/AnthropicAI/status/2135163825662177436) · [卡片]
  > We recently piloted a speed limit on AI self-improvement. For 14 days, a new internal frontier model could be used for safety and other work, but not for building more capable models.
  >
  > We’re sharing what we learned to inform other labs and policymakers.

  我们近期试点了一项针对 AI 自我改进的“限速”措施。在 14 天内，一款新的内部前沿模型可以用于安全及其他工作，但不得用于构建能力更强的模型。我们分享所得经验，供其他实验室和政策制定者参考。（卡片：Piloting a speed limit on AI self-improvement，来自 anthropic.com，链接：https://t.co/U1MrrPM92P）

- **12-22 08:01** · [原帖](https://x.com/AnthropicAI/status/2135163826941436372) · [卡片]
  > Our aim is to keep AI from improving itself faster than humans can understand and control it.
  >
  > That requires careful measurement and public transparency, so we’re also publishing updated data on how AI is changing research at Anthropic.

  我们的目标是防止 AI 自我改进的速度超过人类理解和控制的范围。这需要审慎衡量与公开透明，因此我们同时发布了关于 AI 如何改变 Anthropic 内部研究的最新数据。（卡片：How AI is changing AI research，来自 anthropic.com，链接：https://t.co/BtwhtvRJnG）

- **12-22 03:37** · [原帖](https://x.com/AnthropicAI/status/2135097431272693850) · [视频]
  > Claude Opus 5.6 and Sonnet 5.6 are here:
  > 引用 Claude @claudeai：Introducing Claude Opus 5.6 and Claude Sonnet 5.6, two much more intelligent models for coding, analysis, and design, with strong safeguards in high-risk areas.

  Claude Opus 5.6 与 Sonnet 5.6 正式到来。（视频 poster：https://pbs.twimg.com/media/HaFlp0zW8AAdUTS.jpg）引用译文（Claude）：隆重推出 Claude Opus 5.6 与 Claude Sonnet 5.6，两款在编程、分析与设计上更加智能的模型，并在高风险领域配备强有力的安全防护。

- **12-22 01:49** · [原帖](https://x.com/AnthropicAI/status/2135070130212159638) · [卡片]
  > We’re publishing technical overviews of how we train our models to be aligned, and how we evaluate the effectiveness of our alignment methods.
  >
  > Read more here:

  我们正在发布关于如何训练模型实现对齐以及如何评估对齐方法有效性的技术综述。点击此处阅读更多：（卡片：Sharing our current approach to aligning Claude，链接：https://t.co/VjTRBxjlR5）

### ClaudeDevs（@ClaudeDevs）

**作者总结**

- 说明 Opus 5.6 与 Sonnet 5.6 API 变更：thinking 摘要改为在每个思考块结束时返回（正文仍流式输出），并支持显示标题或 token 计数（beta）。
- 更新 Claude Code 的 `/doctor prompt-audit` 与 API 侧 `/claude-api migrate`、`prompt-audit`、`harness-audit`，并发布 Opus 5.5 与 5.6 同提示词对比指南。
- 宣布 Claude 3D Builds 在 Pro/Max/Ultra 开启 beta，并向 12 月 21 日 10am PT 前注册的合规 Pro/Max/Ultra/Team 账号提供至 1 月 3 日 4pm PT 最高 2 倍用量。

- **12-22 05:59** · [原帖](https://x.com/ClaudeDevs/status/2135133028045173113)
  > If you're building on the API with Opus 5.6 or Sonnet 5.6, thinking summaries now arrive when each thinking block finishes instead of streaming. Response text still streams.
  >
  > You can show titles or token counts (beta) so users see that Claude is working.

  如果你通过 API 使用 Opus 5.6 或 Sonnet 5.6，思考摘要现在会在每个思考块完成时返回，而非流式输出；回复正文仍为流式输出。你可以展示标题或 token 计数（beta），让用户知道 Claude 正在工作。

- **12-22 04:53** · [原帖](https://x.com/ClaudeDevs/status/2135116572239057194)
  > We also updated "/doctor prompt-audit" in the latest version of Claude Code! Run it on Opus 5.6 or Sonnet 5.6 to find instructions in your CLAUDE.md and skills that the new models don't need anymore.
  >
  > If you're building on the API, you can run:
  >
  > • /claude-api migrate to update your code for the new models
  > • /claude-api prompt-audit to find outdated instructions in your prompts
  > • /claude-api harness-audit to find workarounds your agent doesn't need anymore

  我们还在最新版 Claude Code 中更新了 `/doctor prompt-audit`！在 Opus 5.6 或 Sonnet 5.6 上运行它，可找出 `CLAUDE.md` 和 skills 中新模型已不再需要的指令。如果你基于 API 开发，还可以运行：`/claude-api migrate` 将代码迁移至新模型、`/claude-api prompt-audit` 排查提示词中过时的指令、`/claude-api harness-audit` 找出 agent 不再需要的变通写法。

- **12-22 04:53** · [原帖](https://x.com/ClaudeDevs/status/2135116570699657491)
  > You can hand Opus 5.6 bigger jobs once you give it the full problem and a way to check its own work.
  >
  > We wrote a guide that runs the same prompts on Opus 5.5 and 5.6 side by side, with what we learned about getting the most out of it.

  只要给出完整问题和自检方法，就可以把更大型的任务交给 Opus 5.6。我们撰写了一份指南，将相同的提示词并排在 Opus 5.5 与 5.6 上运行，分享如何充分发挥其能力的经验。

- **12-22 04:13** · [原帖](https://x.com/ClaudeDevs/status/2135106428486791660)
  > Claude 3D Builds is now in beta on Pro, Max, and Ultra. It works great with Opus 5.6 and Sonnet 5.6, thanks to their improved spatial skills.
  > 引用 Mike Krieger @mikeyk：We're launching a new kind of artifact today called 3D Builds. I've had a blast using it: my daughter asked for an football-shaped ocarina, so I designed it with Claude, printed it at home, and it actually sounds good (well, as good as I'm ever going to sound playing the

  Claude 3D Builds 现已在 Pro、Max 和 Ultra 上开启 beta。得益于空间能力提升，它与 Opus 5.6 和 Sonnet 5.6 搭配效果出色。引用译文（Mike Krieger，部分截断）：我们今天推出名为 3D Builds 的全新 artifact。我用起来非常开心：女儿想要一个橄榄球形状的陶笛，我用 Claude 设计并在家里打印出来，吹起来声音居然还不错。

- **12-22 03:45** · [原帖](https://x.com/ClaudeDevs/status/2135099285721289000) · [视频]
  > Happy holidays! We’re giving you up to 2x usage until Jan 3, 4pm PT ❄️
  >
  > You get it automatically if you’re on an eligible Pro, Max, Ultra or Team plan and your account was created before Dec 21, 10am PT. Have fun with Opus 5.6!
  >
  > Terms apply https://support.claude.com/en/articles/19096155

  节日快乐！即日起至太平洋时间 1 月 3 日下午 4 点，我们赠送最高 2 倍用量。只要你订阅了符合条件的 Pro、Max、Ultra 或 Team 套餐，且账号创建于太平洋时间 12 月 21 日上午 10 点之前，即可自动获得。尽情体验 Opus 5.6！适用相关条款：https://support.claude.com/en/articles/19096155（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135098807587336193/img/PJBC6Uvrt9eL85x8.jpg）

### Claude（@claudeai）

**作者总结**

- 正式发布 Claude Opus 5.6 与 Claude Sonnet 5.6，强调视觉与空间感知跃升以及高并发日常任务的稳定性提升。
- 展示两项早期实验：26 个字母在物理仿真中自学穿房间并竞速，以及 Opus 5.6 操控机械臂在白板“点格棋”中 30 局赢下 Opus 5.5 24 局。

- **12-22 06:47** · [原帖](https://x.com/claudeai/status/2135145195868155910)
  > Some early experiments with Claude Opus 5.6 and Claude Sonnet 5.6:
  >
  > 26 letters teach themselves to cross a room in a physics simulation, then they race. Built by @TylerNishida with Opus 5.6.

  Claude Opus 5.6 与 Claude Sonnet 5.6 的部分早期实验：26 个字母在物理仿真中自学穿越房间并展开竞速。由 @TylerNishida 使用 Opus 5.6 构建。

- **12-22 06:47** · [原帖](https://x.com/claudeai/status/2135145197570859121)
  > Claude Opus 5.6 takes on Opus 5.5 at dots and boxes, using a robot arm on a whiteboard at @Adom_Industries' electronics-prototyping lab. Opus 5.6 won 24 of 30 games.

  Claude Opus 5.6 在 @Adom_Industries 电子原型实验室用机械臂在白板上与 Opus 5.5 进行点格棋对决。Opus 5.6 在 30 局中赢下 24 局。

- **12-22 03:36** · [原帖](https://x.com/claudeai/status/2135097186740224220)
  > Opus 5.6 is a substantial improvement on Opus 5.5, particularly in vision and spatial awareness.
  >
  > Sonnet 5.6 also shows greatly improved intelligence compared to Sonnet 5.5, and is more dependable for high-volume work.

  Opus 5.6 相比 Opus 5.5 有大幅提升，尤其在视觉与空间感知方面。Sonnet 5.6 的智能水平相比 Sonnet 5.5 也有显著提高，在处理高用量任务时更加可靠。

- **12-22 03:36** · [原帖](https://x.com/claudeai/status/2135097185549070631) · [视频]
  > Introducing Claude Opus 5.6 and Claude Sonnet 5.6, two much more intelligent models for coding, analysis, and design, with strong safeguards in high-risk areas.

  隆重推出 Claude Opus 5.6 与 Claude Sonnet 5.6，两款在编程、分析与设计上更加智能的模型，并在高风险领域配备了强有力的安全防护。（视频 poster：https://pbs.twimg.com/media/HaFlp0zW8AAdUTS.jpg）

### Google Gemini（@GeminiApp）

**作者总结**

- 推出从其他 AI 应用导入记忆与聊天历史的功能，并给出三步操作指南（设置 -> Import memory to Gemini -> 复制提示词 -> 粘贴汇总并点击 Add memory）。

- **12-21 11:35** · [原帖](https://x.com/GeminiApp/status/2134855269050163462)
  > Bring your preferences, style, and the key things your old AI knows about you.
  >
  > 1. In Gemini, go to Settings → Import memory to Gemini
  > 2. Copy our suggested prompt into your other AI app
  > 3. Paste its summary back into Gemini and tap “Add memory.”

  把你的偏好、风格以及旧 AI 对你的关键了解一起带过来：1. 在 Gemini 中进入 Settings → Import memory to Gemini；2. 将我们提供的提示词复制到你的其他 AI 应用中；3. 将其返回的汇总粘贴回 Gemini 并点击“Add memory”。

- **12-21 11:35** · [原帖](https://x.com/GeminiApp/status/2134855153945903390) · [视频]
  > Moving to Gemini? You can bring your memories and chat history from another AI app with you. Here's how:

  打算迁往 Gemini？你可以把其他 AI 应用中的记忆和聊天历史一并带过来。操作方法如下：（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2134854394697183232/img/K0exOC6BctV4BXiv.jpg）

### Google DeepMind（@GoogleDeepMind）

**作者总结**

- 披露科学家在 @Antigravity 中使用 Gemini 模型开展癌症疫苗研究、追踪海洋野生动物，并加速了前 10 大高引开源仿真工具中的 9 个。
- 斯坦福物理学家兼 GDM 访问研究员 Patrick Hayden 教授借助 Gemini 解决了一个存在数十年的量子物理难题，并在 Lean 4 中完成证明的形式化验证。

- **12-21 22:11** · [原帖](https://x.com/GoogleDeepMind/status/2135015333853549007)
  > With Gemini, Stanford physicist and visiting Google DeepMind researcher Prof. Patrick Hayden was able to solve a decades-old quantum physics problem - and formally verified the proof in Lean 4.
  >
  > Watch more → https://youtube.com/watch?v=gDcIGyv1BKI

  借助 Gemini，斯坦福大学物理学家兼 Google DeepMind 访问研究员 Patrick Hayden 教授成功解决了一个存在数十年的量子物理难题，并在 Lean 4 中完成了证明的形式化验证。观看更多：https://youtube.com/watch?v=gDcIGyv1BKI

- **12-21 22:11** · [原帖](https://x.com/GoogleDeepMind/status/2135015329130844295) · [视频]
  > From cancer vaccine research and tracking ocean wildlife to speeding up 9 of the 10 most-cited open-source simulation tools, scientists are using Gemini models in @Antigravity to analyze data, write code, and speed up their work. 🧵

  从癌症疫苗研究、追踪海洋野生动物到加速前 10 大高引开源仿真工具中的 9 个，科学家们正在 @Antigravity 中使用 Gemini 模型分析数据、编写代码并加快科研进度。（视频 poster：https://pbs.twimg.com/tweet_video_thumb/HaEYcipWwAAokRE.jpg）

### Muse（@Muse）

**作者总结**

- 今日开始推出 Muse Network（允许用户自主选择连接对象与共享范围，让彼此的 Muse 协同处理排班、约会预订与学校接送冲突）。
- 同步推出 Shared Spaces（共享空间），支持与朋友、家人和同事共同维护旅行规划、采购清单与项目追踪器。

- **12-22 07:05** · [原帖](https://x.com/Muse/status/2135149566185890270) · [视频]
  > Shift happens.
  >
  > Muse Network lets your team’s Muses work out scheduling, so a last-minute shift change doesn’t slow down your business.

  排班总会变动。Muse Network 让团队成员的 Muse 协同处理排班，避免临时调班拖慢业务进度。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135119422746394624/img/ZHi7F-A0H9yp6Z7r.jpg）

- **12-22 06:05** · [原帖](https://x.com/Muse/status/2135134466599199001)
  > Leave the planning to your Muses.
  >
  > Muse Network lets your Muse team up with your partner's to settle date night details, from timing to reservations.

  把规划交给你们的 Muse。Muse Network 可让你的 Muse 与伴侣的 Muse 协同敲定约会之夜的时间与预订细节。

- **12-22 05:15** · [原帖](https://x.com/Muse/status/2135121884278583752)
  > Who’s on school pickup? Ask your Muses.
  >
  > Muse Network can catch a conflict and line up a fix with your partner's Muse, no back-and-forth required.

  谁去接孩子放学？问问你们的 Muse。Muse Network 能发现日程冲突，并直接与伴侣的 Muse 敲定解决方案，无需反复沟通。

- **12-22 05:00** · [原帖](https://x.com/Muse/status/2135118114207547806)
  > Introducing shared spaces on Muse. A place for plans you make together. 🎿
  >
  > From weekend trips to grocery lists, share the spaces you create with friends, family and colleagues so you can keep track of the details and update plans together.
  >
  > Starting to roll out today.

  隆重推出 Muse 共享空间（shared spaces），一个用来共同制定计划的地方。从周末出游到购物清单，可将你创建的空间分享给朋友、家人和同事，共同跟踪细节并更新计划。今日起陆续推送。

- **12-22 04:46** · [原帖](https://x.com/Muse/status/2135114649427116080)
  > Introducing Muse Network. Your Muse is now a team player. 🤝
  >
  > Connect with the people closest to you so your Muses can coordinate plans, manage household to-dos and share everyday updates. You choose who to connect with and what gets shared.
  >
  > Starting to roll out today.

  隆重推出 Muse Network，你的 Muse 现在成了团队协作者。与你最亲近的人连接，让彼此的 Muse 协调计划、管理家庭待办并共享日常动态。连接对象与共享内容均由你自行决定。今日起陆续推送。

- **12-22 04:30** · [原帖](https://x.com/Muse/status/2135110680948928753)
  > For the things you do together.
  >
  > The trip you’re planning, the meals you’re figuring out, the projects you’re working on… now you can share the spaces you create in Muse with the people you choose.

  为你与他人共同完成的事而生。无论是规划中的旅行、商议中的菜单，还是推进中的项目，现在都可以把你在 Muse 中创建的空间分享给你选定的人。

- **12-22 04:24** · [原帖](https://x.com/Muse/status/2135109266755444743)
  > Less passing plans back and forth. More making them happen. ✅
  >
  > Muse Network lets your Muses coordinate, while shared spaces gives you planners, lists and trackers to use together.
  >
  > Starting to roll out today.

  少一些来回传递计划，多一些把事办成。Muse Network 让彼此的 Muse 自动协调，shared spaces 提供可共同使用的规划器、清单和追踪器。今日起陆续推送。

### 歸藏(guizang.ai)（@op7418）

**作者总结**

- 跟进 OpenAI 面向合作伙伴发布的新前沿模型 GPT-Ada 及 OpenAI Voyager 计划，分享 Higgsfield 用 GPT-Ada 4 小时做出游戏的视频与 Blender 渲染评价。
- 置顶公布使用 6.3 Astra 37 小时持续模式与 20 亿 Token 制作的《雾隐山门》（整包 57M，已上 B站 AI 玩法平台 TOY 每周必玩），并补充运行过程中可随时干预且不破坏缓存命中率。
- 更新 Next Token 播客与文字版，讨论 6.3 Astra 与“许愿式编程”新范式。

- **12-22 00:26** · [原帖](https://x.com/op7418/status/2135049330910499119) · [视频]
  > GPT-Ada 的介绍：
  > 引用 歸藏(guizang.ai) @op7418：OpenAI 掀桌子了！发布了新模型 GPT-Ada ，看他们公布的案例，这模型太牛了，但是会先对合作伙伴开放，我们用不上。按照当前模型开放的时间来看，明年不管是上半年还是下半年，这个级别的模型是一定会向公众开放的。当然它在某些层面可能会有阉割，但即便如此也已经很离谱了。

  原文即中文。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135023447780843520/img/PgLuax96YGyCOd-5.jpg）

- **12-22 00:07** · [原帖](https://x.com/op7418/status/2135044586003419622) · [视频]
  > Higgsfield 用 OpenAI 新发布的 GPT Ada 模型，4 小时就做了一个这样的游戏

  原文即中文。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135030885397536768/img/-80b_BgCm7i5t67o.jpg）

- **12-21 22:51** · [原帖](https://x.com/op7418/status/2135025429916569838) · [视频]
  > 详情：
  > 引用 OpenAI @OpenAI：We are extending the frontier of AI beyond our lab with a new program, OpenAI Voyager, giving companies and researchers access to the next major leaps in AI capabilities to solve longstanding problems and achieve previously impossible results. The first model in this program is

  原文即中文。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135010920837566466/img/OVOMWxcmE-Lt-FuO.jpg）引用译文（OpenAI，部分截断）：我们正通过新计划 OpenAI Voyager 将 AI 前沿扩展到实验室之外，让企业与研究者接触下一代重大能力跃迁，以解决长期难题并达成以往无法实现的结果。该计划的首款模型是……

- **12-21 22:49** · [原帖](https://x.com/op7418/status/2135024760824176653) · [视频]
  > OpenAI 掀桌子了！
  >
  > 发布了新模型 GPT-Ada ，看他们公布的案例，这模型太牛了，但是会先对合作伙伴开放，我们用不上。
  >
  > 按照当前模型开放的时间来看，明年不管是上半年还是下半年，这个级别的模型是一定会向公众开放的。
  >
  > 当然它在某些层面可能会有阉割，但即便如此也已经很离谱了。
  >
  > 大家可以通过这个模型，畅想一下明年模型的能力。
  >
  > 看完这些案例感觉我现在做的都没意义，要贯彻大睡理论了。
  >
  > 物理或者是科学上的看不明白，但是他做那个游戏的精细程度真的很离谱。
  >
  > 在 Blender 里渲染的那个视频真实感太强了，车里的每个零件建模的建模都有，还有光线和雨滴的表现，很强。

  原文即中文。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135023447780843520/img/PgLuax96YGyCOd-5.jpg）

- **12-21 20:36** · [原帖](https://x.com/op7418/status/2134991311862374639) · [视频]
  > 感觉很多人是不是不知道，6.3 Astra 的持续模式即使在运行过程中，也是可以去干预的。
  >
  > 不用担心因为干预导致它的生成质量下降或者出现其他问题，它相当稳定，甚至你都不会破坏它的缓存命中率。
  >
  > 原因是今天我发的这个 37 小时持续模式做的游戏，有朋友问是不是刚开始得准备一个非常详细的提示词才行。
  >
  > 我说其实完全不用，我刚开始就给了它一个相对模糊的指令，语音输入了大概七八行字它就开始干了。
  >
  > 在干的过程中它会输出当前的一些进展。
  >
  > 或者说你刚开始就可以让它阶段性地暴露可玩链接，一直启动着服务，这样你就可以时不时过来看一眼当前进度。
  >
  > 如果你发现它跑偏了或者在做无用功，就可以及时给它新的指令，或者去纠正它。
  > 引用 歸藏(guizang.ai) @op7418：6.3 Astra、37 小时持续模式、20 亿 Token 做的游戏《雾隐山门》 包含 108 种初始武器和绝招组合，27 个独立的地图关卡、5 个难度、21 种道决、3 个二阶段 Boss Three.js + WebGL 2 + 手写 GLSL + Web Audio，整包 57M https://wuyin-shanmen.op7418.chatgpt.site

  原文即中文。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2134840802262351872/img/nwwYuVechEJSutEP.jpg）

- **12-21 19:12** · [原帖](https://x.com/op7418/status/2134970182326210934)
  > 感谢 B站，上他们的 AI 玩法平台 TOY 的每周必玩了
  > 引用 歸藏(guizang.ai) @op7418：6.3 Astra、37 小时持续模式、20 亿 Token 做的游戏《雾隐山门》 包含 108 种初始武器和绝招组合，27 个独立的地图关卡、5 个难度、21 种道决、3 个二阶段 Boss Three.js + WebGL 2 + 手写 GLSL + Web Audio，整包 57M https://wuyin-shanmen.op7418.chatgpt.site

  原文即中文。

- **12-21 12:24** · [原帖](https://x.com/op7418/status/2134867677437198793)
  > 文章版本在这里：
  > 引用 Next Token｜词元之外 @nexttokentv：文章 Astra 6.3 开启许愿编程新时代，释放野心从 Build 到 Sell 这期的播客我们聊许愿式编程聊得很深，我特地把里面的核心内容整理出来，方便大家理解。

  原文即中文。

- **12-21 12:24** · [原帖](https://x.com/op7418/status/2134867621145370883)
  > 这一期的 Next Token 播客更新了
  >
  > 我们聊了非常多关于 6.3 Astra 以及它带来的变化，还有我们几个人在实践过程中发现的一些小技巧
  >
  > 还有就是如何迎接大许愿时代的到来
  > 引用 Next Token｜词元之外 @nexttokentv：世界已经进入许愿式编程的新时代了 什么是许愿式编程以及如何迎接这种新范式呢？这期我们聊了2个小时 给你一个全面的回答 https://youtube.com/watch?v=ux5dMCPlfpg

  原文即中文。

- **12-21 10:38** · [原帖](https://x.com/op7418/status/2134840940666003521) · 置顶 · [视频]
  > 6.3 Astra、37 小时持续模式、20 亿 Token 做的游戏《雾隐山门》
  >
  > 包含 108 种初始武器和绝招组合，27 个独立的地图关卡、5 个难度、21 种道决、3 个二阶段 Boss
  >
  > Three.js + WebGL 2 + 手写 GLSL + Web Audio，整包 57M
  >
  > https://wuyin-shanmen.op7418.chatgpt.site

  原文即中文。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2134840802262351872/img/nwwYuVechEJSutEP.jpg）

### 宝玉（@dotey）

**作者总结**

- 发布 2 篇长帖：摘译 Boris Cherny《我们正在进入软件奇点》，以及详细解读 Claude Opus 5.6 与 Sonnet 5.6 的定价、安全降级、FrontierCode 2.0 跑分与视觉空间升级。
- 集中分享 Opus 5.6 与 Claude 3D Builds 案例：3D 滑板、8–12 小时代码生成创意视频、500 座城市雪花球、鹈鹕骑自行车，以及 Claude Code `/letter` 领取贴纸彩蛋。

- **12-22 08:16** · [原帖](https://x.com/dotey/status/2135167469924872431) · [长帖全文（HTML）](long/2135167469924872431.html)
  > 摘译 Boris Cherny《我们正在进入软件奇点》：执行交由 Claude 后，瓶颈正从写代码转向厘清产品问题与想象力，软件制造速度已超过规划速度。

- **12-22 06:10** · [原帖](https://x.com/dotey/status/2135135765042725138) · [视频]
  > 这个 Claude 开发的 3D 滑板做的不错：
  >
  > https://claude.ai/artifact/Ad1AgixsAzWAp4y6p6zkCA
  > 引用 brandon galang @brandongalang：Sonnet 5.6 and Opus 5.6 are available to the public today. They both meaningfully push on the pareto frontier, offering even more performance for the price. True workhorse models. Both models meaningfully advance Claude's visual and 3D understanding. This was created fully in

  原文即中文。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135105623331405824/img/jF__wVM5jgV9DpBG.jpg）引用译文（brandon galang，部分截断）：Sonnet 5.6 与 Opus 5.6 今日面向公众上线，两者都显著推进了帕累托前沿，性价比更高，是真正的主力模型，显著提升了 Claude 的视觉与 3D 理解能力。

- **12-22 05:48** · [原帖](https://x.com/dotey/status/2135130282621595914) · [视频]
  > Opus 5.6 用代码做的创意视频案例
  > 引用 lucas g @DaLucasGonzalez：The code to video capabilities of Opus 5.6 are pretty unbelievable. It's very fun to play with and the creativity is also so so good Here are short samples of the fidelity you can get by telling it to keep improving. These are from high level queries and 8-12h of code + 3d

  原文即中文。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135109916662616064/img/Arx5z1_bwQWqq6c5.jpg）引用译文（lucas g，部分截断）：Opus 5.6 的代码生成视频能力令人难以置信，创意也极佳。以下是让它不断改进后可达到的保真度短片示例，来自高层指令和 8–12 小时的代码 + 3D 工作。

- **12-22 05:19** · [原帖](https://x.com/dotey/status/2135123061703688455) · [视频]
  > 很有创意的 Opus 5.6 项目，首先用 3D 模型还原城市，然后通过雪花球，从一个城市切换到另一个城市。
  >
  > 刚开始旧金山的建筑物的建模质量相当高，后面就审美疲劳了，而且建模也过于粗糙。
  > 引用 edwin @edwinarbus：Opus 5.6 built mini-models of 500 cities as snow globes, and nested them within one another. They are all fully explorable environments (this is a screen recording!). 5.6 is incredibly creative and detailed. It coded up each snow globe with its own style and material! Tokyo is

  原文即中文。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135109977450950656/img/Sb3pjEzsLIJLwWtT.jpg）引用译文（edwin，部分截断）：Opus 5.6 构建了 500 座城市的迷你雪花球模型并彼此嵌套，均为完全可探索环境，还为每个雪花球编写了独特风格与材质。

- **12-22 04:43** · [原帖](https://x.com/dotey/status/2135114055119769848) · [视频]
  > Claude 新添加了 3D 建模工具，直接在 Claude 上就可以用，可以输入照片或者提示词生成调整。
  >
  > https://claude.ai/new/3d-builds
  > 引用 mark @markletree：We just launched Claude 3D Builds in beta. I one-shotted @simonw's pelican on a bicycle as a real 3D print. Here’s how it went:

  原文即中文。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135098514237722624/img/4CPWab-aCZhURDyL.jpg）引用译文（mark）：我们刚推出 Claude 3D Builds beta，我一次成型把 @simonw 的骑车鹈鹕做成了真实 3D 打印成品。

- **12-22 04:22** · [原帖](https://x.com/dotey/status/2135108731801100329)
  > Claude Code 送贴纸，在 Claude CLI （Desktop 好像不行），更新到最新版本，输入 /letter，按照提示（先输入回车，然后按 s ），可以打开个网页输入地址就可以。

  原文即中文。

- **12-22 04:14** · [原帖](https://x.com/dotey/status/2135106621420548388) · [视频]
  > Opus 5.6 做的鹈鹕骑自行车不错
  >
  > 提示词：
  > "A pelican riding a bicycle. Take it as far as it can possibly go."
  >
  > 加上 Blender 之类的工具配合

  原文即中文。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135100249622691840/img/-Zwm7FojHKHNn7dJ.jpg）

- **12-22 03:57** · [原帖](https://x.com/dotey/status/2135102325597598023) · [长帖全文（HTML）](long/2135102325597598023.html)
  > 详细解读 Claude Opus 5.6 与 Sonnet 5.6：定价不变、密码学/预训练自动降级至 5.5、FrontierCode 2.0 分别 57.6%/52.1%、强制开启思考模式及假期最高 2 倍额度。

### 小互（@xiaohu）

**作者总结**

- 跟进 Claude Opus 5.6 与 Sonnet 5.6 发布：转引 16 组官方实测指南、指出编程评测中档得分从 31% 跃升至 56% 且高档约三分之一成本追平 GPT-6.3 Astra，以及 1 月 3 日前付费套餐 2 倍用量与重置卡。
- 报道 OpenAI 通过 Voyager 计划向少数企业提供内部前沿模型 GPT-Ada（报道称费用高达九位数，Anthropic 亦有类似计划），并推荐 ChatGPT Intelligent UI（Markdown + JSX）技术方案。

- **12-22 07:56** · [原帖](https://x.com/xiaohu/status/2135162406213234912) · [卡片]
  > Opus 5.6 官方实战指南：16 组实测讲透新用法

  原文即中文。（卡片：别再一步步教 Opus 5.6：Anthropic 官方 16 组实测与新用法，链接：https://t.co/M8FU9I1iDM）

- **12-22 07:07** · [原帖](https://x.com/xiaohu/status/2135150186699907545)
  > 1月3日前
  > 所有的Pro、Max、Ultra 或 Team 套餐用量
  >
  > 在现有基础上翻2倍
  >
  > 而且还送了一次重置卡🫡
  > 引用 小互 @xiaohu：Anthropic 发布 Claude Opus 5.6 与 Sonnet 5.6：视觉和空间能力大涨，价格不变 Opus 5.6 用高档就追平 GPT-6.3 Astra 的最高分，成本约三分之一；编程评测中档得分从 31% 跳到 56%。Sonnet 5.6 负责量大的日常活，做得更稳，回答更清楚好读，免费账号也能用上接近前沿水平的模型。

  原文即中文。

- **12-22 07:01** · [原帖](https://x.com/xiaohu/status/2135148665333576030) · [卡片]
  > Anthropic 发布 Claude Opus 5.6 与 Sonnet 5.6：
  >
  > 视觉和空间能力大涨，价格不变
  >
  > Opus 5.6 用高档就追平 GPT-6.3 Astra 的最高分，成本约三分之一；编程评测中档得分从 31% 跳到 56%。
  >
  > Sonnet 5.6 负责量大的日常活，做得更稳，回答更清楚好读，免费账号也能用上接近前沿水平的模型。

  原文即中文。（卡片：Claude Opus 5.6 与 Sonnet 5.6 发布：价格不变，免费版默认 Sonnet 5.6，来自 xiaohu.ai，链接：https://t.co/vkQq45viYb）

- **12-21 23:18** · [原帖](https://x.com/xiaohu/status/2135032214551437584) · [卡片]
  > 报道原文：

  原文即中文。（卡片：SCOOP: OpenAI, Anthropic float multi-million dollar deals for unreleased frontier AI，链接：https://t.co/0o3yVA6iJK）

- **12-21 23:18** · [原帖](https://x.com/xiaohu/status/2135032206506741942) · [视频]
  > OpenAI 发布 GPT-ADA 超级前沿模型
  >
  > 一款能够设计芯片和操控机器人的内部新型高端模型
  >
  > 普通公众无法使用它
  >
  > OpenAI 只通过一项名为 Voyager 的计划，优先向一小部分企业提供 GPT-Ada
  >
  > 但据报道这些企业将会支付一大笔费用获得优先使用权，数额高达九位数！
  >
  > 而Anthropic也在实施这项计划😳
  >
  > 这意味着通过支付高昂费用，一些企业将会获得超级智能从而领先其他竞争对手一大步！
  >
  > 这开创了一个全新的竞争模式😱

  原文即中文。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135031580863422464/img/WX3u88YvsI0LxHW5.jpg）

- **12-21 22:53** · [原帖](https://x.com/xiaohu/status/2135025914178420970) · [卡片]
  > 推荐你们看看这个
  >
  > OpenAI 公开 ChatGPT Intelligent UI 技术方案：
  >
  > 不让模型写 HTML，改用 Markdown + JSX

  原文即中文。（卡片：ChatGPT Intelligent UI 怎么造：编译器、运行时、渲染器三件套，链接：https://t.co/PoLrxsnRwI）

### Varun Mohan（@_mohansolo）

**作者总结**

- 宣布今日在 Android 与 iOS 推出 Antigravity 移动端应用，支持管理远程 Agent 与远程控制，并附公告博客卡片与演示视频。

- **12-22 01:58** · [原帖](https://x.com/_mohansolo/status/2135072491613610149) · [卡片]
  > More details in announcement:

  公告中有更多详情：（卡片：Introducing Google Antigravity on Android and iOS | Google Antigravity Blog，链接：https://t.co/dm5MD3vjqN）

- **12-22 01:58** · [原帖](https://x.com/_mohansolo/status/2135072489416048738) · [视频]
  > Launching the Antigravity mobile app on both Android and iOS today. It's been a pleasure to use for both managing remote agents and remote control.
  >
  > We know you've been waiting so please try and let us know what you think!
  >
  > Swarming has never been easier 🚀

  今天在 Android 和 iOS 双端发布 Antigravity 移动端应用。无论是管理远程 Agent 还是远程控制，体验都非常顺畅。我们知道大家期待已久，欢迎试用并告诉我们你的反馈！swarm 协同从未如此轻松。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135071395302313985/img/wpWdCyW_CPfUH1U5.jpg）

### Kevin Hou（@kevinhou22）

**作者总结**

- 预告并庆祝 Antigravity 移动端应用正式上线，称 Agent 现在可以随时随地工作。

- **12-22 08:08** · [原帖](https://x.com/kevinhou22/status/2135165462283767962)
  > antigravity agents can now work from wherever you want 🏔️
  >
  > antigravity mobile app now available

  Antigravity Agent 现在可以从你想的任何地方工作了。Antigravity 移动端应用现已上线。

- **12-21 17:19** · [原帖](https://x.com/kevinhou22/status/2134941806366490780)
  > Antigravity doing everything, everywhere, all the time

  Antigravity 随时随地处理一切。

### Alexandr Wang（@alexandr_wang）

**作者总结**

- 密集发布并转引 Muse Network 与 Muse Shared Spaces 上线消息，附 about.fb.com 官方公告及演示视频。
- 转发 Similarweb 展示的 Muse 9 月上线以来日流量增长图，以及 Muse Realtime Voice 1.0 在 EQ Arena 幽默与调情榜单居首（82.1% / 81%）和 Glimmer 1.5 30B 的好评。

- **12-22 04:43** · [原帖](https://x.com/alexandr_wang/status/2135113878472101908) · [视频]
  > backrooms are better with friends
  > build and share spaces in muse.
  > 引用 Muse @Muse：For the things you do together. The trip you’re planning, the meals you’re figuring out, the projects you’re working on… now you can share the spaces you create in Muse with the people you choose.

  有朋友的幕后协作才更有趣，在 Muse 中构建并分享空间吧。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135113773392236544/img/YmHC1YjF1ZyrfsI-.jpg）引用译文（Muse）：为你与他人共同完成的事而生，无论是旅行规划、菜单商议还是推进中的项目，现在都可以把 Muse 空间分享给你选定的人。

- **12-22 04:42** · [原帖](https://x.com/alexandr_wang/status/2135113634695270555) · [视频]
  > connections really are all around. just ask muse.
  > 引用 Muse @Muse：Less passing plans back and forth. More making them happen. ✅ Muse Network lets your Muses coordinate, while shared spaces gives you planners, lists and trackers to use together. Starting to roll out today.

  连接确实无处不在，尽管问 Muse。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135113550028840960/img/F66QKXf3wD9PWsSO.jpg）引用译文（Muse）：少些来回传递计划，多些付诸行动。Muse Network 让彼此的 Muse 协同，shared spaces 提供共同使用的规划器、清单与追踪器，今日起陆续推送。

- **12-22 04:18** · [原帖](https://x.com/alexandr_wang/status/2135107755161850114) · [视频]
  > 🚨 MUSE LAUNCH ALERT 🚨
  >
  > we’re also launching muse shared spaces!
  >
  > collaborate with friends on spaces to make all the annoying planning details you don’t wanna deal with easier.

  Muse 发布提醒：我们同时推出 Muse Shared Spaces！在空间里与朋友协作，让那些不想应付的繁琐规划细节变得轻松。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135107618213433344/img/h7k_mPSxNT5HmR5B.jpg）

- **12-22 04:17** · [原帖](https://x.com/alexandr_wang/status/2135107362432143592) · [视频]
  > 🚨 MUSE LAUNCH ALERT 🚨
  >
  > muse 🤝 muse
  >
  > we’re launching muse network! connect your muses to get things done together.
  >
  > you choose who to connect with and what to share and approve all interactions.

  Muse 发布提醒：我们正式推出 Muse Network！连接彼此的 Muse 一起把事情办成。由你决定与谁连接、共享什么内容，并审批所有交互。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135107188829925376/img/btgcR2xWZ9n2UaNv.jpg）

- **12-22 04:17** · [原帖](https://x.com/alexandr_wang/status/2135107364109877619) · [卡片]
  > Read more here:

  在此阅读更多：（卡片：Muse Network: Connect Your Muses and Get More Done Together，来自 about.fb.com，链接：https://t.co/APVCOatETV）

- **12-22 01:09** · [原帖](https://x.com/alexandr_wang/status/2135059993686593881)
  > 📈
  > 引用 Similarweb @Similarweb：@Muse's daily traffic growth since its launch in September

  转发 Similarweb 图表，展示 @Muse 自 9 月上线以来的日流量增长趋势。

- **12-21 16:55** · [原帖](https://x.com/alexandr_wang/status/2134935744833593477)
  > lots of great evals for muse realtime voice 1.0!
  > 引用 Liva AI / EQ Arena @liva_ai：Muse Realtime Voice 1.0 by @AIatMeta took #1 on EQ Arena's Humor & Banter at 82.1% and Flirting at 81%. Our benchmarks measure whether models recognize humor and flirting in real human conversations and respond appropriately to the context, important capabilities for AI

  Muse Realtime Voice 1.0 获得了许多出色的评测成绩！引用译文（Liva AI / EQ Arena）：@AIatMeta 的 Muse Realtime Voice 1.0 在 EQ Arena 幽默与调侃（82.1%）及调情（81%）榜单均位列第一。

- **12-21 16:55** · [原帖](https://x.com/alexandr_wang/status/2134935663749599254)
  > check out muse glimmer 1.5!
  > 引用 Ryan Shrout @ryanshrout：I'm finishing up a story on the new @AIatMeta Glimmer 1.5 30B model, but DAMN this thing is impressive on intelligence AND performance/capacity. @alexandr_wang and the team has done wonders to turn around the story at Meta... More soon from @Signal_65 PINNACLE testing!

  来看看 Muse Glimmer 1.5！引用译文（Ryan Shrout）：我正在撰写 @AIatMeta 新 Glimmer 1.5 30B 模型的报道，它在智能与性能容量上都令人印象深刻，更多来自 @Signal_65 PINNACLE 测试的数据即将发布。

### Google Antigravity（@antigravity）

**作者总结**

- 发布原生 Google Antigravity 移动应用（Android 与 iOS），支持免电脑启动远程 Agent，或配对桌面版与 CLI 实时查看进度、审阅计划/diff 并即时干预，同时附 Google Play 下载链接。

- **12-22 01:56** · [原帖](https://x.com/antigravity/status/2135071849931559109) · [视频]
  > The native Google Antigravity mobile app is rolling out today on Android and iOS, giving you a mission control to build and manage agents from anywhere.
  >
  > Kick off remote agents with no laptop required, or pair with Antigravity on desktop and CLI to watch live progress, review plans and diffs, and steer agents in real time.

  原生 Google Antigravity 移动应用今日起在 Android 和 iOS 上线，让你随时随地拥有构建与管理 Agent 的任务控制中心。无需笔记本即可启动远程 Agent，也可与桌面端和 CLI 版 Antigravity 配对，实时查看进度、审阅计划与 diff 并即时操控 Agent。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135071661653364736/img/r7rlImylVau-X6o5.jpg）

- **12-22 01:56** · [原帖](https://x.com/antigravity/status/2135071851307212970)
  > Download Android on Google Play
  > https://play.google.com/store/apps/details?id=com.google.android.apps.antigravity

  在 Google Play 下载 Android 版：https://play.google.com/store/apps/details?id=com.google.android.apps.antigravity

### 向阳乔木（@vista8）

**作者总结**

- 分享火山引擎 FORCE 大会所见 Seedance 2.6 两部短片：《寻找李连杰》（字节合作）与许宏宇导演的真人+AI 混制《此刻》，以及对 OpenAI 进入 RSI 的感叹。
- 推进自研产品与玩法：用 Sip + DS 4.1 flash 生成周报论文速览、展示 Sip 内置 Code2Video 模版（Astra 6.3 画黑洞）、将三消小游戏上架 TapTap 网页版、分享 21st.dev 86 个 shadcn 动效库与 Vibe Gaming 钓鱼片段。

- **12-22 00:59** · [原帖](https://x.com/vista8/status/2135057636945248481)
  > 本周热门 AI 论文概要速览。
  >
  > 来源于 NLP Newsletter (Elvis)，通过 Sip + DS 4.1 flash 生成。

  原文即中文。

- **12-22 00:30** · [原帖](https://x.com/vista8/status/2135050350482825296) · [卡片]
  > 网址

  原文即中文。（卡片：86 shadcn Motion Registries | 21st，来自 21st.dev，链接：https://t.co/kKRRESmTVv）

- **12-22 00:30** · [原帖](https://x.com/vista8/status/2135050296141439353)
  > 产品做完，按钮没按压反馈，动效不精致。
  >
  > 可以去这个网站找 Star 多的动效库看看。
  >
  > 不用注册，如注册后引导付费，跳过选继续免费用就行。
  >
  > 网址见评论区

  原文即中文。

- **12-21 22:57** · [原帖](https://x.com/vista8/status/2135026827941085584)
  > 完了，OpenAI 彻底 RSI 了。

  原文即中文。

- **12-21 20:28** · [原帖](https://x.com/vista8/status/2134989424907985342) · [视频]
  > 第二个是许宏宇导演的《此刻》，真人实拍 + AI 混制。
  >
  > 让龙、后羿、麒麟、鲲这些只活在上古传说里的神兽落到今天的广州、重庆和香港，两位演员在影棚完成表演，背景、城市与神兽交给 Seedance 2.6 生成。

  原文即中文。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2134988168319631361/img/IR9cJN6ZITpb3KOf.jpg）

- **12-21 20:18** · [原帖](https://x.com/vista8/status/2134986813882405286) · [视频]
  > 上周去上海参加火山引擎 FORCE 大会，现场大屏看了几条 Seedance 2.6 演示片，大受震撼！
  >
  > 第一个是字节跟李连杰合作用  Seedance 2.6 做的 AI 短片《寻找李连杰》。
  >
  > 让李连杰本人形象与许正阳、陈真、方世玉、张三丰等经典角色同时出现，上演一场“自己与自己”的功夫对决。
  >
  > 从《中南海保镖》、《精武门》、《方世玉》到《太极张三丰》，满屏回忆杀。

  原文即中文。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2134965584962166784/img/yEyNgNYWLPENAMyj.jpg）

- **12-21 18:15** · [原帖](https://x.com/vista8/status/2134955977023873310) · [视频]
  > Sip 内置了大量 Code2Video 模版，能把任意一篇文章变成科普视频。
  >
  > 内置 ChatGPT 的 Oauth登录，花费套餐额度生图、生视频。
  >
  > 不得不说 Astra 6.3 做这种东西是有点厉害，竟然能黑洞画的这么好。

  原文即中文。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2134955095456616448/img/ZBdTiCu7g7CnHHIu.jpg）

- **12-21 17:22** · [原帖](https://x.com/vista8/status/2134942546044534877) · [视频]
  > 把三消小游戏上架到 TapTap 了，打开网页就能玩。
  >
  > https://play.taptap.com/p/p7h8uv-whale-tides

  原文即中文。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2134942366373220353/img/_LctqNcHaoqe641N.jpg）

- **12-21 16:52** · [原帖](https://x.com/vista8/status/2134935085925458219)
  > Vibe Gaming 一个钓鱼游戏的 xQc 时刻

  原文即中文。

### Addy Osmani（@addyosmani）

**作者总结**

- 转发 Claude Code 至 1 月 3 日提供最高 2 倍用量的节日福利，鼓励开发者用假期试用 Opus 5.6 或 Sonnet 5.6。
- 点评 Opus 5.6 最突出之处在于自主检查结果以及 3D/草图转应用等视觉能力大幅提升。

- **12-22 04:51** · [原帖](https://x.com/addyosmani/status/2135115847068946873) · [视频]
  > You've got up to 2x usage in Claude Code til Jan 3!
  >
  > The break is a great time to finally build that fun thing you keep putting off. Try it with Opus 5.6 or Sonnet 5.6!
  > 引用 ClaudeDevs @ClaudeDevs：Happy holidays! We’re giving you up to 2x usage until Jan 3, 4pm PT ❄️ You get it automatically if you’re on an eligible Pro, Max, Ultra or Team plan and your account was created before Dec 21, 10am PT. Have fun with Opus 5.6! Terms apply https://support.claude.com/en/articles/19096155

  1 月 3 日前你在 Claude Code 中可享受最高 2 倍用量！趁假期把一直拖着的有趣项目做出来吧，欢迎用 Opus 5.6 或 Sonnet 5.6 试试看！（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135098807587336193/img/PJBC6Uvrt9eL85x8.jpg）引用译文（ClaudeDevs）：节日快乐，截止太平洋时间 1 月 3 日下午 4 点向符合条件的现有 Pro/Max/Ultra/Team 账号自动赠送最高 2 倍用量。

- **12-22 03:41** · [原帖](https://x.com/addyosmani/status/2135098444289307101) · [视频]
  > Opus 5.6 and Sonnet 5.6 are out! Both are much smarter at coding, analysis and design.
  >
  > What I like most about our new Opus is how much it checks its own work. Give it a whole problem and a way to test the result, then let it run. It's also a big step up on anything visual, like 3D scenes or turning a sketch into an app.
  >
  > Can't wait to see what you build over the break!
  > 引用 Claude @claudeai：Introducing Claude Opus 5.6 and Claude Sonnet 5.6, two much more intelligent models for coding, analysis, and design, with strong safeguards in high-risk areas.

  Opus 5.6 和 Sonnet 5.6 发布了！两者在编程、分析与设计方面都更聪明。我最喜欢新版 Opus 的一点是它非常善于自检工作：把完整问题和验证方式交给它，然后让它去跑。它在视觉任务上也有巨大进步，比如 3D 场景或把草图变成应用。期待看到大家在假期做出的作品！（视频 poster：https://pbs.twimg.com/media/HaFlp0zW8AAdUTS.jpg）引用译文（Claude）：隆重推出 Claude Opus 5.6 与 Claude Sonnet 5.6，两款在编程、分析与设计上更加智能的模型，并在高风险领域配备强有力的安全防护。

### Katelyn Lesse（@katelyn_lesse）

**作者总结**

- 分享 Hebbia 审查贷款文档案例：同样单价下，Opus 5.6 发现了公司备案文件与贷款协议之间的不一致，而 Opus 5.5 遗漏了该问题。
- 预告与 @lexfridman 讨论团队如何让 Claude API 更快更高效（包括在不中断全部 token 服务的情况下将其迁移至 Rust）。

- **12-22 04:09** · [原帖](https://x.com/katelyn_lesse/status/2135105342841253889)
  > the 5.6 models are a real step up from 5.5, at the same price per token.
  >
  > tip: if your agents read a lot of docs, try Opus 5.6!
  >
  > hebbia had both review a loan. opus 5.6 caught where the company’s filings didn’t match the loan agreement, and opus 5.5 missed it

  5.6 系列模型在相同每 token 单价下相比 5.5 有了实打实的提升。提示：如果你的 agent 需要阅读大量文档，试试 Opus 5.6！Hebbia 让两款模型同时审查一份贷款文件，Opus 5.6 找出了公司备案文件与贷款协议不符的地方，而 Opus 5.5 漏掉了。

- **12-22 04:07** · [原帖](https://x.com/katelyn_lesse/status/2135104878305300983) · [视频]
  > Opus 5.6 and Sonnet 5.6 are here! 💙
  >
  > I got to chat with @lexfridman about how our team has made the API behind these models faster & more efficient. my favorite example was migrating it to Rust while serving all of claude's tokens

  Opus 5.6 与 Sonnet 5.6 正式到来！我和 @lexfridman 聊了我们团队如何让这些模型背后的 API 更快、更高效，我最喜欢的例子是在承载 Claude 全部 token 流量的同时将其迁移到了 Rust。（视频 poster：https://pbs.twimg.com/amplify_video_thumb/2135104457666949120/img/uG4zZ8zRVFjjxxXh.jpg）

### Dan Koe（@thedankoe）

**作者总结**

- 提出关于“上一次全力以赴是什么时候”以及完成困难事项后深层满足感的反思。

- **12-21 23:57** · [原帖](https://x.com/thedankoe/status/2135041875320971382)
  > Genuinely, when was the last time you gave something your all?
  >
  > When was the last time you felt the deep satisfaction that comes from seeing something difficult through to the end?
  >
  > Most people, sadly, can't answer this question.

  说真的，你上一次对某件事全力以赴是什么时候？上一次因把一件困难的事坚持到底而感到深层满足又是什么时候？遗憾的是，大多数人回答不上这个问题。

## 今日静默账号（最近 24 小时无新帖）

- @karpathy — 最近 24 小时无新帖

## 抓取失败

- 无。22 个账号均成功抓取。
