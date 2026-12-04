# X 科技 KOL 每日观察 · 2026-11-21

> 数据来源：X（Twitter）公开时间线，通过浏览器抓取每个账号最近 24 小时的推文；24 小时内没有更新的账号，取最近 10 条并在小节中注明。
> 抓取时间：2026-11-21 08:50 CST。共 14 个账号。

## 今日要点

1. **Anthropic 上市次日股价跳水**：IPO 定价 $83、首日一度报 $96.86，今天盘前已跌到 $87、逼近发行价，并带崩半导体板块。op7418 直呼"这跌得有点离谱"，小互则发了一句"美股崩盘了 🙃"。官方在 IPO 次日发布联合创始人回顾视频。
2. **"黎曼猜想被证明"的说法开始流传**：op7418 转述一位 Anthropic 数学家的说法并附了一个 PDF，目前只有个人声明，没有正式论文或同行评审，宜当作待核实的消息。
3. **Muse 一天连发多项能力**：Muse 专属邮箱（`@muse.ai` 用户名可抢注、可代收发邮件）、Chrome 扩展、Marketplace 拍照自动写商品描述与定价、促销码聚合。领邮箱那条推文拿到 3,498 赞，是今天互动最高的产品发布。
4. **Gemini 侧继续铺量**：Gemini App 用视频模型 Gemini Omni 1.2 Flash 上线 GIF 生成；DeepMind 展示 Neon 在 Antigravity 里按勃朗峰真实地形生成的滑雪模拟器；Google 同步促销，AI Plus 与年度 Pro 最高 5 折（至 11/26）。
5. **Command Code 打免费/折扣牌**：Glyph Cluster 与 Flint 免费、MiniMax M3 五折，延续上周 Codemode 把 MCP 工具调用脚本化的叙事。
6. **中文圈的两个方法论讨论**：dotey 借 Sean Goedecke 的文章谈"没人能理解整个代码库，AI 也一样，靠测试、审查和截图证据兜底"；小互实测企业知识库 lumimax（跨文件问答、冲突检测、MCP 接入 Codex/Claude）。

---

## 1. @cognition — Cognition（Devin 团队）

最近 24 小时 1 条新推，其余为最近 10 条里的延续内容。

- **Manim 的维护交给 Devin Bot**（今天 00:18，1,170 赞）：Manim 是 @3blue1brown 背后的开源动画系统，现有 96.6k stars、7,936 forks、每月 25 万次下载，维护量已经很大；Grant Sanderson 搭了一个 Devin Bot 来帮忙，官方另发了一条博客链接。
- **Gemini 4 Neon 评测**（11-20 07:04）：FrontierCode 2.0 上得 46.2%、每题成本 $4.38，仅比 Opus 5.5 低不到一分、成本约为三分之一，是 Gemini 系列最强的一档。
- **Devin Security Threats**（11-20 05:33）：针对本周激增的 Java4Shell、NGINX2Root 等漏洞，上线"新披露漏洞托管索引"，可在 Devin 里一键扫描并修复。
- **DevinDash**（11-20 02:47）：用 DoorDash MCP + Devin Bot 点外卖，创业公司可领 $1,000 DoorDash 额度。
- **客户案例**：Exa 工程师用 Bot 管训练任务与 CI；Venus Williams 用它分析网球数据；Bryan Johnson 用它汇总数十亿数据点。

## 2. @devindevelopers — Devin Developers

最近 24 小时无新推（最近一条为 11-20 07:30 CST），以下为最近 10 条。

- **Gemini 4 Neon 上线**（11-20 07:05）：Devin Desktop 与 Devin CLI 均可试用，官方称在 FrontierCode 2.0 上"与前沿模型持平"。
- **Botmaxxing 系列**：与 @samyok 的 "Devin Bots、Poke 和 DoorDashmaxxing" 直播（11-20 07:30）；"用 Devin 运营一家游戏工作室"（11-19 07:05）。
- **上市造势**：Devin Bots 发布时在旧金山 Embarcadero 办了一场无人机灯光秀（11-18 10:24）。
- **产品**：Devin Apps 支持完整应用预览部署、连生产库的分析工具、内部工具与微站点；此前已陆续接入 Gemini 4 Carbon、Claude Fable 5.2。

