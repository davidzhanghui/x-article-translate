# X 科技 KOL 每日观察 · 2026-11-24

> 数据来源：X（Twitter）公开时间线，通过浏览器抓取每个账号最近 24 小时的推文；24 小时内没有更新的账号，取最近 10 条并在小节中注明。
> 抓取时间：2026-11-24 13:28 CST（05:28 UTC），24 小时窗口向前推至 2026-11-23 05:28 UTC。共 18 个账号。

## 今日要点

1. **黄仁勋回归后的第一个交易日**：英伟达董事会 11/22 全票恢复黄仁勋总裁、CEO 与董事职务（距他 11/12 辞职只隔 10 天），AI 板块普涨。op7418 说"老黄比美联储管用"，小互发"股价暴涨近 30%"，dotey 把十天时间线完整梳理成一篇长文。
2. **Claude 生态三连发**：Claude Ship（beta，`/ship` 让 Claude 审 PR、改代码、按团队策略批准合并）、Connectors 与 Skills 合并为 Plugins（10,000+）、ZDR + Enterprise Frontier Safeguards 公测；Claude Code 桌面端侧栏改为 Tab 布局。
3. **Gemini / Antigravity 集中放量**：Antigravity 重置全员 Gemini 配额，Pro 用户开放 Carbon、Hydrogen 对所有人开放，并取消 Argon 独立额度桶；新增长任务进度 checklist 与 Orchestrator 模型组合配置。DeepMind 则用 Gemini 4 Neon 重建图灵 1936 年的 Room X.8，并用 Gemini 4 agent 团队生成量子电路，把未来仿真成本最多压低 10 倍。
4. **OpenCode 与 Command Code 继续铺能力**：OpenCode 2.4.0 上线 automation tool（定时/事件触发，可跑提示词、shell、Codemode），HungerG 隐身模型本周对 Go 订阅免费；Command Code 获 Figma MCP 官方支持，新增 `/design style` 与 `/design variants`，GLM 5.4 与 Inkling 2 Mini 上线。
5. **Devin 用 Bot 维护自家 Android App**：Devin Android 版已发布、与 iOS 功能对齐，全程零 Android 工程师；同时开放 BOTOPIA 黑客松，100 支队伍各拿 5,000 美元额度。
6. **Muse 走生活场景**：学校邮件自动整理进日历、二手商品拍照后自动换背景/写文案/定价；另外三条短推延续其"玩梗"风格。
7. **中文圈三篇长文**：dotey 译介黎曼猜想争议的收尾（Alpöge 承认"25 万页文档"是玩笑、Lean 代码很乱但证明获 Lean FRO/Mathlib 认证与 MIT 独立核查）、Qwen3.5 27B 不重训自改权重、Alexandr Wang《Superintelligence is Arriving》；小互记录了 OpenAI"不等人"Agent 教程与自己做的 3D 运维总控室。
8. **无 24 小时更新**：@AnthropicAI（最近 11-20）、@karpathy（最近 11-07）——按最近 10 条摘录。

---

## 1. @cognition — Cognition（Devin 团队）

最近 24 小时无新推（最近一条为 11-21 00:18 CST），以下为最近 10 条。

- **Manim 交给 Devin Bot 维护**（11-21 00:18，2,009 赞）：Manim 是 @3blue1brown 背后的开源动画系统，已有 96.6k stars、7,936 forks、每月 25 万次下载，维护量巨大；Grant Sanderson 搭了一个 Devin Bot 来帮忙。
- **Gemini 4 Neon 评测**（11-20 07:04，1,147 赞）：在 FrontierCode 2.0 上得 46.2%，只比 Opus 5.5 低不到一分，成本约为其三分之一，是 Gemini 系列最强的一档（[长文]：完整评测见官方博客）。
- **Devin Security Threats**（11-20 05:33，351 赞）：针对本周激增的 Java4Shell、NGINX2Root 等漏洞，上线托管式漏洞索引，可在 Devin 内一键扫描并修复。
- **DevinDash**（11-20 02:47，793 赞）：用 DoorDash MCP + Devin Bot 点外卖；创业公司可领 1,000 美元 DoorDash 额度。
- **Exa 的用法**（11-20 00:12，192 赞）：工程师用 Bot 管理训练任务与 CI，Adriano 甚至把 agent 工作状态做成"魔兽式"岛屿可视化。
- **Venus Williams 用 Devin 分析网球数据**（11-19 00:37，303 赞）。
- **Bryan Johnson 用它汇总数十亿数据点**（11-18 04:04，594 赞）。
- **更早**：Devin Apps 发布（11-13 22:53，808 赞）、Teams 套餐升级（11-13 06:22，218 赞）、Gemini 4 Hydrogen 上线（11-13 02:44，379 赞）。
- **置顶**：Meet Devin Bots（11-18 01:03，3,744 赞）。

