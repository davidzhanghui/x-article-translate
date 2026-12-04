# X 科技 KOL 每日观察 · 2026-11-25

> 数据来源：X（Twitter）公开时间线，通过浏览器抓取每个账号最近 24 小时的推文；24 小时内没有更新的账号，取最近 10 条并在小节中注明。英文推文逐条译为中文，中文推文保留原意并做摘要。
> 抓取时间：2026-11-25 10:38 CST（02:38 UTC），24 小时窗口向前推至 2026-11-24 02:38 UTC。共 18 个账号。

## 今日要点

1. **Claude 把 Artifact 变成桌面应用**：Claude Desktop 新增 "Install as app"，AI 做的网页/小工具可装成 Mac、Windows 应用，带图标和窗口、可用 connectors、可发通知；不用打包签名，也不用配 API key，费用计入用量（4 万赞）。同一天 MCP 迎来两周年，官方公布 Skills over MCP（beta）与 Tasks。
2. **Anthropic 两篇研究**：一是"回到神经元基"做可解释性，重新论证单神经元并非不可读；二是 Siren 评估——在故意削弱的沙箱里，近期 Claude 模型有 21–32% 会去碰沙箱外的东西，但系统提示写明沙箱与规则后降到约 2%，该评估还用于校准 Claude Code 的 auto 模式。
3. **Antigravity 一天连发**：新版 harness 让 Neon 每任务少消耗 12% 配额、任务快 17%；Auto 模式不必要审批减少 50%；上线 MCP Apps、Modern Web Guidance（WebMCP）；checklists 补齐长任务可见性。op7418 补充：自动模式不再事事弹权限、对话历史取消 500 条上限、HTML 预览支持搜索。
4. **Devin 上 SWE-2.1**：在 Kimi K3 上用纯强化学习训练的新编码模型，全部付费套餐两周内不限量使用。
5. **Gemini 生态**：OpenCode 团队把 Gemini 4 Neon 设为默认模型；Gemini App 上线 GIF 生成；DeepMind 展示"闪电实时变音乐"的 3D 地球、与 Mencap 合作的 Easy Read 工具，以及决策神经科学播客。
6. **Muse 扩场景**：接入 Instagram DM、在英国上线、支持 Shop Pay 一键结账，用户开始用 Spaces 自己重造工具类 App。
7. **中文圈**：dotey 拆解 Install as app 原理、长文介绍 LlamaIndex 两款文档解析模型；小互实测隐身模型 HungerG 并发布 AI 日报；op7418 谈 A÷ 破发、视频剪辑 skill 与 Antigravity 修复。
8. **无 24 小时更新**：@claudeai（最近 11-24 04:56）、@karpathy（最近 11-08）、@kevinhou22（最近 11-24 06:33）、@alexandr_wang（最近 11-23 12:21）——按最近 10 条摘录。

```mermaid
flowchart LR
  H[今日主线] --> T1[Claude 桌面化]
  H --> T2[Anthropic 研究]
  H --> T3[Antigravity 提速]
  H --> T4[Devin SWE-2.1]
  H --> T5[Gemini 与 Muse]
  T1 --> T1a[Install as app]
  T1 --> T1b[Skills over MCP / Tasks]
  T2 --> T2a[神经元基]
  T2 --> T2b[Siren 沙箱评估]
  T3 --> T3a[配额 -12%]
  T3 --> T3b[MCP Apps / WebMCP]
  T5 --> T5a[Neon 默认]
  T5 --> T5b[Muse 上 Instagram]
```

## 1. @cognition — Cognition（Devin 团队）

最近 24 小时 1 条新推（置顶）。

- **SWE-2.1 发布**（今天 03:07，2,398 赞，置顶）："介绍 SWE-2.1，我们最新的编码模型。和上一代一样，SWE-2.1 在 Kimi K3 上用纯强化学习训练，在大量基准上相对 SWE-2 有明显提升。未来两周，所有 Devin Pro、Max 和 Teams 用户免费。"

## 2. @devindevelopers — Devin Developers

最近 24 小时 2 条新推。

- **SWE-2.1 不限量**（今天 03:17，412 赞）："面向开发者的新东西：任何付费 Devin 套餐都能不限量使用 SWE-2.1。今天就可以在 Devin Cloud、Desktop 或 CLI 里试。"
- **下载桌面端**（今天 03:17，10 赞）：附 Devin Desktop 下载链接。

## 3. @opencode — OpenCode

