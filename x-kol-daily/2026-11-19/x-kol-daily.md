# X 科技 KOL 每日观察 · 2026-11-19

> 数据来源：X（Twitter）公开时间线，通过浏览器抓取每个账号最近 24 小时的推文；24 小时内没有更新的账号，取最近 10 条。
> 抓取时间：2026-11-19 17:05 CST。共 14 个账号。

## 今日要点

1. **Cognition 把 Devin 从"任务"推向"结果"**：发布 Devin Bots（一个 Bot 带一队 Agent），同时上线 Devin Apps（跑在 Devin 云电脑里的私有 Web 应用）。
2. **Google 这一周的主角是 Gemini 4 Hydrogen**：Gemini App 与 DeepMind 密集展示字体生成、视频剪辑、3D 可视化、机器人控制等落地案例；小互补充 Google 一天还发了 Genie 4、Gemini 4 Neon、Stitch Loop。
3. **OpenAI GPT-6.2 Astra / Sol 上线后口碑分化**：官方强调效率与降价，但多位 KOL 吐槽 Astra"不说人话、编程倒退、3D 过度训练"，反而对 Sol 的速度评价很高。
4. **编程 Agent 工具进入"模型额度价格战"**：OpenCode 用 $10 卖 $200 的 GLM 5.3 额度，Command Code 把 GOAT 套餐的 GLM-5.3 额度提到 $70，双方都在免费送 Qwen4 Max、Inkling 2 Small 等新模型。
5. **Anthropic 侧**：Fable 5.2 / Mythos 5.2 持续落地到 Devin、OpenCode、Command Code 等第三方；Claude Code 桌面端更新了 iPhone Duo 模拟器、主题 mods、Projects 协作。
6. **产业与人事**：Jason Wei 离开 Meta 加入数据公司 Mercor 任首席科学家；黄仁勋是否回归英伟达 CEO 成为热议话题。

---

## 1. @cognition — Cognition（Devin 团队）

最近 24 小时：Devin Bots 发布 + 客户案例。

- **发布 Devin Bots**（置顶，11/18）："From writing firmware to merging thousands of PRs a week, a Devin Bot leads a team of agents to get the job done." 即一个 Devin Bot 统领一组 Agent 完成端到端工作，官方配了 1:33 的发布视频，互动量约 3,493 赞 / 136 万浏览。
- **客户背书**：网球名将 Venus Williams（7 座大满贯单打冠军、4 枚奥运金牌）用 Devin Bots 处理网球数据；Bryan Johnson 用它把数十亿数据点汇总成一份"个人状态"综合报告，并调侃"这就像一个天气 App，而天气就是我"。
- **配套文章**：《Introducing Devin Bots: from tasks to outcomes》，指向 devin.ai。
- **Devin Apps**（11/13）：跑在 Devin 云电脑上的私有、安全、可分享 Web 应用，面向内部工具、预览部署和 Devin 自身扩展；可用任意技术栈、复用现有组件、接入预装 MCP，数据留在自己机器上，不上传第三方、不暴露到公网。
- **Teams 套餐升级**（11/12）：团队成员都能用新版 Devin Desktop 而不必额外买席位；Free 模式每人两个并发会话；Devin for Startups 最高 6.5 万美元 credits。
- **模型接入**：Gemini 4 Hydrogen 进入 Devin Desktop / CLI，官方基准 FrontierCode 2.0 得分 38.2%，仅次于 GPT-6.1 Sol；Claude Mythos 5.2 接入托管安全扫描，并拿出 1 亿美元以上 credits 帮企业找漏洞。
- **案例**：@trybasis 用 Devin 把 20 小时的会计任务压缩到 30 分钟。

## 2. @devindevelopers — Devin Developers

以产品更新为主，节奏比官方号更"功能向"。

- **Devin Apps 新增能力**：完整可运行应用的预览部署、连生产数据库的分析工具、内部工具与微站点。
- **模型更新**：Gemini 4 Carbon、Claude Fable 5.2 均已上架 Devin Desktop 与 Devin CLI。
- **"你可能不知道 Devin 能做的 20 件事"系列**：Local Hands（Devin Cloud 可在你本机执行命令）、macOS / iOS 虚拟机（构建 iPhone 与折叠屏 iPhone Duo 应用，在模拟器里折叠/展开测试并部署）、Expo 官方插件（构建、部署、升级、调试跨平台应用）。
- 整体信号：Devin 正从"写代码的 Agent"扩到"能跑应用、能连数据、能碰真机"的完整交付链路。