## 2. @devindevelopers — Devin Developers

最近 24 小时 3 条新推。

- **零 Android 工程师维护 Android 版**（今天 07:31，108 赞）：Devin Android App 已发布，功能与 iOS 对齐，全程由 Devin Bots 完成；@samyok 讲了做法。
- **一键模板**（今天 07:31，6 赞）：上述工作流已做成 iOS/Android 一键 Devin Bot 模板。
- **BOTOPIA 黑客松**（今天 01:00，81 赞）：与 @aforevc 合作，100 支队伍各拿 5,000 美元 Devin 额度，10 支决赛队伍 12 月 4 日在旧金山现场演示。
- **置顶**：Devin Bots are live（11-18 01:57，142 赞）。

## 3. @opencode — OpenCode

最近 24 小时 2 条新推，置顶仍是打折贴。

- **HungerG（隐身模型）本周对 Go 订阅免费**（今天 11:03，1,448 赞）：1M 上下文、多模态、不拿用户数据训练。
- **OpenCode 2.4.0 上线 automation tool**（昨天 23:22，3,743 赞）：agent 可以创建定时运行或响应 MCP 事件的自动化，触发提示词、shell 命令，或运行可访问 MCP 工具的 Code Mode 脚本。
- **置顶**：GLM 5.3 与 DeepSeek V4.1 Flash 六折（11-22 06:14，4,932 赞）。

## 4. @CommandCodeAI — Command Code

最近 24 小时 5 条新推。

- **上周更新汇总**（今天 10:50，46 赞）：Inkling 2 Mini、Hy4 Flash、Qwen4 Max、Flint（免费）、Gemini 4 Neon、GPT-6.2 Astra/Sol 上线；新增 `/gta` 命令；子 agent 可单独设置模型与推理强度；Codemode 演示可降低输入 token。
- **Inkling 2 Mini 上线**（今天 10:50，2 赞）：1M token 上下文，26.4B MoE、3.4B 激活参数，命令 `cmd --model thinkingmachines/inkling-2-mini`。
- **Figma MCP 官方支持**（昨天 23:42，57 赞）：同时新增两个 `/design` 模式——`style`（bento、swiss、neo-brutalism 等 10 种风格，保持上下文与行为不变）和 `variants`（生成 2–6 个设计方向，浏览器里并排比较后选用）。[长文全文](long-07-commandcode-design.html)
- **致谢 Figma**（昨天 23:42，5 赞）：官方合作团队帮了不少忙，已进入 Figma MCP 目录。
- **GLM 5.4 上线**（昨天 16:30，669 赞）：仅一句话预告，是当天互动最高的一条。

## 5. @AnthropicAI — Anthropic

最近 24 小时无新推（最近一条为 11-21 00:57 CST），以下为最近 10 条。

- **联合创始人的故事**（11-21 00:57，5,972 赞）：Dario、Daniela、Tom Brown、Jack Clark、Jared Kaplan、Sam McCandlish、Chris Olah 出镜回顾创业历程。
- **Dario 的 IPO 致辞**（11-20 01:01，1.2 万赞）：讲为什么要为人类利益建造最强技术，并提到父亲因病去世的个人经历。
- **上市视频**（11-19 23:02，11 万赞）：无文字，纯视频。
- **IPO 定价 83 美元**（11-19 07:29，1.6 万赞）：次日在纳斯达克开始交易，附 SEC 免责声明。
- **安全评估方法论**（11-14 03:00，2,439 赞）：工程博客给出设计、运行、报告安全评估的 10 条建议。
- **Jamie Dimon × Dario 炉边谈话**（11-14 00:00，2,338 赞）。
- **启动 IPO**（11-12 19:30，1 万赞）、**路演启动**（11-10 19:33，4,995 赞）。
- **Claude Fable 5.2 / Mythos 5.2 发布**（11-10 03:00，1.5 万赞）。
- **"做梦"式记忆机制**（11-07 05:16，1.4 万赞）：工程博客解释 Claude 如何通过"dreaming"整理所学、纠正错误。