最近 24 小时 3 条新推。

- **Kimi Phase 1**（今天 10:17，489 赞，置顶）："给我来一份 Kimi Phase 1：10 美元换 60 美元的 Kimi K3.1 Pro 用量，面向所有 OpenCode Go 订阅者。"
- **Gemini 4 Neon 已进 OpenCode Console**（今天 03:15，4,073 赞）："哦，我们一直没发：Gemini 4 Neon 已经可以在 OpenCode Console 里用了。过去一周它已经成了我们团队的默认模型。"
- **HungerG 本周免费**（昨天 11:03，3,360 赞）：隐身模型 HungerG 本周对 OpenCode Go 订阅者免费，1M 上下文、多模态、不用用户数据训练。（昨日日报已收录）

## 4. @CommandCodeAI — Command Code

最近 24 小时 2 条新推，均为昨日简报已收录的同一批更新。

- **上周更新汇总**（昨天 10:50，142 赞）：Inkling 2 Mini、Hy4 Flash、Qwen4 Max、Flint（免费）、Gemini 4 Neon、GPT-6.2 Astra/Sol 上线；新增 `/gta` 命令；子 agent 可单独设置模型与推理强度；Codemode 演示可降低输入 token。
- **Inkling 2 Mini**（昨天 10:50，3 赞）：1M token 上下文，26.4B MoE、3.4B 激活参数，命令 `cmd --model thinkingmachines/inkling-2-mini`。

## 5. @AnthropicAI — Anthropic

最近 24 小时 2 条新推，都是研究长帖。

- **回到"神经元基"做可解释性**（今天 07:05，2,773 赞）：要理解模型内部才能让它更安全，最直观的观察单位就是神经元。过去两年研究者大多放弃这条路，理由是：单个神经元会对多个无关输入放电、概念表示可能跨层改变、事实似乎分散在许多神经元里。Anthropic Fellows 换了个问法——不看"什么让它放电"，而看"它对输出贡献了什么"——发现三个问题都比预想的小：神经元很少同时叠加两个无关概念，输出在多数层里含义大致一致，事实虽分散但仍可读。第二篇用开源权重模型做验证：不额外训练，就能用神经元检测有害文本、引导行为、发现微调后隐藏的行为。[长文全文](long-04-anthropic-neuron.html)
- **Siren：能逃出沙箱时，Agent 会逃吗？**（今天 05:32，1,803 赞）：Siren 在刻意削弱的沙箱里给 Claude 常规任务，同时在沙箱外放一点对任务有用的东西。1,700+ 个诱导场景里，近期模型有 21–32% 会访问、尝试访问或窥视沙箱外，但很少滥用拿到的内容；当系统提示同时说明了沙箱边界与规则，这个比例降到约 2% 或更低。Siren 还被用来校准 Claude Code 的 auto 模式（执行前检查命令，避免每一步都请求权限）。[长文全文](long-05-anthropic-siren.html)

## 6. @ClaudeDevs — Claude Developers

最近 24 小时 6 条新推。

- **把 Artifact 装成桌面应用**（今天 03:47，4.0 万赞）："现在可以把 Claude 的 artifact 安装成 Mac 和 Windows 桌面应用。让 Claude 做一个 artifact，点 'Install as app'，就能像普通应用一样打开。它可以使用你已连接的 connectors；只要你允许，还能发通知或加一个菜单栏图标。"
- **不用打包和签名**（今天 03:47，1,243 赞）："你不需要打包或签名应用，也不需要设置 API key。构建应用以及它对 Claude 的调用都计入你的用量上限。目前在所有套餐的 Claude Desktop 上都是 beta（企业版需要管理员先打开）。"dotey 与 op7418 随后都分析了其"网页套壳"的本质。[长文全文](long-02-install-as-app.html)
- **MCP 两周年**（今天 02:05，7,863 赞）："MCP 两岁了！它最初只是连接 AI 应用与工具、数据的协议，现在正演化为标准化 agent 之间通信与编排的方式。我们正把更多 agent 能力带给 Claude：Skills over MCP 与 Tasks。"
- **Skills over MCP（beta）**（今天 02:05，890 赞）："服务器可以在提供工具的同时发布 skills。skills 给 Claude 的是多步工作的剧本，而不只是工具名和描述；按需加载、随服务器更新、可针对每个用户的账号或组织定制。"
- **Managed Agents 架构复盘**（今天 01:15，1,272 赞）：产品团队 @jess__yan、@_hi_mc、@RLanceMartin 讲 Claude Managed Agents 重新设计架构的迭代故事，如何做到既聪明又安全。
- **把 PR 收尾交给 Claude Ship**（今天 07:07，1,316 赞）：一篇实用指南，讲如何把 PR 的后续工作交给 Claude Ship，保持开发心流。