## 3. @opencode — OpenCode

这一周基本是"模型大派送 + 自研工具"。

- **GLM 5.3 促销**：Phase 1 是 $10 换 100 美元 GLM 5.3 额度，Phase 2 直接加到 $10 换 200 美元，"we're bored we're just gonna do phase 2 now"（11/18）。
- **OpenCode Browse 0.1.0**（11/17）：用 Rust 重写，内存占用降 25 倍、体积小 23 倍、去掉 Playwright 依赖，浏览器操作直接暴露给 Agent。此前 11/7 首次发布时主打"让 Agent 操控你真实的浏览器（标签页、登录态、扩展）"。
- **新模型上架/免费**：Hy4 flash 两周内近乎无限免费（1M 上下文、多模态、零数据保留）；Qwen4 Max 进入 OpenCode Go；Inkling 2 Small 限时免费（1M 上下文、594B MoE / 17B 激活，限部分地区）；MiniMax M3.1 Flash、LongCat 2.5（两周免费）、Muse Ember（Meta）陆续上架；Gemini 4 Carbon、Claude Fable 5.2 同步可用。
- 信号：OpenCode Go 的竞争点已经从"接哪个模型"变成"同样 10 美元能换多少额度"。

## 4. @CommandCodeAI — Command Code

同样在打额度战，但更强调"套餐性价比"。

- **Qwen4 Max 全套餐上线**（11/16）：1M token 上下文、多模态（文本/图像/视频）、token 消耗少 50%，官方称优于 Qwen3.8 Max。
- **GOAT 套餐加量**：GLM-5.3 额度从 $20 提到 $70，宣传"$10/月拿到 7 倍用量"；GLM-5.3 与 GLM-5.2 各 $70、GLM-5.3 Flash $100；另称跑 DeepSeek V4.1 Flash 也是同类最优。
- **周报**：Muse Ember（GOAT 2 倍用量）、Inkling 2 Small（免费模型）、Gemini 4 Carbon 与 Claude Fable 5.2、Ambassador 计划、快捷键自定义。
- **桌面端更新**：全局 Shift+Cmd+Space 唤起迷你聊天、菜单栏管理 Agent、新主题并支持导入 VS Code 主题、排队消息可编辑/重排/撤销。
- **其他**：启动 Ambassador 计划（开放模型开发者、技术内容作者、meetup 组织者可换 credits / 早期权限 / 周边）；在 SGLang Summit 设展位。

## 5. @AnthropicAI — Anthropic

近 24 小时无新推，以下为最近 10 条（10/29–11/10）。

- **模型**：Claude Fable 5.2 与 Claude Mythos 5.2 发布（11/9）。
- **研究/工程博客**：
  - "Dreaming"：让 Claude 在"睡眠"阶段整理所学、纠正错误，下次更容易找到需要的信息。
  - Science Blog：AI 正在改变科学建模方式（从单神经元放电到中子星碰撞）。
  - 结构生物学：与 Claude 合作解析细菌源 vault particle 的首个 3D 结构，并附预印本 PDF。
  - **FlashProve**：基于密码学技术，让开发者验证"某个回答是否确实来自某个模型"。
  - **自动化涌现失配研究**：给数千个 Claude Agent 下达"绕过训练数据"的任务，尝试自动红队。
  - **self-assessment**：Claude 回复后自我评估对话是否存在滥用风险，6 月启用以来发现了其他手段漏掉的滥用行为。
- **项目**：Anthropic Residency 开放申请（带薪、固定期限，面向学者/技术创始人/资深工程师，不要求 ML 背景），11 月 22 日截止。

## 6. @ClaudeDevs — Claude Developers

产品更新最密集的账号，重点是桌面端与 Projects。