## 3. @opencode — OpenCode

最近 24 小时无新推（最近一条为 11-19 14:08 CST），以下为最近 10 条。

- **GTA6 寻宝**（11-19 14:08）：在 GTA6 里找到并晒出 Dax 最爱的冰淇淋店（提示：Peacock Bay），送一年 OpenCode Go，3,497 赞。
- **自建算力**（11-19 08:41）：当天 44% 的 token 由自家 GPU 服务，约 16T token，未来几个月还有 10 倍硬件上线。
- **Hy4 flash 意外走红**（11-19 01:28）：继续在 OpenCode 独家免费 10 天。
- **额度战**：置顶仍是"$10 换 $500 GLM 5.3"（1 万赞），此前 Phase 2 是 $200。
- **工具侧**：OpenCode Browse 0.1.0 用 Rust 重写（内存降 25 倍、体积小 23 倍、移除 Playwright 依赖），浏览操作直接暴露给 Agent。

## 4. @CommandCodeAI — Command Code

最近 24 小时 1 条新推。

- **免费与折扣模型**（今天 02:43）：Glyph Cluster（免费）、Flint（免费）、MiniMax M3（五折），全套餐可用。
- **Codemode**（11-20 02:59）：Agent 把多个 MCP 工具调用串成一个脚本一次执行；官方对比 demo 显示往返次数 44→3、输入 token 108K→79K，可在 Settings 中开启。
- **近期接入**：Gemini 4 Neon（1M 上下文，Pro/Max/API）、GPT-6.2 Astra 与 Sol、Flint by Recursive、Hy4 flash、Qwen4 Max。
- **控制与套餐**：可为每个 subagent 单独设置模型与推理强度；GOAT $10/月给 $70 GLM-5.3、$70 GLM-5.2、$100 GLM-5.3 Flash。

## 5. @AnthropicAI — Anthropic

最近 24 小时 1 条新推，其余是 IPO 相关内容。

- **联合创始人回顾视频**（今天 00:57，3,645 赞）：Dario Amodei、Daniela Amodei、Tom Brown、Jack Clark、Jared Kaplan、Sam McCandlish、Chris Olah 讲述"走到今天的故事"。
- **Dario 的 IPO 致辞**（11-20 01:01，1.2 万赞）：从父亲因病去世讲起，称足够强的 AI 与人类协作"有望把一百年的科学与医学进步压缩到十年"，并强调会主动把控训练与部署节奏、不向商业或政治压力低头。
- **上市时间线**：11-19 定价 $83/股，11-19 在纳斯达克开始交易；敲钟视频（11-19 23:02）拿到 11 万赞。

## 6. @ClaudeDevs — Claude Developers

最近 24 小时无新推，以下为最近 10 条（11/10–11/18）。

- **更快的发布通道**（11-18 06:35）：Windows / Mac 桌面端可在 Settings > Desktop app 切到 Latest 通道，比 Stable 更早拿到修复，但稳定性略低。
- **Code Mode（实验）**（11-18 05:18）：Claude 自己写脚本把工具串联起来，还能在长命令运行期间先回答你；用 `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1` 开启。
- **Linked billing（beta）**（11-18 02:00）：Factory、Linear、Ramp 等平台的用户可通过 Claude Platform 组织付 API 费用，不必共享 API key。
- **验证驱动编程**（11-17 06:31）：Claude Code 团队谈"能验证自己工作的 Claude 写得更好"——测试、基准、端到端运行如今都很便宜。
- **iPhone Duo**（11-17 05:18，公测）：桌面端在 iOS 模拟器里跑 Duo，Claude 可自己折叠/展开设备测试两套布局。
- **桌面端主题 mods**（11-14 07:59）：用自然语言改配色、加动画背景，目前支持本地会话。
- **Projects 更新**（11-14 06:51）：项目内 Claude 跨并行线程协调，`/btw` 单开线程、`/fork` 分叉尝试。
- **自托管 Managed Agents**（私有 beta）：Agent harness、沙箱、会话历史放在自有云或本地。
- **免费重置**：所有 Pro / Max / Ultra / Team 用户可在 12 月 10 日 14:00 PT 前使用一次全模型、全限额重置。
- **MCP Apps 扩展**（11-11 02:51）：支持 app tools 与嵌入式站点，完整应用可以跑在 Claude 里。

