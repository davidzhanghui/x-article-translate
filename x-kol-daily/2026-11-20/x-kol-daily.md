# X 科技 KOL 每日观察 · 2026-11-20

> 数据来源：X（Twitter）公开时间线，通过浏览器抓取每个账号最近 24 小时的推文；24 小时内没有更新的账号，取最近 10 条。
> 抓取时间：2026-11-20 09:40 CST。共 14 个账号。

## 今日要点

1. **Anthropic 正式登陆纳斯达克**：IPO 定价 $83/股，11 月 19 日开始交易，盘初一度报 $96.86（+16.7%）。Dario Amodei 发布长文致辞，承诺"不向商业或政治压力低头"；官方敲钟视频 1:11，一句 "What we make of this moment, will make this moment." 拿到 745 万浏览。
2. **Gemini 4 Neon 一夜铺满生态**：Google 官方、Gemini App、Devin、Command Code 同步上线；Artificial Analysis 智能指数 61 分排第 3，Cognition 的自有基准 FrontierCode 2.0 得分 46.2%、每题成本 $4.38，"离 Opus 5.5 只差一个点、价格约为三分之一"。
3. **Claude Code 的代码审查被 AI 接管**：dotey 长文拆解 Anthropic 内部实践——AI 审查后查出实质问题的 PR 比例从 16% 升到 54%，合并量翻倍、回滚少 40%，目标是 90% 的 PR 无需第二个人签字。
4. **Cognition 两条新产品线**：Devin Security Threats（漏洞索引 + 一键扫描修复）和 DevinDash（DoorDash MCP 点外卖）；另外用 Poke 机器人"说服即送额度"的活动被小互玩成了讨价还价现场。
5. **编程 Agent 的入口战继续**：Command Code 上线 Codemode（工具链脚本化，往返次数 44→3）；OpenCode 把 GLM 5.3 额度加到"$10 换 $500"，并透露 44% token 已跑在自有 GPU 上。
6. **国内视角**：op7418 认为 Neon 在自己任务上"可以平替 Opus 5.5"，多模态与动效还原强于 Claude；小互实测即梦 Seedance 2.5 的 4K 生成，称 AI 视频进入超清阶段；dotey 的《图解 Skill》英文版即将发售。

---

## 1. @cognition — Cognition（Devin 团队）

最近 24 小时：模型评测、安全产品、生活化 Demo 三条线。

- **Gemini 4 Neon 接入 Devin**（2 小时前）：在自研基准 FrontierCode 2.0（衡量"这个 PR 该不该合"）上得 46.2%，每题成本 $4.38，与 Opus 5.5 只差不到一分、价格约为三分之一，是 Gemini 系列里最强的一档；现已可在 Devin Desktop 与 Devin CLI 使用。官方博客同步发了 gemini-4-neon 解读。
- **Devin Security Threats**（4 小时前）：针对本周激增的 Java4Shell、NGINX2Root 等漏洞，推出"新披露漏洞托管索引"，与 Devin 打通，可一键扫描并修复。
- **DevinDash**（6 小时前）：用 DoorDash MCP + 一个 Devin Bot 点外卖，附带创业公司 $1,000 DoorDash 额度；Bot 模板已进模板库。
- **客户案例**（9 小时前）：Exa 的工程师把训练任务管理和 CI 都交给 Devin Bots，"去散个步，让 Bots 自己炒菜"。
- **延续热度**：置顶仍是 Devin Bots 发布（一个 Bot 带一队 Agent）；Venus Williams 用它分析网球数据、Bryan Johnson 用它汇总数十亿数据点。

## 2. @devindevelopers — Devin Developers

以产品可用性和开发者教育为主。

- **Gemini 4 Neon 上线**（2 小时前）：Devin Desktop 与 Devin CLI 均可试用，官方称在 FrontierCode 2.0 上"与前沿模型持平"，附下载入口。
- **Botmaxxing 系列**（11/19 早）：用 Devin 运营一家游戏工作室的演示视频；再往前是与 @samyok 录的 "Devin Bots、Poke 和 DoorDashmaxxing" 直播。
- **D 日营销**：Devin Bots 发布时在旧金山 Embarcadero 办了一场无人机灯光秀。
- **其他**：Devin Apps 新增"完整应用预览部署、连生产库的分析工具、内部工具与微站点"；Gemini 4 Carbon、Claude Fable 5.2 此前已陆续上架。