## 6. @ClaudeDevs — Claude Developers

最近 24 小时 5 条新推。

- **Claude Code 桌面端侧栏改 Tab**（今天 05:30，4,549 赞）：Files、Changes、Terminal 等工具现在以标签页形式出现在会话旁，可拆分、可弹出独立窗口；Mac 先上，Windows/Linux 随后。
- **Claude Ship（beta）**（今天 04:13，1.8 万赞）：Claude 可以审 PR、修问题，并按团队策略批准合并，目标是把"写代码的速度"变成"发代码的速度"。
- **`/ship` 用法**（今天 04:13，963 赞）：更新 Claude Code 后运行 `/ship`；Claude 会开 PR、审改动、处理反馈与失败检查，权限与分支规则仍决定能否合并。
- **ZDR + Enterprise Frontier Safeguards 公测**（今天 02:17，1,793 赞）：Messages API 流量的加密副本存进企业自己的云存储；自动检查用于发现滥用并把高风险标记给团队复核。
- **按 workspace 开启**（今天 02:17，93 赞）：在 Claude Console 按 workspace 打开，覆盖该 workspace 下所有模型的所有 Messages API 请求。

## 7. @claudeai — Claude

最近 24 小时 3 条新推。

- **Connectors + Skills 合并为 Plugins**（今天 04:56，6,371 赞）：连接工具、教新技能、或两者兼有，现在统一为插件；Free、Pro、Max、Ultra 已上线，Team/Enterprise 稍后；可浏览 10,000+ 插件。
- **EFS 覆盖平台**（今天 02:15，188 赞）：Claude Platform、AWS 上的 Claude Platform、Amazon Bedrock、Google Cloud 上的 Claude 均可用，Microsoft Foundry 稍后。
- **ZDR + EFS 公测**（今天 02:15，4,960 赞）：在保持零数据保留的前提下跨多次请求检测滥用，与 100+ 客户共同开发。

## 8. @GeminiApp — Gemini App

最近 24 小时 1 条新推。

- **用 Tasks 把语音留言做成 Web App**（今天 04:22，412 赞）：一位孙子导出大量语音留言后，让 Gemini 交叉比对联系人、转写音频并建时间线，做成随时能听奶奶留言的网页应用。

## 9. @GoogleDeepMind — Google DeepMind

最近 24 小时 2 条新推。

- **Gemini 4 Neon 重建图灵 1936 年的 Room X.8**（今天 04:12，1,451 赞）：用档案照片在 @Antigravity 里重建剑桥 King's College 的 Room X.8，并放入一台能运行的通用图灵机，做成可交互 3D。
- **Gemini 4 agent 团队设计量子电路**（今天 01:00，3,876 赞，置顶）：量子计算要真正改变聚变、化学、药物研发，算法必须先能在早期硬件上高效跑起来；团队用多个 Gemini 4 agent 协作生成新电路，把未来仿真成本最多压低 10 倍。

## 10. @Muse — Muse（Meta 个人 AI）

最近 24 小时 4 条新推。

- **"build's as hot as the tea"**（今天 06:25，194 赞）：玩梗短推。
- **媒体推**（今天 05:18，700 赞）：无文字，以图片/视频为主。
- **"a good squire always scouts the road ahead"**（今天 01:54，129 赞）：玩梗短推。
- **学校邮件变成日历空间**（今天 00:50，474 赞）：三个孩子意味着大量学校邮件，Johan 用 Muse 做了一个空间，只呈现重要事项并自动放进日历。

## 11. @op7418 — 歸藏

最近 24 小时 6 条新推。

- **各家会员的 API 额度对比**（今天 10:48，118 赞）：一位博主长期对比 OpenAI、Claude 等平台会员折算的实际 API 额度——100 美元档 Claude 最划算，200 美元档谷歌与 Claude 已差不多；若把 YouTube 会员等附赠权益折算回 API，谷歌大致追平 Claude，反倒是 OpenAI 最拉。[长文全文](long-08-op7418-quota.html)
- **"整个美股都在涨，只有 A➗ 在跌"**（昨天 22:36，108 赞）：看老黄回来是否继续力挺开源模型。
- **"只要活得久啥都能看到"**（昨天 22:21，15 赞）。
- **"美股盘前暴涨，老黄比美联储管用"**（昨天 22:12，16 赞）。
- **老黄回来了**（昨天 22:09，48 赞）：英伟达董事会恢复其总裁、CEO 与董事职务，"估计是实在跌得太离谱，搞老黄的人等于跟所有人的钱作对"。
- **GLM-5.4 发布**（昨天 14:28，34 赞）：可以去试试。