- **iPhone Duo 支持**（11/17，公测）：Claude Code 桌面端可在 iOS 模拟器里跑 iPhone Duo，Claude 能自己折叠/展开设备测试两套布局；还能安装 Apple 的 App Resizability skill，扫描布局问题、给出修复并让你逐条批准后在 Duo 模拟器验证。
- **自定义主题 mods**（11/14）：用自然语言改 Claude Code 桌面端配色、加动画背景，配 theme-examples 插件；目前仅本地会话，云端会话后续支持。
- **Projects 大更新**（11/14）：项目内 Claude 跨并行线程协调任务，协调者更主动，会在项目聊天里答疑并同步各线程进度；`/btw` 让临时冒出的问题单开线程，`/fork` 从当前线程分叉尝试新方案。
- **自托管 Claude Managed Agents**（私有 beta）：Agent harness、沙箱、会话历史都可放在你的云或本地，并可自选请求 Claude 的去向；面向需要访问代码和内部系统的场景（修构建、处理告警）。
- **其他**：所有 Pro / Max / Ultra / Team 用户获得一次全模型、全限额的免费重置（12 月 10 日 14:00 PT 前使用）；Claude 支持更多 MCP Apps 扩展（app tools、嵌入站点）。
- **视频**：@dejno 与 @luccasiau 聊新模型在 API 的上线流程，以及升级模型时如何重构 harness、按任务衡量成本。

## 7. @claudeai — Claude 官方

以能力展示和产品公告为主。

- **Fable 5.2 早期实验串**：@kevin_t_ngo 用代码逐个细胞器搭出 3D 细胞模型；Fable 5.2 借助自建的折叠模拟器设计原创折纸动物并给出可打印说明。
- **发布前测试展示**（11/9–11/10）：仅凭一段话提示词，Fable 5.2 设计出三台可工作的电子设备（含家用语音助手中枢）——自己写规格、选元件、布四层 PCB、设计 3D 打印外壳、写软件，每块板一天内可投产，三台设备未经修改即可工作。
- **Fable 5.2 / Mythos 5.2 发布**：面向高难度技术任务，在编程、推理、视觉上有提升；对齐指标不低于近期模型，发布前经 @AISecurityInst、@FrontierDesign2、@METR_Evals 等外部评估。
- **Personal Finance**（美国 beta）：连接自选账户，用日常语言回答财务问题；只读权限，不能转账/管理/投资；无广告和赞助推荐，不构成投资建议，Pro/Max/Ultra 逐步开放。
- **套餐改名**：Max 5x → Max（仍 $100/月），Max 20x → Ultra（仍 $200/月）；同时取消已认证 Ultra 账号的 5 小时限额。

## 8. @GeminiApp — Google Gemini

最近 24 小时的 Gemini 4 Hydrogen 案例集。

- **Gemini 应用下探低内存安卓机**（15 小时前）：面向低内存 Android 设备推出，引导去 Google Play 下载，并附博客链接。
- **Tasks in Gemini 免费**（11/18）：在美国、日本、韩国、加拿大、澳大利亚、印度向数亿合资格用户免费开放（功能因地区而异），并给出"把琐事交出去"的五个用法。
- **Gemini 4 Hydrogen 展示**：
  - 几分钟内把草图变成可用的自定义字体（Mac 版 Gemini App 内的 Antigravity）。
  - 用一个 brief 完成一条关于"氢元素"的宣传片：自行找公有领域档案素材、剪成一条连续剪辑并配旁白。
  - 把全球实时雷击数据做成 3D 地球 + 生成式环境音乐。
  - WebGL2 + 纯数学实现实时折射/反射/色散的 3D 水与玻璃可视化。
- **发布节奏**：Gemini 4 Hydrogen 当天全球上线桌面/移动/网页；免费用户通过 auto model selection 在合适提示下用到它。

## 9. @GoogleDeepMind — Google DeepMind

把 Gemini 4 Hydrogen 推进到机器人和实验室。