## 7. @claudeai — Claude

最近 24 小时无新推（最近一条为 11-19 23:03 CST），以下为最近 10 条。

- **Claude Corps 落地**（11-19 23:03）：Montgomery County Food Bank 等非营利机构确认参与首批计划。
- **Claude Meetings**（11-13 04:16，8.1 万赞）：把 Claude 拉进团队视频会议，边聊边产出文档、白板等。
- **Whiteboards / Sheets / Data**（11-11 01:26，6.4 万赞）：白板、表格与数据叙事三件套开始滚动发布。
- **Fable 5.2 早期实验串**（11-10）：从一段话生成细胞 3D 模型、折纸动物、三块可工作的电子设备。
- **Fable 5.2 / Mythos 5.2 发布**（11-10 02:58，9.6 万赞）。
- **Personal Finance**（11-06 02:00，4.6 万赞）：美国 beta，只读连接账户、无广告与推荐。

## 8. @GeminiApp — Gemini

最近 24 小时 2 条新推。

- **GIF 生成上线**（今天 00:17–00:18）：用最新的视频模型 Gemini Omni 1.2 Flash，在主聊天或图片/视频工具里选 GIF 格式，可做循环照片效果、表情包等；面向所有 Google AI 订阅用户，美、日、韩、澳、加、英、德、法免费。
- **近期动态**：Mac 版 computer use 向美区 Plus/Pro/Ultra 推送（11-20 04:26）；Gemini 4 Neon 上线（11-19 05:37）；Tasks 免费开放（11-18 08:05）；支持低内存 Android 设备（11-19 01:08）。

## 9. @GoogleDeepMind — Google DeepMind

最近 24 小时 1 条新推。

- **Neon 的勃朗峰滑雪模拟器**（今天 01:11，1,967 赞）：按勃朗峰真实地形、在 Antigravity 里生成，自定义 shader、零预制 3D 模型，实时渲染雪面刻痕与雪崩，附可试玩链接。
- **近期**：Koray Kavukcuoglu 在播客里谈"AGI 不会有单一基准"（11-20 04:52）；Neon 在 Artificial Analysis 智能指数得 61 分、总榜第 3（11-19 05:34）；Genie 4 进入 Project Genie（置顶）。

## 10. @Muse — Meta 的个人 AI Agent

最近 24 小时 6 条新推，是今天最活跃的账号。

- **Muse 有了自己的邮箱**（今天 10:22 CST，3,498 赞）：可抢注 `@muse.ai` 用户名，Muse 能代你收发邮件，入口在头像 → mail。
- **Chrome 扩展**（今天 10:18）：把 Muse 带进浏览过程，边看网页边干活。
- **Marketplace 一键挂售**（今天 05:04）：拍张照，Muse 换干净背景、写商品描述、建议价格，确认后才发布。
- **促销码聚合**（今天 03:58，1,180 赞）：不用再到处找 promo code，直接问 Muse。
- **一周回顾串**（今天 06:30）："We saw, we sold, we traveled"；另有一条 "Mirror, mirror on the phone"。
- 玩梗一条："GTA got so realistic you need a Muse now"（今天 07:14）。

## 11. @op7418 — 归藏

最近 24 小时 3 条新推。

- **"Anthropic 数学家证明黎曼猜想"**（今天 00:59）：只说"他发了个 PDF"并附链接（alpo.ge/remark.pdf），没有论文标题、机构或评审信息，建议当作待核实的说法。
- **Anthropic 股价**（11-20 20:49）：盘前跌到 $87，逼近 $83 发行价，还带崩了半导体与全球市场。
- **补充**：今天 01:05 单独转发了那个 PDF 链接。
- **更早**：Genie 4 开放 API（11-20 05:01）；评价 Gemini 4 Neon"在自己的任务上可以平替 Opus 5.5"（11-19 12:17）。

## 12. @dotey — 宝玉

最近 24 小时 6 条新推，内容最密。