## 12. @dotey — 宝玉

最近 24 小时 9 条新推。

- **葬礼上播放 AI 生成的"驾鹤西去"视频**（今天 12:20，69 赞）：一条观察式短推。
- **Alpöge 回应黎曼猜想争议**（今天 12:16，38 赞）："25 万页文档"是玩笑，1700 万行 Lean 代码写得很烂，但证明成立——Lean FRO 与 Mathlib 联合认证、MIT 的 Andrew Sutherland 独立核查、只用到三条标准公理；真正值得思考的是"机器已确认它对，人类还不知道它为什么对"。[长文全文](long-04-riemann-alpoge.html)
- **Claude Code 桌面版换 Tab 布局**（今天 07:17，43 赞）："终于把混乱的浮动面板换成 Codex 那样的 Tab 布局了"。
- **黄仁勋"上班第一天"发言转写**（今天 07:14，808 赞）："我没有电脑，所以 IT 部门会给我一台新的。希望显卡是 RTX 的。"
- **Gemini 额度统一**（今天 07:01，14 赞）：所有 Gemini 模型额度合并，不再给 Argon 单独额度，不用 Argon 就能把额度花在 Carbon、Neon 上。
- **Antigravity 又重置额度**（今天 06:48，81 赞）：Gemini Pro 订阅在 Antigravity 里可以用 Carbon 了，但 Gemini 网页版似乎还不行。
- **英伟达董事会 10 天内请回黄仁勋**（昨天 00:17，28 赞）：完整梳理 11/12 辞职到 11/22 复职的时间线、董事会安排与仍在进行的调查。[长文全文](long-01-nvidia-ceo.html)
- **Qwen3.5 27B 不重训自改权重**（昨天 16:02，142 赞）：UIUC/CMU/普林斯顿/斯坦福/耶鲁 11 位作者 11-18 的 arXiv 论文，禁用一切训练工具、单卡几小时，让模型写 Python 直接改自己的权重，数学准确率 57.2% → 63.8%；但每轮都从原版重新开始，还不是递归自我进化。[长文全文](long-03-qwen-self-rewrite.html)
- **Alexandr Wang《Superintelligence is Arriving》**（昨天 14:47，249 赞）：四个论点——AIME 是第一个信号；黎曼猜想级难题也挡不住；AI 研究本身会被自动化；不能接受把社会交给 AI。[长文全文](long-02-superintelligence.html)

## 13. @xiaohu — 小互

最近 24 小时 5–6 条新推（含一条约 24 小时前的）。

- **AI 股全线飘红**（昨天 22:14，9 赞）。
- **快讯：黄仁勋重回英伟达任 CEO**（昨天 22:03，55 赞）：股价暴涨近 30%。
- **"都是真实数据"**（昨天 21:49，1 赞）：补充 3D 总控室的数据来源。
- **xiaohu.ai 的 3D 运维总控室**（昨天 21:42，18 赞）：给自家站点做监控，做成可从地球轨道降入机房的 3D 大厅，每台服务器一个机柜，发版时整个大厅变红，值班的人起身操作；跑在办公室角落的 Mac mini 上，故意不放云上。[长文全文](long-06-xiaohu-3d-ops.html)
- **OpenAI 的"不等人"Agent 教程**（昨天 13:19，44 赞）：普通工具调用问完就停在原地；OpenAI 补上"时间感知"与"异步提问"，再用提问止损线与全局交稿闹钟兜底，保证到点一定有稿。[长文全文](long-05-openai-dot-agent.html)
- **完整内容**（昨天 13:22，3 赞）：附公众号/长文链接。

## 14. @karpathy — Andrej Karpathy

最近 24 小时无新推，时间线最近一条停在 11-07，以下为最近 10 条。