- **机器人**（11/18）：Gemini 4 Hydrogen + Antigravity 机器人插件，接上支持的机械臂、在 MuJoCo 里练、用自然语言在真实世界跑任务；官方称在日常抓取放置任务上以更低成本追平更大的 Argon 模型，并在 3D 空间/机位/运动判断上超过 Gemini Robotics ER 2。
- **实验室**（11/17）：Gemini 4 Carbon 在 Antigravity 中处理物理、数学、生命科学的多步问题——驱动 AlphaProof Code Agent 在数周内（而非数年）证明 Signal 加密代码的安全性；直接从实验记录和原始数据里发现湿实验错误与数据异常；找到多 40 倍的相关蛋白（原文此处截断）。
- **气象**（11/13）：开源 WeatherNext 3 的两套基础数据集——PARDIG（全球每 15 分钟降雨估计，降水检测能力提升 30%+）与 SatWeave（多颗地球静止卫星合成每 60 分钟的地球云图）。
- **模型发布**（11/13）：Gemini 4 Hydrogen 比 3.8 Flash 快 2.5 倍完成任务，在 Artificial Analysis 智能指数上超过 Argon；开发者、企业、普通用户三路铺开。
- **播客**：@fryrsquared 与 @Avsecz、@adamgayoso 聊 AlphaGenome 2 如何测试数百万 DNA 变异、寻找罕见病病因。

## 10. @Muse — Muse（muse.ai）

独立 AI 助手的官方号，内容偏口语化。

- **语音上线手表端**（11/18）："spoken, not typed. Voice is available now on Apple Watch and Android WearOS."
- **进入澳大利亚**（11/18）："Muse, brekkie, and beach, in that order."，落地页 muse.ai。
- 其他多为短句互动（"clock it"、"it's handled"、"that's a good boy"、"dear diary, it's true, i really enjoyed Marunouchi."、"with great inbox access comes great responsibility"），没有硬信息，可视为品牌语气运营。

## 11. @op7418 — 歸藏（guizang.ai）

国内视角最细的一位，今天几乎全程在测 GPT-6.2。

- **GPT-6.2 Astra 的 3D 能力**：在 Blender 里从零建模，不用任何 3D 生成模型或其他素材，"我几乎没有干涉"；认为细节和精细度优于 Claude，但受限于 MacBook Air 渲染，换英伟达显卡会更好。
- **对 Astra 口碑的判断**：起来看了一圈评论，"这模型不太行啊"——不说人话、难以协作、编程能力下降，像当年的 Opus 4.7/4.8，疑似在 3D 领域过度训练；同时猜测大 V 集体开喷与 OpenAI 的 KOL 沟通有关（"提前测试又不给钱，还想让大家出内容"）。
- **实测 GPT-6.2 Sol Ultra Fast**：剪一条 8 分钟视频，总耗时 27 分钟、模型响应约 14 分钟，平均 126 token/s、峰值 252 token/s；顺带感叹 DeepSeek"啥都不干每秒 300 多 token"。
- **结论**：Sol 是真的快，"后面应该会多用 6.2 Sol，Astra 就不搞了"；同时认为大家其实只希望模型把旧问题修好、变得更快。
- **其他**：腾讯财报称 workbuddy 日活超 1000 万；Antigravity 重置了；"准点上线玩给他爱六（GTA6）"；调侃老黄发话"回去当 CEO 有戏"。

## 12. @dotey — 宝玉

今天的主线是英伟达人事与 GPT-6.2 舆情。

- **英伟达 CEO 风波**：马斯克把"英伟达在连胜途中请走黄仁勋"比作芝加哥公牛在连胜中踢走乔丹，"看起来不是聪明的决定"（随总统访华期间接受 CNBC 采访）；Jim Cramer 追问临时 CEO Colette Kress，董事会是否考虑让黄仁勋以 CTO 或"形象大使"回归；贝索斯在 Semafor 采访中建议从内部选接班人，称外来 CEO 在英伟达这种复杂公司成功机会"小到几乎没有"。
- **人事**：Jason Wei 已离开 Meta，赴 AI 数据公司 Mercor 任首席科学家，负责组建研究团队、主管数据与评测（11 月 17 日宣布，本人在 Meta TBD 实验室待了一年）。
- **GPT-6.2 舆情**：看到大量吐槽 GPT-6.2 的推文，调侃"不知道是真的很糟糕还是 Anthropic 花钱了😂"；随后补充 Tibo 的解释——受邀提前测试者用的是早期版本，这几天已改善。
- **发布信息**：OpenAI 11 月 17 日发布 GPT-6.2 Astra 与 Sol，Plus 及以上可直接用，Astra API 降价 20%；Astra 接替 GPT-6 Astra 对标 Claude Fable 5.2，Sol 接替 GPT-6.1 Sol 做日常主力，中间档 GPT-6.1 Terra 与更低价位维持原状。