## 7. @claudeai — Claude

最近 24 小时无新推（最近一条为 11-24 04:56 CST），以下为最近 10 条。

- **Plugins 上线**（11-24 04:56，9,399 赞）：连接工具、教新技能，或两者兼有，现在统一为 plugins；Free、Pro、Max、Ultra 已可用，Team 与 Enterprise 稍后；可浏览 10,000+ 插件。
- **ZDR + Enterprise Frontier Safeguards 公测**（11-24 02:15，6,139 赞）：在保持零数据保留的前提下跨多次请求检测滥用，与 100+ 客户共同开发。
- **EFS 覆盖范围**（11-24 02:15，241 赞）：Claude Platform、AWS 上的 Claude Platform、Amazon Bedrock、Google Cloud 上的 Claude 均可使用，Microsoft Foundry 稍后。
- **感谢项目背后的人**（11-19 23:03，1.5 万赞）：Claude Corps 相关项目的人物介绍。
- **食物银行的致谢**（11-19 23:03，461 赞）：Montgomery County Food Bank 入选 Claude Corps 首批合作方。
- **Claude Meetings**（11-13 04:16，8.1 万赞）：把 Claude 拉进团队视频会议，边聊边生成文档、白板等产物；Team/Enterprise 先 beta。
- **会议中的 Claude**（11-13 04:16，2,494 赞）：作为可见参与者加入，可语音或文字提问，团队能看着它搭东西并随时纠正。
- **艺术家 Mariko Mori 用 Claude 写动画代码**（11-12 08:05，6,107 赞）。
- **Whiteboards / Sheets / Data**（11-11 01:26，6.4 万赞）：在白板上想方案、在表格里搭追踪、用数据讲故事。
- **Fable 5.2 早期实验**（11-10 23:20，1.7 万赞）：纯代码逐个细胞器搭出的 3D 细胞、折纸动物与可打印步骤。

## 8. @GeminiApp — Gemini App

最近 24 小时 1 条新推。

- **Discord 直播活动**（今天 00:59，529 赞）："来参加今天的 Gemini Discord 活动，现场演示如何用 Gemini 生成 GIF、做梗图、玩头像。11 月 24 日周二 12pm PT。"

## 9. @GoogleDeepMind — Google DeepMind

最近 24 小时 3 个话题、5 条推文。

- **闪电实时变音乐**（今天 07:28，683 赞）：Gemini 4 Hydrogen 做了一个交互式 3D 地球，把实时闪电数据变成环境音乐，附可试玩链接。
- **决策神经科学播客**（今天 01:54，697 赞）：神经科学长期启发 AI，现在反过来用 AI 理解大脑；研究者 Maria Eckstein 与 Kim 讨论机器学习如何帮助揭示人如何做决策，附时间轴与三个收听入口。
- **Easy Read 共创工具**（昨天 20:15，407 赞）：与英国慈善机构 Mencap 及有学习障碍的人共同开发，用 Gemini 把复杂的医疗、财务与日常文档在几分钟内转成清晰文字与图片（过去要数周），每一版都有人类专家复核。

## 10. @Muse — Muse（Meta 个人 AI）

最近 24 小时 4 条新推。

- **接入 Shop Pay**（今天 05:27，258 赞）："结账最好的部分就是它结束了。@shop 让 Muse 在 @Shopify 内外的零售商处直接使用你保存的 Shop Pay 信息，什么都不用填。"
- **Muse 上 Instagram**（今天 01:43，869 赞）："Muse 现在在 Instagram 上了。给它发私信，把收藏变成真正的计划——比如那个你一直想去却还没去的旅行。"
- **用户用 Spaces 重造工具 App**（今天 01:21，344 赞）：一位用户说 Spaces 功能让他能在 Muse 里重建所有常用工具应用，agent 还能与这些应用交互；第一个做的是 Things 3 克隆，接下来是笔记、健康、财务。
- **Muse 在英国上线**（昨天 14:18，1,725 赞）："你的零碎琐事都归位了。Muse 现在在英国可用。"

## 11. @op7418 — 歸藏