## 3. @opencode — OpenCode

继续用"玩梗 + 撒额度"维持热度。

- **GTA6 寻宝**（19 小时前）：谁在 GTA6 里找到并晒出 Dax 最爱的冰淇淋店（提示：Peacock Bay），送一年 OpenCode Go；3,287 赞、27 万浏览。
- **自建算力**（11/19 早）：当天 44% 的 token 由自家 GPU 服务，约 16T token，未来几个月还有 10 倍硬件上线。
- **额度战升级**（11/18）："去他的，$10 换 $500 GLM 5.3，到本周末"；此前 Phase 1 是 $100、Phase 2 是 $200，现在直接加到 $500。
- **免费模型**：Hy4 flash 意外走红，未来 10 天在 OpenCode 继续独家免费；此前是"两周近乎无限免费、1M 上下文、多模态、零数据保留"。
- **工具侧**：OpenCode Browse 0.1.0 用 Rust 重写（内存降 25 倍、体积小 23 倍、去掉 Playwright），浏览器操作直接暴露给 Agent。

## 4. @CommandCodeAI — Command Code

产品更新 + 新模型接入，本周重点是 Codemode。

- **Codemode**（6 小时前）：让 Agent 把多个 MCP 工具调用串成一个脚本一次执行；官方对比 demo 显示模型往返次数从 44 降到 3、输入 token 从 108K 降到 79K，可在 Settings 中开启。
- **Gemini 4 Neon 上线**（11/19 早）：1M 上下文，Pro / Max / API 均可用。
- **模型阵容**：GPT-6.2 Astra 与 Sol 均已接入；Flint by Recursive 免费（262K 上下文、40B 总参 / 2.5B 激活）；Hy4 flash（224B / 12B、$0.07 输入）；Qwen4 Max（1M、多模态、省 50% token）。
- **Agent 控制**：可以为每个 subagent 单独设置模型与推理强度，主会话跑一个模型、子代理并行跑另一个。
- **套餐**：GOAT $10/月给 $70 GLM-5.3、$70 GLM-5.2、$100 GLM-5.3 Flash，并强调是跑 DeepSeek V4.1 Flash 的性价比之选。

## 5. @AnthropicAI — Anthropic

今天是 IPO 日，官方账号全部围绕上市。

- **敲钟视频**（10 小时前）：1:11 的短片，配文 "What we make of this moment, will make this moment."，745.7 万浏览、9,658 转发、8.3 万赞。
- **Dario 致辞**（8 小时前）：从父亲因病去世、几年后该病变得可治愈讲起，称足够强的 AI 与人类协作"有望把一百年的科学与医学进步压缩到十年"；同时明确"会主动把控训练与部署节奏，不向商业或政治压力低头"，并把策略称为"向上竞速（race to the top）"。
- **IPO 细节**（11/19 早）：定价 $83/股，11 月 19 日在纳斯达克开始交易；市场反馈热烈，$ANT 一度报 $96.86、涨 16.7%。
- **此前一周**：安全评估的 10 条建议（工程博客）、与 Jamie Dimon 的炉边对话、Fable 5.2 / Mythos 5.2 发布、FlashProve 可验证推理、Anthropic Residency 申请（11 月 22 日截止）。

## 6. @ClaudeDevs — Claude Developers

最近 24 小时无新推，以下为最近 10 条（11/10–11/18）。

- **更快的发布通道**（11/18）：Windows / Mac 桌面端可在 Settings > Desktop app 切到 Latest 通道，比 Stable 更早拿到修复，但稳定性略低。
- **Code Mode（实验）**（11/18）：Claude 自己写脚本把工具串联起来，还能在长命令运行期间先回答你；用 `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1` 开启。
- **Linked billing（beta）**（11/18）：Factory、Linear、Ramp 等平台的用户可以通过 Claude Platform 组织付 API 费用，不必共享 API key。
- **验证驱动编程**（11/17）：Claude Code 团队谈"能验证自己工作的 Claude 写得更好"——测试、基准、端到端运行如今都很便宜。
- **iPhone Duo**（11/17，公测）：桌面端在 iOS 模拟器里跑 Duo，Claude 可自己折叠/展开设备测试两套布局；可安装 Apple 的 App Resizability skill 扫布局问题。
- **桌面端主题 mods**（11/14）：用自然语言改配色、加动画背景，目前支持本地会话。
- **Projects 更新**（11/14）：项目内 Claude 跨并行线程协调，`/btw` 单开线程、`/fork` 分叉尝试。
- **自托管 Managed Agents**（私有 beta）：Agent harness、沙箱、会话历史放在自有云或本地。
- **免费重置**：所有 Pro / Max / Ultra / Team 用户可在 12 月 10 日 14:00 PT 前使用一次全模型、全限额重置。