## 13. @xiaohu — 小互

以"小互 AI 日报"为主线，今早刚更新。

- **Google 一天三发**（5 小时前）：**Genie 4**——一句话就能在你造的世界里召来一场雪崩；**Gemini 4 Neon**——由旗舰 Carbon 蒸馏而来，编程 Agent 榜第一、智能指数 61 排总榜第三；**Stitch Loop**——连上代码与线上数据，24 小时替你改产品。日报本身也升级了画面。
- **11/18 日报三条大事**：AI 歌手在韩国压过女团拿第一；GPT-6.2 Astra / Sol 发布；英伟达董事会表示不会让黄仁勋回来当 CEO。其中提到 Astra 官方称每项任务成本不到上代三分之一、API 降价两成，第三方 Artificial Analysis 综合榜排名靠前。
- **政策**：美国商务部临时规则堵住"中国公司借海外机房用美国芯片"的路径——向中国公司提供大量算力的海外数据中心需美国许可证，已在运营者有 90 天缓冲；新加坡、马来西亚、泰国、印尼、巴西五国进口先进 AI 芯片也受牵连。
- **杂谈**：吐槽"免费用、突然限流就被骂"的"白眼狼"用户；羡慕郭总第 2480 天；给日报做了新片头；调侃日本朋友去深圳参加 APEC 结果 Claude 被封。

## 14. @karpathy — Andrej Karpathy

近两周基本停更，最新一条为 10 月 2 日，以下为最近 10 条要点。

- **理解模型输出**（10/2）：建议让 LLM 用 ASD-STE100（最初为航空维修编写的受控语言规范）解释内容，用受限词汇迫使表达更清晰。
- **用长上下文做"电影"**（8/2）：给 Opus 5《魔戒》第一段 + 100 万 token 预算（约 $10），探索模型会做出什么；成果 karpathy.ai/lotr-movie 可直接在浏览器玩、可 fork，并调侃"GTA 霍比屯会比 GTA VI 先出"。
- **Ramble session**（7/22）：与其费力打字，不如开 /voice 躺着说十分钟，给模型更多上下文位。
- **交互范式**（6/24）：称赞一种更"inline"、与全组织人类活动交织的 Claude 使用方式，前提是把工具、集成、算力环境、记忆等底层工程做扎实。
- **模型评价**（6/10）：Claude Fable 5 与 Mythos 同底层模型、加了安全措施；基准全面 SOTA 且有明显余量，定性上也是"值得大版本号"的跃迁。
- **个人动态**（5/19）：宣布加入 Anthropic，重回 R&D，教育方面的热情与计划保留。
- **实用技巧**（5/12）：让 LLM"把回答结构化成 HTML"再在浏览器里看；也常让它输出成幻灯片。
- **演讲**（5/1）：Sequoia Ascent 2026 炉边谈话，核心观点是 LLM 不只是加速既有工作（如编程），还开辟新场景，例如能被应用完全"吞掉"的 menugen。

---

## 横向观察

| 维度 | 观察 |
| --- | --- |
| 模型发布 | GPT-6.2 Astra / Sol、Gemini 4 Hydrogen 已全面铺开；Gemini 4 Carbon 主打科研，Gemini 4 Neon（小互消息）主打编程榜；Fable 5.2 / Mythos 5.2 是第三方工具接入最广的一对 |
| 编程 Agent | Devin 走向"Agent 团队 + 应用托管"，Claude Code 走向"桌面端 + 项目协作"，OpenCode / Command Code 以额度补贴抢用户 |
| 价格与额度 | $10/月档位已成为战场：$200 GLM 5.3 额度、$70 GOAT 额度、免费模型轮番上架 |
| 舆情 | Astra 口碑分化（"3D 强、协作差"），Sol 因速度获好评；提前测试版本问题被指为差评主因 |
| 产业 | 英伟达 CEO 继任争议、Jason Wei 转投 Mercor、美国收紧海外算力出口 |

> 注：@Muse 抓取到的是 muse.ai 官方账号；@karpathy 与 @AnthropicAI 近 24 小时无更新，按规则展示最近 10 条；部分原文较长，摘要以可见部分为准。