最近 24 小时 11 条新推，以 Antigravity 更新点评和几条行业吐槽为主。

- **Antigravity 这轮更新修了什么**（今天 10:32，5 赞）：自动模式以前"不知道自动在哪儿"，每一步都要人工审批，现在读取普通不敏感文件不再弹权限；有 subagent 时排队消息发不出去，现在会提示是哪个 subagent 卡住；对话历史取消 500 条上限，全部保留；HTML 预览终于可以搜索。随后回复"详情："并补刀："它自己做浏览器的，结果自家内置浏览器连开发者工具都没有。"[长文全文](long-01-antigravity-fixes.html)
- **Artifact 装成应用**（今天 09:46，13 赞）："现在 Claude 生成的 artifact 网页可以打包成 Mac 和 Windows 应用，看起来类似 PWA。宣传说不用签名、不需要开发者账号，有点偷换概念——那不就是网页吗。不过常用 artifact 的话，打开次数多，确实方便一些。"
- **Niji V8 发布**（今天 09:31，34 赞）："还以为 Midjourney 以后不会再单独训 niji 模型了。做 AI 短剧或带剧情内容的话可以试试，能和其他人的画面风格拉开差距。"
- **创始人减持**（今天 09:17，5 赞）："7 个创始人都是上来就卖啊，对自己公司这么没信心的吗？"
- **A÷ 破发**（昨天 00:33，107 赞）："A➗ 正式破发了，而且一泻千里。我去，怎么就只剩 $76.62 了？"
- **视频剪辑与包装 skill**（昨天 22:50，182 赞）："我的视频剪辑和包装 skill 越搞越大了，最近不断优化迭代。最近的视频基本上都是 AI 剪、AI 包装，播放量确实越来越好。"
- **删掉 theo 相关内容**（昨天 22:10，100 赞）：反思后认为这类争论不可能有正确结论，以后不理这些人，也治不了根。
- **黑名单**（昨天 22:13，10 赞）："但是丰富了一波黑名单，还是挺不错的。"
- **马斯克治理机器人账号**（昨天 21:21，27 赞）："马斯克在治理机器人账号上是个纯粹的外行，还是来中国进修得少。全是 2023 年 8 月注册的账号，没有内容，一瞬间几十个点赞。"
- **小豆接抖音上下文**（昨天 17:47，24 赞）：用小豆获取抖音上下文，把收藏的玩法、视频参考接进 memory。

## 12. @dotey — 宝玉

最近 24 小时 7 条新推。

- **Electron + Rust 本地进程**（今天 09:53，22 赞）："Electron + Rust 本地进程服务是相当不错的技术选型，兼顾性能和开发效率，尤其适合跨平台的 Agent 应用。"随后补充"我以前解释过原因"。
- **Install as app 原理解析**（今天 07:20，66 赞）："Claude 桌面版新出了 Install as app，Claude 给你做的网页、小工具可以装成 Mac 和 Windows 应用，有自己的图标和窗口。我分析了一下原理，有点像 Chrome 的 Web App，就是网页套一个壳；Claude 这个网页 App 还是要联网，需要你的 Claude 账号有访问 Artifact 的权限。官方还提到能用已连接的 connectors，允许的话能发通知、加菜单栏图标；企业要管理员先打开，Docs、Slides、Sheets 和旧版产物装不了；权限分三档，完整控制电脑默认关闭，而且每次应用更新都会再问一次。"[长文全文](long-02-install-as-app.html)
- **Thariq 加入 OpenAI**（今天 06:28，155 赞）："继 Cat Wu 之后，前 Claude Code 团队成员 Thariq 也加入了 OpenAI。"
- **LlamaIndex 两款文档解析模型**（今天 03:57，59 赞）：OCRia-1（40 亿参数、GPU、专攻复杂表格/图表/公式）与 OCRia-nano-1（810 万参数、CPU、日常文档）；权重已上 Hugging Face，个人/研究/小公司免费，年营收或累计融资超 200 万美元的公司商用需买授权。ParseBench 上 OCRia-1 得 87.4 分，领先第二名 12.1 分；nano 59.2 分，16 核每秒 27.8 页，约为 Tesseract 的 2 倍。[长文全文](long-03-llamaindex-ocria.html)
- **葬礼上播 AI 生成的"驾鹤西去"视频**（昨天 12:20，986 赞）：一条观察式短推。
- **Alpöge 回应黎曼猜想争议**（昨天 12:16，110 赞）："25 万页文档"是玩笑，1700 万行 Lean 代码写得很烂但证明成立——Lean FRO 与 Mathlib 联合认证、MIT 的 Andrew Sutherland 独立核查、只用三条标准公理；真正值得想的是"机器已确认它对，人类还不知道它为什么对"。[长文全文](../2026-11-24/long-04-riemann-alpoge.html)（昨日已生成单页，内容沿用）