## 7. @claudeai — Claude

两条与 Claude Corps 公益计划相关的推文。

- **感谢参与方**（10 小时前）：转发并致谢 Claude Corps 首批合作项目背后的团队，附人物短片；其中 Montgomery County Food Bank 表示很荣幸成为首批非营利机构，"让 AI 用在该用的地方"。
- **背景**：Claude Corps 是 Anthropic 把 AI 用于公共服务/公益的项目，官网 anthropic.com/claude-corps。
- **此前一周**（最近 10 条内）：Claude Meetings（把 Claude 拉进视频会议，实时产出文档与白板）、Claude Whiteboards / Sheets / Data 开始推送、Fable 5.2 早期实验（用代码搭 3D 细胞、折纸、三天设计三块可制造电路板）。

## 8. @GeminiApp — Gemini App

主线是"计算机操作"与"Tasks 免费"。

- **Mac 端 computer use**（5 小时前）：Gemini 可在后台窗口里点击、滚动、输入，把跨文件夹、应用和网页的任务接过去，屏幕和光标仍归你；演示里它把一张草图变成 Blender 里的绑定 3D 模型。美国英语区、Google AI Plus / Pro / Ultra 订阅者可用。
- **Tasks 免费**（11/18）：面向美国、日本、韩国、加拿大、澳大利亚、印度的数亿用户免费；Chat 用于快问快答，Tasks 用于长项目和周期任务。
- **Gemini 4 Neon**（11/18）：Google AI Pro / Ultra 订阅者在手机、桌面、网页均可用，主打前沿推理 + 快速响应，写作更清晰、读表格/PDF/照片更准。
- **低内存 Android**（11/18）：重新架构后可在低内存设备（含 Android Go 版）流畅运行。
- **演示案例**：Gemini 4 Hydrogen 用 Antigravity 把草图做成可用字体、把公开影像剪成"氢元素"宣传片、把全球实时闪电做成带生成音乐的 3D 地球。

## 9. @GoogleDeepMind — Google DeepMind

Neon 铺开 + 高层访谈。

- **Koray Kavukcuoglu 访谈**（4 小时前）：SVP Koray 认为不会存在"某一个测试或基准"宣告 AGI 到来，真正的进步是模型变得"不那么尖刺"、在日常场景里更可靠；与 Hannah Fry 对谈，附 YouTube / Spotify / Apple Podcasts 链接。
- **Gemini 4 Neon 推送**（11/19 早）：定位在 Carbon 与 Hydrogen 之间，主打复杂软件工程、知识工作与科学；在 Artificial Analysis 智能指数上以 61 分排第 3（xhigh 思考档），API、AI Studio、Android Studio、Gemini App 同步上线。
- **科研与工程**：Gemini 4 Hydrogen 用 Antigravity 把 Google Sheets 变成像素画布；机器人插件可连机械臂、在 MuJoCo 仿真练习后用自然语言下达真实任务；Carbon 在实验室里帮 AlphaProof 证明 Signal 加密代码安全、发现湿实验错误与 40 倍相关蛋白。
- **数据开放**：发布 WeatherNext 3 背后的 PARDIG（15 分钟全球降水，检出率提升 30%+）与 SatWeave（多颗静止卫星合成 60 分钟更新的云图）。

## 10. @Muse — Meta Muse

轻松的消费级 Agent 账号，产品与梗交替。

- **Spaces**（6 小时前）：用户自建的个人空间，示例是 Michelle 把所有想买的东西放在一个"家"里。
- **品牌互动**（4 小时前）：用 "are you the space station? because this is out of this world" 接梗；8 小时前一条纯视频/图片帖无文字。
- **Try On**（11/19 早）：购物时 Muse 会提示你预览衣服上身效果，号称"fit check 之前的 fit check"。
- **语音**（11/18）：Voice 已登陆 Apple Watch 与 Android WearOS，"说，不用打"。
- **地区扩张**：Muse 进入澳大利亚（11/18）；此前在推"帮我找迈阿密机票"等生活场景。
- 注：@Muse 为 muse.ai 官方账号，内容偏消费向，非模型发布号。