- **"没人理解整个代码库"**（今天 08:27）：Sean Goedecke 认为大项目里程序员只理解自己负责的一块是常态、也是最好状态。宝玉引申到 Agent：一个会话里理解整个项目不现实，靠自动化测试兜底，AI Review 大部分代码、人只看关键部分；另一个手段是让 Agent 提供证据，比如改前/改后截图，甚至自己模拟 API 响应生成多场景截图。
- **Gemini 促销**（今天 03:09）：即日起至 11/26，Google AI Plus 与年度 Pro 最高 5 折。
- **GPT-6.2 Sol 实测**（11-20 15:13）：简单任务还行，复杂的写代码任务比 Opus 5.5 差得不止一点，干完还得 Opus 5.5 擦屁股，"还不如一开始就让 Opus 5.5 去做"。
- **936 个 AI 写 936 篇论文**（11-20 14:56）：alphaXiv 联合 MIT、斯坦福等 11/19 发布报告，8–11 月 35 个实验室接入 936 个智能体，人只给算力和方向；AI 评委认为论文比人类更严谨，但新意不如人类。
- **Lauren Tan 的自动化指南**（11-20 14:41）：核心是先讲清目标、再教 bot 怎么做；宝玉的分歧点是他更希望 AI 自己会找方法。
- **辟谣**（11-20 15:00）：黄仁勋"创办新公司"的视频是旧的，被到处误转。
- **更早**：Dario IPO 致辞中译（11-20 07:17）、Claude Code 团队代码审查实践（11-20 07:14）、《程序员不死，只是凋零》（11-20 02:56）、《图解 Skill》英文版即将发售（11-19 11:51）。

## 13. @xiaohu — 小互

最近 24 小时 4 条新推。

- **"美股崩盘了 🙃"**（今天 00:43）。
- **企业知识库 lumimax**（11-20 13:10，304 赞）：做企业 AI 化改造最难的是数据对接与知识库；lumimax 先把资料"编译"成互相链接的知识再检索。他用英伟达 6 个季度 40 份财报 + 10 篇 RAG 论文实测：跨文件提问、答案带出处、冲突检测、知识图谱与增量更新、通过 MCP 给 Codex/Claude 调用。
- **换订阅**（11-20 11:07）：取消 ChatGPT Pro、开通 Google Ultra，"渣男的日常"。
- **更早**：吐槽 Anthropic 敲钟仪式"像 AI 生成"（11-19 23:51）；跟 Devin 的 Poke 机器人讨价还价拿到 $149 + $200 额度；实测即梦 Seedance 2.5 的 4K 生成，称 AI 视频进入超清阶段（11-19 22:08）。

## 14. @karpathy — Andrej Karpathy

最近 24 小时无新推，以下为最近 10 条（11/1–11/8）。

- **TristanTube**（11-08 01:07）：把 Tristan 的 YouTube 频道榜单做成 47K 个"超极客视频"的站点，带 TV 模式，Claude Code 3 分钟一次成型。
- **HackerTube**（11-02 02:14，5.2 万赞）：让 Claude 从 20 年 HN 的 4,300 万条评论里筛出 6,454 个反复被推荐的项目，Opus 5.5 约 2 小时完成。
- **LLM 能力认知的"漏斗"**（10-12）：约 60 亿人（75% 人口）几乎没接触过前沿模型，理解差距在扩大。
- **"Land or Water?" 评测**（10-02）：给模型经纬度、问陆地还是水，问 16,200 次画成图，模型"知道"。
- **ASD-STE100**（10-02，5.6 万赞）：用航空受控语言规范让模型解释复杂内容。
- **LotR 电影**（8-03）：给《魔戒》第一段和 1M token 预算，看 Opus 5 会做出什么。
- **长语音闲聊**（7-22）、**Claude 内联协作范式**（6-24）、**SpaceX**（6-13）、**加入 Anthropic**（5-19，14 万赞）。

---

> 说明：X 时间线对部分长推文做了截断（"显示更多"），摘录保留了主体内容；24 小时窗口按抓取时刻 08:50 CST 向前推 24 小时计算。@Muse 经确认为 Meta 的个人 AI Agent 官方账号。