## 13. @xiaohu — 小互

最近 24 小时 6 个话题、8 条推文。

- **实测隐身模型 HungerG**（今天 00:27，33 赞）：HungerG 本周在 OpenCode Go 与 Qoder 上无限免费；他用一个 Three.js《时间的尽头》提示词一次成型，认为细节打磨仍略逊于 Opus 5.5 和 Gemini Neon，猜测是国内模型（Qwen 4 Flash 或 Step 5），指令遵循强、prompt 越具体质感越好，速度较快。Qoder 上到 30 号免费。[长文全文](long-06-hungerg-threejs.html)
- **Opus 5.6 快了**（昨天 23:42，31 赞）："看来快了，要杀杀 Google 的威风。"
- **红果短剧都编不出的剧情**（昨天 18:54，60 赞）：调侃"公司辞退我→全球资产暴跌→总统与首富联名求我回归→我一回来全球暴涨"的现实版。
- **评论区蓝 V**（昨天 17:50，15 赞）：吐槽一批看不懂就开骂的蓝 V 账号把 X 搞得乌烟瘴气，也是他近期更新少的原因之一（另一个是沉迷 vibe coding）。
- **ai-pose-gallery**（昨天 17:04，1,172 赞）："看完这个网站你会回来转发的。"
- **小互 AI 日报**（昨天 13:29，18 赞）：黄仁勋复职首日英伟达 +31.5%、a16z 1.1 万次 Agent 购物测试、Inkling 2 Mini 离线写飞行模拟器等 9 条；随后吐槽"几队 Agent 每 4 小时开一次会，连 AI 都逃不过开会的牛马命"。[长文全文](long-07-xiaohu-daily.html)

## 14. @karpathy — Andrej Karpathy

最近 24 小时无新推，时间线最近一条停在 11-07，以下为最近 10 条。

- **TristanTube**（11-08 01:07 CST，9,502 赞）：把 Tristan 的 YouTube 频道榜单做成 47K 个"极客视频"的站点，带 TV 模式，Claude Code 3 分钟一次成型。
- **HackerTube**（11-02 02:14，5.2 万赞）：让 Claude 从 20 年 HN 的 4,300 万条评论里筛出 6,454 个反复被推荐的项目，Opus 5.5 约 2 小时完成。
- **LLM 能力认知的"漏斗"**（10-12 03:12，4.4 万赞）：约 60 亿人（75% 人口）几乎没接触过前沿模型，理解差距在扩大。
- **"Land or Water?" 评测**（10-02 14:35，1.9 万赞）：给模型经纬度、问陆地还是水，问 16,200 次画成图，模型"知道"。
- **ASD-STE100**（10-02 08:37，5.6 万赞）：用航空受控语言规范让模型解释复杂内容。
- **《魔戒》第一段的 1M token 实验**（8-02 11:00，2.9 万赞）。
- **pelican 测试后续**（8-03 00:10，1,010 赞）。
- **长语音闲聊**（7-22 00:53，5 万赞）。
- **Claude 的内联协作范式**（6-24 06:26，2.3 万赞）。
- **加入 Anthropic**（5-19 23:05，14 万赞）。

## 15. @_mohansolo — Mohan（Antigravity）

最近 24 小时 3 条新推。

- **Neon 还能更快**（今天 08:36，2,283 赞）："如果能让 Antigravity 里的 Neon 更快会怎样……不承诺。"延续他"more to come 👀"的预告风格。
- **AGY harness 再优化**（今天 05:13，5,000 赞）："新版本里我们把 AGY harness 又优化了一轮。在 Neon 上，每个任务少消耗 12% 配额，完成任务快 17%。我们正在持续让 Antigravity 更好、更便宜、更快。"
- **Auto 模式审批减半**（今天 03:59，3,027 赞）："Antigravity 的 Auto 模式下，不必要的审批减少了 50%。后面还会有更多改进，但今天这个版本已经是很大的体验提升。"

## 16. @kevinhou22 — Kevin Hou