- **TristanTube**（11-08 01:07 CST，9,482 赞）：把 Tristan 的 YouTube 频道榜单做成 47K 个"超极客视频"的站点，带 TV 模式，Claude Code 3 分钟一次成型。
- **HackerTube**（11-02 02:14，5.2 万赞）：让 Claude 从 20 年 HN 的 4,300 万条评论里筛出 6,454 个反复被推荐的项目，Opus 5.5 约 2 小时完成。
- **LLM 能力认知的"漏斗"**（10-12，4.4 万赞）：约 60 亿人（75% 人口）几乎没接触过前沿模型，理解差距在扩大。
- **"Land or Water?" 评测**（10-02，1.9 万赞）：给模型经纬度、问陆地还是水，问 16,200 次画成图，模型"知道"。
- **ASD-STE100**（10-02，5.6 万赞）：用航空受控语言规范让模型解释复杂内容。
- **更早**：给《魔戒》第一段和 1M token 预算看 Opus 5 会做出什么（8-02，2.9 万赞）；长语音闲聊（7-21）；Claude 内联协作范式（6-24）；加入 Anthropic（5-19，14 万赞）。

## 15. @_mohansolo — Mohan（Antigravity）

最近 24 小时 6 条新推。

- **"Forgot to say more to come"**（今天 07:04，306 赞）：预告还有后续。
- **Antigravity 新增 checklists**（今天 07:03，2,245 赞）：长任务可以看到实时进度清单，不用再开侧聊；这是此前体验最大的痛点之一，也是呼声最高的功能。
- **取消 Argon 独立额度桶**（今天 04:59，4,601 赞）：付费 Pro 用户的 Argon 容量并入通用 Gemini 额度，可以更自由地用 Argon、Carbon 和 Neon。
- **重置全员 Gemini 配额**（今天 04:16，1.6 万赞）：升级各档模型——付费 Pro 可用 Carbon，Hydrogen 按承诺向所有用户开放。
- **"首页全是 Neon swarm 和 Jensen 回归"**（今天 02:18，1,731 赞）：感慨这个时代。
- **Orchestrator 可显式配对模型与强度**（今天 01:27，4,989 赞）：例如 Neon High + Hydrogen High；当天还会有大更新。

## 16. @kevinhou22 — Kevin Hou

最近 24 小时 1 条新推。

- **`/swarm` + Neon + Orchestrator**（今天 06:33，857 赞）：配额刚重置，是试用组合的最佳时机。

## 17. @alexandr_wang — Alexandr Wang

最近 24 小时无新推（最近一条为 11-23 12:21 CST，刚过 24 小时窗口），以下为最近 10 条。

- **回应"超级智能不可避免"的解读**（11-23 12:21，4,245 赞）：他强调多数观点其他实验室领袖也说过，自己真正想说的是"这条路并非不可避免"，领导力比以往更重要；并列举 Meta 为安全推迟 Muse 发布数月、签署 SI Accords、把算力优先用于服务用户而非递归自我改进。[长文全文](long-09-alexandr-response.html)
- **媒体推**（11-23 06:50，6 万赞）：无文字，以图片/视频为主。
- **"corposlops 又要放出个什么玩意儿"**（11-22 04:14，7,029 赞）：吐槽式短推。
- **Muse 拍照上架**（11-21 04:57，565 赞）：拍下想卖的东西，Muse 换成干净背景、写好 Marketplace 文案并建议价格。
- **Muse Wonder 在法律 BAR 基准表现**（11-21 01:56，411 赞）：在 Legora 的 BAR 基准上表现很好。
- **Muse 邮箱全面开放**（11-20 09:58，1,368 赞）：在支持市场可抢 `@muse.ai` 用户名。
- **Chrome 扩展**（11-20 09:38，1,822 赞）：可在 Chrome 侧栏直接用 Muse。
- **Muse takeover before GTA 6**（11-19 15:28，1,299 赞）。
- **Muse 在澳大利亚上线**（11-19 03:41，1,480 赞）。
- **Muse 试衣**（11-19 03:35，8,478 赞）：购物时可直接看上身效果。

## 18. @antigravity — Google Antigravity

最近 24 小时 1 条新推。

- **进度 checklists 上线**（今天 09:04，2,689 赞）：agent 运行中不再靠猜，实时跟踪每一步，可展开完整拆解复核；官方称"从反馈中来，才刚开始"。

---

> 说明：X 时间线对部分长推文做了截断（"显示更多"），摘录时已打开永久链接补齐正文；24 小时窗口按抓取时刻 2026-11-24 13:28 CST 向前推 24 小时计算。@Muse 为 Meta 的个人 AI Agent 官方账号。长文/长帖已单独生成 HTML，正文中已就近引用。同为一条串里的后续回复已合并到主贴下。