## 11. @op7418 — 歸藏

中文圈最活跃的模型实测者之一，今天两条主线：Neon 与 IPO。

- **Genie 4 开放 API**（4 小时前）：惊讶谷歌世界模型 Genie 4 已可通过 API 访问，"计算资源是真的恐怖"。
- **Anthropic 上市**（10 小时前）：在纳斯达克敲钟上市，可以点 `$ANT` 看股票详情。
- **Gemini 4 Neon 实测**（21 小时前）：认为在自己任务上"真的可以平替 Opus 5.5"，多模态和设计/动效还原尤其强——基于参考图再发散，动态内容还原比 Opus 5.5 和 Claude 都好，"是真正的多模态"。
- **吐槽模型命名**（21 小时前）：谷歌在 AI Studio（口误说成 Android Studio）实装元素周期表式模型选择器，"不知道哪个元素是大、哪个是小"。
- **GPT-6.2 观察**：Astra 在 Blender 里从零建模细节不错（MacBook Air 上渲染）；Sol 的 Ultra Fast 模式剪 8 分钟视频耗时 27 分钟、平均 126 token/s、峰值 252 token/s，顺带感叹 DeepSeek "啥都不干"就 300+ token/s；对 Astra 发布后大 V 集体吐槽，猜测是提前测试"不给钱还要内容"的沟通问题。
- **其他**：Fable 5.2 一下午、45 亿 token 做出 30MB 单文件 3D 动作游戏；腾讯财报称 workbuddy 日活超 1000 万。

## 12. @dotey — 宝玉

今天信息密度最高，一篇 Claude Code 代码审查长文值得单独读。

- **Claude Code 如何做代码审查**（2 小时前）：半年多前 Anthropic 内部还是"你给我的 PR 盖章，我就给你的盖章"的"歌舞伎表演"；哈佛研究显示引入 AI 编程 Agent 后 PR 等审查时间平均增加 56%。团队先各自写审查机器人，结果一个 PR 上七个机器人互相打架、来回改出上百次提交；后来合并成一个主审查智能体，内部去重、按严重度排序。
  - **结果**：查出实质问题的 PR 比例 16% → 54%，合并 PR 数量翻倍，回滚减少 40%；目标是 90% 的 PR 除作者外无需第二人签字。
  - **方法**：用自家历史事故 + 引发事故的 PR 建评测集（不用合成 bug），同时看召回率与精确率；用"找问题 Agent + 挑刺验证 Agent"两段式，最后做风险分级（文档类放行、普通改动作者负责、账单/自动更新等要第二人）。
  - **产品化**：Claude Code Review 3 月预览、10 月正式发布，按深度 $5–25/次；根目录 `REVIEW.md` 可写给审查智能体看的规则，每周自动任务会从人的反驳评论里提炼规则。
  - **观点**：审查分三层（风格 / 实现正确性 / 该不该做），自动审查擅长中间层，最上层留给人；团队内部经验是 Opus 5.5 中等推理强度性价比最高。
- **Dario IPO 致辞全文翻译**（2 小时前）：逐段翻译并加注（CRISPR、光遗传学、Daniela 身份等），是本轮传播最完整的中文版本。
- **"程序员不死，只是凋零"**（6 小时前）：从机器语言、汇编、打孔卡到自然语言 + AI 协同，程序员职责一直在随抽象层上移而演进。
- **《图解 Skill》英文版**（21 小时前）：*An Illustrated Guide to Agent Skills* 即将发售，中文版销量已超 10 万册。
- **其他**：Gemini 4 Neon 发布解读（第三名、价格不到 GPT/Claude 旗舰四成）、Anthropic IPO 定价 $83、马斯克把英伟达请走黄仁勋比作公牛踢走乔丹、Jason Wei 离开 Meta 去 Mercor 任首席科学家。

## 13. @xiaohu — 小互

依旧是"体验 + 日报"的节奏。