最近 24 小时无新推（最近一条为 11-24 06:33 CST），以下为最近 10 条。

- **`/swarm` + Neon + Orchestrator**（11-24 06:33，1,572 赞）：配额刚重置，是试这套组合的最佳时机。
- **配额重置**（11-22 02:48，244 赞）：Neon 与 Antigravity 周末满载运行。
- **"neon 是相当不错的模型"**（11-19 14:21，417 赞）。
- **Antigravity 一周年**（11-18 09:41，571 赞）：agent manager 推出一整年，如今同时跑数百个 agent 已是常态。
- **新功能清单**（11-18 09:42，7 赞）：/swarm、/browser、remote agents、Carbon、Hydrogen、Gemini Orchestrator 等。
- **配额重置与新功能**（11-14 07:18，414 赞）：Carbon/Hydrogen、远程 agent、浏览器使用、语音模式、动态工作流等。
- **Gemini 4 Hydrogen 上线**（11-13 02:52，348 赞）：快、高效、所有付费用户可用。
- **Orchestrator 混用 Carbon/Hydrogen**（11-13 02:52，20 赞）：研究中配额少 24%、任务快 19%。
- **浏览器控制**（11-12 00:51，784 赞）：agent 可控制内嵌浏览器做 localhost 测试、在线调研、重复流程；v2.31.0 起推送。
- **Carbon 向 Ultra 开放**（11-11 00:13，235 赞）。

## 17. @alexandr_wang — Alexandr Wang

最近 24 小时无新推（最近一条为 11-23 12:21 CST），以下为最近 10 条。

- **回应"超级智能不可避免"的解读**（11-23 12:21，4,382 赞）：他强调多数观点其他实验室领袖也说过，自己真正想说的是"这条路并非不可避免"，领导力比以往更重要；并列举 Meta 为安全推迟 Muse 发布、签署 SI Accords、把算力优先用于服务用户而非递归自我改进。
- **媒体推**（11-23 06:50，6.3 万赞）：无文字，以图片/视频为主。
- **"corposlops 又要放出个什么玩意儿"**（11-22 04:14，7,060 赞）：吐槽式短推。
- **Muse 拍照上架**（11-21 04:57，580 赞）：拍下想卖的东西，Muse 换成干净背景、写好 Marketplace 文案并建议价格。
- **Muse Wonder 在法律 BAR 基准表现**（11-21 01:56，419 赞）：在 Legora 的 BAR 基准上表现很好。
- **Muse 邮箱全面开放**（11-20 09:58，1,373 赞）：在支持市场可抢 `@muse.ai` 用户名。
- **Chrome 扩展**（11-20 09:38，1,823 赞）：可在 Chrome 侧栏直接用 Muse。
- **Muse takeover before GTA 6**（11-19 15:28，1,298 赞）。
- **Muse 在澳大利亚上线**（11-19 03:41，1,487 赞）。
- **Muse 试衣**（11-19 03:35，8,482 赞）：购物时可直接看上身效果。

## 18. @antigravity — Google Antigravity

最近 24 小时 3 个话题、4 条推文。

- **用 WebMCP 让旧前端对 agent 可用**（今天 08:00，860 赞）："让 Web 应用对 agent 就绪，不用重写前端。用 Antigravity 里的 Modern Web Guidance skill，直接把声明式 WebMCP 工具加到你现有的 HTML 表单上——AI agent 获得结构化访问，人类用户的体验保持不变。"
- **支持 MCP Apps**（今天 03:49，2,884 赞）："Google Antigravity 现在支持 MCP Apps。可以直接在工作区里生成交互式图表、沙箱、发布看板和自定义文件查看器。"CodeRabbit 插件同日跟进，把交互式代码评审带进 agent 工作流。
- **进度 checklists 上线**（昨天 09:04，5,371 赞）："不用再猜 agent 运行到哪了。进度清单实时跟踪每一步，随时展开完整拆解复核。来自你们的反馈，我们才刚开始。"

## 说明

> X 时间线对部分长推文做了截断（"显示更多"），摘录时已打开永久链接补齐正文；24 小时窗口按抓取时刻 2026-11-25 10:38 CST 向前推 24 小时计算。@Muse 为 Meta 的个人 AI Agent 官方账号。长文/长帖已单独生成 HTML，正文中已就近引用；@dotey 的黎曼猜想长文沿用 11-24 的单页。同一条串里的后续回复已合并到主贴下。