- **Anthropic 敲钟像 AI 生成**（9 小时前）：调侃全员"透着一丝都不太像真人"。
- **薅 Devin 羊毛**（约 20 小时前起连发多条）：Cognition 活动称共送 1 亿美元额度，给 Poke Bot 发消息、说服它你的项目有价值即可拿最高 $10,000 用量 + Devin 订阅；可以讨价还价，它会讽刺你的创意。小互最终拿到 $149 + $200，并吐槽"抠门得要死"。
- **即梦 Seedance 2.5 4K 实测**（11 小时前）：两天做了 6 部片子——6 分 46 秒哈勃纪录片 + 5 条 30 秒短片（品牌广告、情绪表演、MV、真人出演），评价"AI 视频进入超清领域"，并复刻官方"睁眼"镜头展示虹膜纤维与血丝细节。
- **Google 一天三发**（22 小时前）：Genie 4（一句话在自建世界召来雪崩）、Gemini 4 Neon（Carbon 蒸馏、编程 Agent 榜第一、智能指数 61 排第 3）、Stitch Loop（连代码与线上数据、24 小时替你改产品），日报画面同步升级。

## 14. @karpathy — Andrej Karpathy

最近两周停更，最新一条为 11 月 8 日，以下为最近 10 条要点。

- **TristanTube**（11/8）：把 Tristan 的 YouTube 频道分级榜做成 4.7 万个"超极客"视频的可浏览站点，带 TV 模式，"用 Claude Code 3 分钟一把过"。
- **HackerTube**（11/2）：嫌 YouTube 推荐烦，让 Claude 过滤 20 年 HN 的 4300 万条评论，留下 6,454 个反复被推荐的视频，约 2 小时、用 Opus 5.5 完成。
- **LLM 能力认知鸿沟**（10/11）：这个差距不是"两拨人鸡同鸭讲"，而是正在变宽的漏斗；约 60 亿人（75% 人口）几乎没接触过前沿模型。
- **"Land or Water?" 评测**（10/2）：给模型一个经纬度文本坐标，问是陆地还是水，问 16,200 次拼成世界地图——模型"知道"，来自对互联网的压缩。
- **理解模型输出**（10/2）：让 LLM 用 ASD-STE100（航空维修用的受控语言）解释内容，用受限词汇逼出清晰表达。
- **长上下文"拍电影"**（8/2）：给 Opus 5《魔戒》第一段 + 100 万 token 预算（约 $10），成果 lotr-movie 可在浏览器播放、可 fork。
- **Ramble session**（7/22）：懒得打字就开 /voice 躺着说十分钟，给模型更多上下文位。
- **模型评价**（6/10）：Fable 5 与 Mythos 同底层、加了安全措施，基准全面 SOTA 且有余量，定性上也是"值得大版本号"的跃迁。
- **个人动态**（5/19）：宣布加入 Anthropic，重回 R&D。
- **实用技巧**（5/12）：让 LLM "把回答结构化成 HTML"再打开看；也常让它输出幻灯片。

---

## 横向观察

| 维度 | 观察 |
| --- | --- |
| 资本事件 | Anthropic 以 $83 定价登陆纳斯达克，首日冲高至 $96.86；官方叙事从"能力"转向"科学与医学加速 + 安全向上竞速" |
| 模型格局 | Gemini 4 Neon 一天内铺满 Gemini App / Devin / Command Code，第三方基准给出"接近 Opus 5.5、价格三分之一"的评价；Gemini 4 系列（Carbon / Neon / Hydrogen）层次清晰 |
| 编程 Agent | 竞争点从"接哪个模型"转向"工作流效率"：Codemode 把工具调用脚本化、Code Mode 让 Claude 写脚本串工具、OpenCode 自建 GPU 降本 |
| 审查自动化 | Claude Code Review 用自家事故库做评测集，AI 审查把实质问题检出率从 16% 提到 54%，成为"人在环上"而不是"人在环中"的样板 |
| 消费级 Agent | Muse 用 Try On、Spaces、手表语音把 Agent 做成生活方式产品；Gemini Mac 端 computer use 开始后台接管桌面任务 |
| 中文舆论 | 关注点集中在 IPO、Neon 实测、Devin 薅额度与 Seedance 2.5 的 4K 视频质量；对 GPT-6.2 Astra 的差评多归因于提前测试的沟通问题 |

> 注：@Muse 抓取到的是 muse.ai 官方账号；@karpathy 近 24 小时无更新，按规则展示最近 10 条；@ClaudeDevs 最近 24 小时亦无新推，展示最近 10 条；部分原文较长，摘要以可见部分为准，互动数据为抓取时快照。
