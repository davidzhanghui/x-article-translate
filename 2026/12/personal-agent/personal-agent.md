# Personal Agent 生态笔记：现状、产品、技术、商业化与风险

- **Author:** Cloris 🌱 (@ClorisSignal)
- **Published:** 2026-12-04T04:55:52.000Z
- **Source:** https://x.com/clorissignal/status/2128714883801968929

![Cover](./images/cover.jpg)

---
> 最近几个月，各家 Personal Agent（个人智能体，PA）都很活跃，新产品、账户与支付接入、协议合作的消息是一条接一条。我一边体验一边跟进，也从市场、产品、技术、商业化、生态和风险几个角度，整理了一些自己的观察和思考。

这篇文章里，我主要想探索回答几个问题：

- 都说 PA 火了，到底火到什么程度？
- Muse、Grok Bot、dots、Claude Duet、Gemini，还有小豆、千问 Go! 这些产品各自擅长什么、口碑怎么样？
- 一个 PA 要能持续运行、懂你、还能主动做事，背后要搭哪些模块？为什么步骤一多就容易翻车，又该怎么评估它到底好不好用？
- 各家怎么拉用户？用户愿意交出多少权限？免费、订阅、交易抽成，钱最后从哪来？
- 支付和协议这一层在搭什么？哪些场景最值得交给 Agent？
- 平台封禁、支付责任、隐私安全、执行成本，哪些是现在真正卡住的地方？
- 接下来我会关注哪些信号，还有哪些问题没想清楚？

## 1. 市场现状：产品进展与规模

### 1.1 产品形态逐渐清晰，入口仍然不同

我们讨论的 PA，主要是指能够保留个人上下文、连接账户与工具，并在一定授权范围内持续处理事务的助理。它可以等用户发指令，也可以被日程、邮件或其他事件唤醒；任务结束后，需要把结果或待确认动作交还给用户。

这里我记录了关于 PA 的 12 个关键节点：

![Figure 1](./images/figure-01.jpg)

放在一起看呢，这一轮大概有三条线：大厂把常驻助理放进了已有入口，免费范围在越扩越大；支付和商家接入也在同步补齐；同时，平台准入和执行成本开始变成了产品能力之外的约束。

### 1.2 增长、使用和交易，需要分开看

**用户：装了不等于常用。** Muse 的数据最完整：Meta Q3 披露，美加已有超过 1,000 万人完成设置，任一天里约 25% 会用它。Grok Bot 只面向付费用户，据报道上线一个月时周用户 41.8 万，10 月上旬付费周用户到了 80 万。dots 和 Gemini Tasks 还没公布功能本身的用量，Gemini 的十亿月活只说明能触达多少人。

**交易：涨得快，盘子还小。** Stripe 首席经济学家披露，Link 上 Agent 消费的 7 日均值已是 9 月初的 99 倍；黑五创下新高，比之前最高的一天多 36%，约三分之一是第一次用 Agent 买东西。但 Stripe 没给金额，而且黑五当天 Agent 消费比前一个周五涨了 95%，同期美国线上零售整体估计涨了约 245%。

**外卖打车：几乎没动。** Uber 万圣节那周约 3.2 亿单里，外部 Agent 只带来 4 次打车和约 500 单外卖；DoorDash 说第三方 Agent 累计才几百单，而它每天要送约 300 万单。

**别和“AI 导流”混为一谈。** 节日季更常见的是 Adobe 这类数据：网络星期一来自 AI 的零售流量同比涨了 91%，转化率比其他流量高 72%。但这多半是人从 AI 点进网站自己下单，和 PA 代买是两回事。Salesforce 说装了导购 Agent 的网站黑五销售涨 11%、没装的涨 4.8%，那是商家自己的导购，而且只能说明相关。

**需求：用 AI 逛的人多，让它下单的少。** McKinsey 6 月在 11 个市场调查了约 2.1 万人：53% 的成年人近三个月用 AI 做过购物相关的事，但只有 14% 的 AI 用户真的通过它买过东西。

所以我的感受是：触达在快速扩张，但“试过”“常用”“敢让它付钱”还是三个阶段。一键复购已经够方便的事，Agent 省不了多少时间；跨平台比价、改签退款、来回沟通，才是委托真正值钱的地方。

## 2. 主要产品对照

### 2.1 主流产品：各自的入口、特点和限制

下面这张表按 Enterpret 最新样本里的声量从高到低排（Google 在榜单里对应的是 Gemini Spark），Microsoft Autopilot 不在样本里，放在最后。

| 产品 | 入口与主要特点 | 主要约束／待观察点 |
| --- | --- | --- |
| Meta Muse | 独立 App＋Meta 家族入口；免费基础能力；优先使用自有商品目录与 Poppy | 隐私争议、目标平台封锁、地区覆盖和算力成本 |
| Grok Bot | X／Grok 入口；独立执行环境；Team Bots 延伸至团队 | 额度调整、成本、付费体验与安全披露 |
| Hermes | 开源、模型可选；支持自托管，也有官方 Hermes Cloud | 自托管需要维护；托管环境与模型用量受具体方案约束 |
| OpenClaw | 自托管与模型可替换；配置、技能和记忆可迁移 | 设置与维护门槛；复杂工作流、权限和支付需要自行处理 |
| ChatGPT dots | ChatGPT 入口；个人与企业场景；12/2 增加任务状态视图 | 截至 11/29 的样本中有任务中断和虚假完成反馈 |
| Claude Duet | 独立 App＋网页；复用 Claude 记忆与工具；面向专业人士和小微企业 | 美国 research preview；后台检查计入共享额度，可能误判紧急性 |
| Tasks in Gemini | Google 既有服务；免费范围已扩大；11/17 发布美国商务电话功能 | 工作／学校账号与地区限制；主动性和个性化体验仍需观察 |
| Instinct | 短信／电话，无需新 App；联系人之间的助理协作 | 第三方渠道依赖、服务容量、交易额如何变成收入 |
| Microsoft Autopilot | 企业身份、邮箱、审计与 Office 场景 | 早期访问；实际使用与付费效果仍待更多披露 |

### 2.2 公开讨论里的声量和口碑

![Figure 2](./images/figure-02.jpg)

Enterpret 这份榜单统计了 8 月 31 日到 11 月 29 日 Reddit、X、YouTube 和应用商店上的公开讨论。“声量”按发言的账号数算，越近的权重越高；“口碑”（Customer Love）只看亲身用过的人怎么说。

- **Muse 和 Grok Bot 两家就占了 54.68% 的声量。** 口碑分别是 0.646 和 0.415。dots 声量排第 5，口碑 0.388：用户夸它的语音体验，也吐槽任务会中断、结果和它说的对不上。
- **两款开源产品都栽在“第一次装”上。** Hermes 和 OpenClaw 的整体口碑分别是 0.551 和 0.442，但初次配置这一项只有 0.401 和 0.229，抱怨最多的是安装耗时、文档不清、运行配置麻烦。
- **Claude Duet 也上榜了，声量 3.24%，综合第 6。** 有用户喜欢每个任务一个独立对话，也喜欢它主动翻出被遗漏的待办；投诉主要集中在账户接入和交付结果。

12 月 2 日，dots 开放给全球符合条件的 Plus 用户，还加了任务进度视图；Tasks in Gemini 的免费范围也扩到了 190 个国家和地区。这两件事都发生在采样结束之后。下次更新时，我想看看新用户在连账户、看进度、确认结果这几步上会遇到什么问题。

### 2.3 中国产品：小豆、千问 Go!、灵光 2.0、微信小微

中国这几款我也放进来对照，看看它们的入口、能力和边界。

| 产品 | 入口与状态 | 主要能力与连接 | 已知限制 |
| --- | --- | --- | --- |
| 小豆／字节 | 11/24 邀请公测，独立 App | 价格监控、券到期提醒、代打电话订餐厅、打车；购物使用抖音商城；另有多款插件 | 虎嗅实测中，部分订餐失败后未回落 App，购物未完成跨平台比价 |
| 千问 Go!／阿里 | 阿里季度披露确认 10 月推出，嵌在千问 App | 航班延误理赔、淘宝价保、保养询价预约、代打电话；连接淘宝、支付宝、高德、飞猪等 | 暂缺大规模公开实测；“面向几亿用户”不能当作实际激活规模 |
| 灵光 2.0／蚂蚁 | 10/27 发布，独立云主机 | 机酒降价监控、自动续费整理、群待办；连接支付宝、协作与家居服务，可调 MCP／CLI | 官方仍将权限、数据安全与执行可信度列为挑战 |
| 微信小微／腾讯 | 灰度测试，11/18 扩大范围 | 聊天、朋友圈、公众号、视频号内的助理；微信支付与小程序 | 公开介绍以微信生态为主，全网执行范围与独立评测尚不充分 |

安全设计上，灵光的 APASS 把密钥和 Agent 隔开，授权记录可以查看、可以撤销；小微在敏感操作前会让你确认。和前面几款产品一样，它们都要解决身份、权限和执行边界的问题，只是能接入的范围各不相同。

## 3. 技术架构：怎么 Build，怎么 Eval

### 3.1 先看模块关系，再看各家实现

先打个比方：PA 有点像一位住在云端的私人助理。它和普通聊天机器人最大的不同有三点：**你走开了它还在干活**（持续运行），**越用越懂你**（个性化），**不用你催也会主动推进**（主动触发）。注意哦，“一直在干活”不等于模型一直在运算，大部分时候它是在等：等时间到、等邮件来、等你点头。

要做到这三点，背后大致需要这几块：一个接收你指令的**入口**，一套决定“下一步做什么”的**调度**，一本记着你的偏好和任务进度的**记忆**，一双能真正去操作网页和 App 的“手”，也就是**执行**环境，再加上一道贯穿始终的**门禁**，管它能碰什么、不能碰什么。涉及花钱时，还要接上**钱包**。我用下面这张图把它们串在了一起：

![Figure 3](./images/figure-03.jpg)

**入口：你在哪儿把事情交给它。** Muse 有独立 App，也能在 Meta 家族应用里找到；dots 在 ChatGPT 里；Duet 有独立 App 和网页；Instinct 主要靠短信和电话。入口顺手只是第一步，事情能不能办成是另一回事。

**调度：什么时候开工、怎么拆步骤、卡住了怎么办。** 工程上常叫 Harness（运行框架）：到点了、来邮件了就唤醒，把大任务拆成小步骤，记住做到了哪一步，失败了重试，需要你确认时停下来通知你。好的设计是没事就“睡觉”省钱，卡住了就把球交还给你。

**记忆：知道你是谁、事情办到哪了。** 不只是聊天记录，还有你连上的账户、你的偏好和任务进度。各家都在比谁能连的东西多：Google 列出了 60+ 个 App，Duet 说能用 6,000+ 个连接器和插件。但这两个数口径不同，连得多也不代表每个都用得好。

**执行：真正去改变现实世界。** 它可以调接口（API、MCP 工具），也可以像人一样开浏览器点网页，甚至打电话，通常是在一台专门的云端电脑里进行，比如 Google 的隔离虚拟机、Muse 的 Secure VM。长任务往往是“干几步、等回复、再接着干”，等的时候是让电脑一直开着、存档后再重开，还是拍个快照，要在成本和能不能完整恢复之间做取舍。

**门禁：它能碰什么、不能碰什么。** 包括单独保管密码、限制它能访问的网址、设金额上限、敏感操作先问你、全程留日志、随时能撤销。Muse 的做法是：它自己拿不到真实密码，手里只有替身令牌，真密码由一个独立的“保安”（Sentinel）审核通过后才放行。这是系统层面的隔离，不是靠一句提示词，但也不代表风险就没了。

**钱包：用谁的名义、怎么花钱。** ChatGPT Wallet、Stripe Link、Google AP2／Google Pay、Mastercard Agent Pay 都和这件事有关，但分工不同：有的管存卡，有的管授权记录，有的管付款和风控，不是互相替代的关系。

### 3.2 多步任务的可靠性，为什么会衰减

“比价 → 查日历 → 填表 → 下单”，听起来只有四步，实际上 Agent 可能要点几十次按钮、调几十次接口。每一步都挺靠谱，整件事也未必靠谱。

![Figure 4](./images/figure-04.jpg)

我来举个例子，算一笔简单的账：如果每一步的成功率是 98%，连做 30 步全部成功的概率只有约 54.5%（0.98 的 30 次方），跟抛硬币差不多。把每步提到 99%，也只有约 74%。反过来，单步还是 98%，但把事情压缩成 3 步，成功率就有约 94%。

当然啦，这个只是示例，现实里各步并不完全独立，失败了也能重试，调接口和点网页的成功率也不一样，所以不能说“改成三次 API 调用就有 94% 成功率”。但道理是通的：除了让每一步更准，少走弯路、用更稳的工具、做完再检查一遍，同样重要。

### 3.3 Eval：怎么判断一个 PA 好不好用

目前我没找到能把各家产品放在同一套任务、同样条件下，比较真实完成率的公开数据。学术界和工程界的评测倒是不少，只是各测各的：

| 评测方向 | 代表 | 主要观察什么 | 不能直接替代什么 |
| --- | --- | --- | --- |
| 电脑与网页操作 | OSWorld、WebArena、AndroidWorld | 指定环境中的任务终态 | 真实网站的封禁、登录与支付体验 |
| 工具、用户与政策 | τ-bench 系列、AppWorld | 按规则执行与重复运行的一致性 | 长期个人偏好和真实账户约束 |
| 动态环境 | Gaia2／ARE | 变化环境中的异步任务与时间约束 | 周级记忆与长期信任 |
| 安全 | AgentDojo | 提示注入、越权与数据外泄 | 真实资金责任和事故处理 |
| 虚假完成 | False Success 研究 | 声称完成但环境未变 | 产品中的实际发生率 |

这些评测的任务和版本各不相同，也不全是模拟环境，适合当参考，不能直接拿来给产品排名。

还有一个容易被忽略的问题：Agent 说“办好了”，其实没办好。在 Enterpret 截至 11 月 29 日的公开反馈里，dots 有 87 个“用户周”被归为这类投诉（同一账号一周内的反馈只算一次）。这只是投诉数量，要算出真实的发生率，还得拿完整的执行记录逐一核对结果。

如果让我自己来评测一款 PA，我会先看这五个指标：

1. **真的办成了吗？** 用订单号、邮件送达、日历变更这类外部证据确认，顺便看有没有误伤别的东西。
2. **“假装办成”的比例。** 它说做完了、实际没达到要求的有多少，分母要写清楚。
3. **每次都能办成吗？** 同一件事跑很多遍，看是不是每次都成功（业内常用 pass^k 来衡量）。
4. **要我插手几次？** 纠错、补信息、帮它登录、盯进度，都算。
5. **办成一件事花多少钱？** 把执行、失败重试、运行环境和人工处理的成本加起来，除以真正办成的件数。

除了这五个指标，个人助理还有三件更“个人”的事值得单独评：

**主动得对不对。** 我会把主动性分成几级：**L0** 你说一句它做一句；**L1** 到点自动执行，比如每周一汇总账单；**L2** 有事发生时自动启动，比如航班延误了马上帮你看改签；**L3** 判断哪些事值得提醒你；**L4** 结合对你的了解建议下一步；**L5** 围绕你定的长期目标主动找事做。级别越高越难评：既要看它有没有漏掉该提醒的事，也要看它有没有拿不重要的事来打扰你。不管到哪一级，能动手做什么，还是由你授权说了算。

**记得对不对。** 拿出差举例：正在订的这趟行程是“手头的事”（工作记忆），上次改签踩过的坑是“经历”（情节记忆），你爱坐靠过道是“偏好”（语义记忆），改签的标准流程是“经验”（程序记忆）。评测时可以看它每一步有没有翻出对的那一页，有没有记错、记混，或者把早就过时的偏好当真。

**被打断后能不能接上。** 对一直在后台跑的任务，我会故意制造两种“打断”：一是让它停下来等我审批，二是中途把它的执行环境换掉。然后看它能不能从正确的地方接着干、已经付过的款会不会重复付，以及时间主要花在等模型还是等工具上。Anthropic 公开的 Claude Managed Agents 架构就是按这个思路设计的：把日志、调度和干活的沙箱电脑拆开，电脑坏了换一台，照着日志接着干；付款这类操作如果上次不确定成没成功，先去外面查一下再决定要不要重做。

## 4. 增长与商业化：获客、授权、定价

### 4.1 获客方式，取决于产品已有的入口

| 方式 | 代表产品 | 如何触达用户 | 需要继续看的指标 |
| --- | --- | --- | --- |
| 独立 App＋自有流量导流 | Meta Muse | Meta 家族的站内广告位与账号体系 | 下载、设置、实际使用分别有多少 |
| 已有 App 内开放功能 | Tasks in Gemini、dots | 向既有用户提供新能力，降低额外安装成本 | 功能激活率、重复委托与任务完成情况 |
| 付费用户＋等候名单 | Claude Duet | 从已有订阅用户中邀请高意向使用者 | 额度消耗、任务价值与续用 |
| 邀请制＋联系人网络 | Instinct | 通过邀请与 Agent 之间的约时间等互动传播 | 真实留存与服务容量 |
| 企业开通与 IT 采购 | dots 企业版、Autopilot、Team Bots | 进入组织的账号、权限和预算体系 | 默认开启后是否持续产生有效任务 |

Muse 的推广方式值得单独说。据报道，Meta 一度把每天最多 50% 的站内自有广告位都给了 Muse，美加 22 天下载就超过 500 万。所以它的获客成本不只是对外买量，还包括这些广告位本来能卖的钱。

反过来，母 App 的用户再多，也不等于 Agent 的用户。ChatGPT 的周活、Gemini 的月活，只说明能触达多少人，到底有多少人在持续用这个功能，还得看单独的数据。

### 4.2 授权深度，可能比激活更能说明使用阶段

![Figure 5](./images/figure-05.jpg)

让人点开一次功能，和让人交出邮箱、日历甚至银行卡，难度完全不同。一个好理解的路径是：**先只让它看 → 再让它起草 → 每次操作前问我 → 小额的事直接办**。这是一种产品设计思路，不是每个用户都会按固定节奏走完的漏斗。

反方向的数据来自 Salesforce 的假日调查：在美、英、加、澳的 2,500 多名受访者里，73% 不愿意把支付信息交给 PA，49% 对让 Agent 替自己逛或买完全没兴趣；而已经在用个人 Agent 的人里，36% 专门准备了一张卡。

比起只看日活，我更想知道：连了不同账户、绑没绑卡、允不允许自动执行的用户，后面的留存和带来的价值有什么不同；用户愿意多给权限，是真的觉得省事，还是只是为了办成某一件事。

### 4.3 定价仍在变化，几种方式同时存在

| 产品 | 核验时的定价／开放方式 | 需要注意的限制 |
| --- | --- | --- |
| Meta Muse | 多数基础功能免费，高阶模型与额外用量收费；探索商家交易收入 | 付费价格披露不完整，地区覆盖有限 |
| Grok Bot | 官方当前月付 Premium／Super／Ultra 为 30／100／200 美元，含 Bot | 8 美元 Plus 不含 Bot；不同旧订阅与当前方案的额度机制不同 |
| ChatGPT dots | 纳入 Plus 等个人订阅及企业方案；Wallet 在美国开放 | 不同档位的额度与支付支持不同 |
| Claude Duet | 纳入 Pro／Max／Ultra 的 research preview；对应月付 20／100／200 美元 | 官方说明仍与聊天共享用量，后台检查也消耗额度 |
| Tasks in Gemini | 11/17 六国免费；12/2 宣布扩至 190 个国家和地区 | 免费额度、定时任务、个人账号与地区条件仍需分别核对 |
| Instinct | 免费；Sacra 当时记录尚无收入，计划按交易收费 | 自报交易额不等于确认收入，费率未定 |
| Microsoft Autopilot | Copilot 许可与 Credits 用量计费 | 组织采购、身份与审计要求更重 |

免费档会挤压“单独为基础功能付费”的空间，但不代表订阅就会消失。接下来很可能是几种方式并存：订阅、按用量收费、交易抽成、向商家收接入费、企业按席位收费。不管哪种，最终都要回答同一个问题：用户拿到的结果，值不值得持续跑它的成本。

## 5. 生态布局与使用场景

前面聊的都是单个产品，这一章把视角拉远一点。一个 Agent 要真的替你买东西、办事，光自己聪明还不够：得有商家愿意给它开门，有支付体系帮它安全地花钱，大家还得说同一种“语言”（协议）。最后再从具体场景看，哪些事最值得交给它。

### 5.1 协议、支付、商家接入，各管哪一段

![Figure 6](./images/figure-06.jpg)

我们可以把一次 Agent 购物想成一条流水线：先找到商品、接上商家（发现与接入），再走完加购和下单（商务流程），然后确认“这笔钱确实是你同意花的”（支付授权），最后真正扣款、做风控（钱包、卡组织和银行）。每一段都有人在搭标准或产品：

| 路线／角色 | 代表 | 可追溯的进展 |
| --- | --- | --- |
| 发现、登录与业务接入 | Sierra 与伙伴推进的 Poppy | 11/13 发布 1.0；复用 MCP、OpenAPI、UCP 等标准；Shopify 自动发布 Poppy 文件 |
| 商务流程 | Google、Shopify 等共建 UCP | 覆盖商品发现、购物车、结账等商务交互；不等同于付款钱包 |
| 支付授权标准 | Google 发起、已捐赠 FIDO 的 AP2 | 记录可验证的购买授权；支持预授权场景，不能等同于责任保险 |
| 商务结账协议 | OpenAI 与 Stripe 共建 ACP | 定义程序化商务与委托支付接口；不等同于 ChatGPT Wallet |
| 具体支付能力 | ChatGPT Wallet、Stripe Link、Google Pay | 钱包和付款实现；各自的授权、地区、商家支持条件不同 |
| 卡组织与发卡行 | Mastercard Agent Pay、Visa Intelligent Commerce | 处理受限支付凭证、授权记录和风控 |
| 平台自营与许可接入 | Amazon 等 | 控制访问条件，并探索自有 Agent 或合作方式 |

这些路线之间有合作也有重叠，不是几个泾渭分明的阵营。比如 AP2 在 4 月已经捐给了 FIDO 联盟，不再是 Google 一家的东西；UCP 虽然有了，Google 11 月也说进一步接入还在后面，标准存在不等于产品都接好了。Shopify、Stripe 同时押了好几套体系，覆盖面很广，但这不代表它们已经能从每笔 Agent 交易里抽成。

### 5.2 各家在执行和支付上怎么做

标准是一回事，各家具体怎么落地又是另一回事。第 2 章的表看的是入口和定位，这张表我们换个角度：每家的 Agent 在哪台“电脑”上干活、能连哪些账户、花钱前要不要先问你。

| 产品 | 执行与连接 | 支付／审批特点 |
| --- | --- | --- |
| Muse | Secure VM；凭证隔离；Sentinel 控制出口 | Stripe Link 等连接；按风险与授权规则控制动作 |
| Grok Bot | 官网说明每用户一台云端电脑，同一人的 Bots 可共享 | Stripe Link；细粒度控制仍需按当前产品核对 |
| Hermes | 本地、云端或官方托管；可选择模型与工具 | 支付与审批取决于具体接入和配置 |
| OpenClaw | 本地或云端，用户自行配置工具与模型 | 支付与审批取决于所用技能、接口和配置 |
| dots | 独立云端电脑与浏览器；连接授权的 App 和网站 | Wallet；动作可设直接做、先问或交还，付款需确认 |
| Duet | 云电脑；复用 6,000+ 连接器／插件生态 | 经 Stripe、Link、Shop Pay 等付款；发信、付款、签字、删除前审批，部分金融动作禁用 |
| Tasks in Gemini | 云端隔离 VM 或本地浏览器；11/17 披露 60+ App | AP2／Google Pay；可设置支出约束 |
| Instinct | 独立号码与电脑；通过官方 API 连接 Workspace 等 | Stripe Link；原资料未完整披露审批细节 |
| Autopilot | 企业身份、权限、业务工具与审计结合 | 由组织策略与采购方案约束 |

### 5.3 哪些事最值得交给 Agent

什么事值得交给 Agent？步骤多、要来回比较和沟通的事，委托的价值最大；点两下就能搞定的事，Agent 未必帮得上忙；涉及大额资金的事，先得看平台和规则允不允许。

| 场景 | 为什么值得委托 | 当前主要约束 |
| --- | --- | --- |
| 机票、酒店、差旅 | 客单高，比价、改签、退款步骤多 | 登录、价格时效、规则理解与付款确认 |
| 家电、电子等大件 | 参数、退货政策、商家可信度需要综合比较 | 目录覆盖、目标平台接入与推荐偏差 |
| 取消订阅、追退款、账单事务 | 沟通和等待繁琐，节省时间容易被感知 | 身份核验、授权与后续跟进 |
| 小微企业运营 | 邮件、客服、记账、库存、社媒跨系统处理 | 数据边界、审核与持续执行成本 |
| 本地服务预约 | 需要打电话、确认空位和协调时间 | 商家接听率、失败回退与最终确认 |
| 日程、邮件、信息整理 | 连接多个来源并主动提醒 | 是否准确、是否打扰、是否值得单独付费 |
| 外卖、打车 | 一句话表达跨步骤需求可能方便 | 现有 App 已很快，新增价值不一定覆盖摩擦 |
| 投资与银行操作 | 理论上有高价值事务 | 平台限制、合规、资金风险，必须按支持范围判断 |

购物是目前数据最多的场景，但结果说明还没到能放手的程度。Visa 11 月发布的 Agentic Commerce Benchmark，让 22 个模型跑了 15 个买电视、笔记本和美发电器的场景：平均通过率只有 57.2%，最好的 Gemini 4 Argon 和 Muse Wonder 约 82%，最差的不到 29%。更值得注意的是，失败的运行里有 54% 照样下了单。差距主要在能不能问出用户没说出口的需求：最会挖需求的五个模型平均通过 70.2%，最弱的五个只有 44.4%。

a16z 和 The Prompting Company 同月对 Muse、Grok Bot、Instinct 和 dots 跑了 11,307 次购物测试，发现几家的眼光很接近：一家选中的商品，73% 的概率至少还有另一家也会选。卡点也很具体：支持游客结账的商店，81% 能让 Agent 走到结账的最后一步，强制登录的全部半路放弃；在 Amazon 上，只有 Grok Bot 每次都进了购物车，另外三家全被挡住。

这两项测试都早于 ChatGPT Wallet（11/13）和 dots 的 12/2 更新，也都还没测到真正付款。所以更该问的是：Agent 卡住，是自己没想清楚，还是被网站挡在了门外？这也回到本章开头：Agent 能走多远，一半看它自己，一半看生态愿不愿意给它开门。

## 6. 风险与卡点：接入、可靠性、成本与责任

说到风险和卡点，我会把现在的问题分成八类：

1. **平台准入与法律边界。** 用户想让 Agent 去办事，对方平台不一定放它进门：Amazon 封了 Muse，一些金融机构也限制外部 Agent 登录。法律上还在拉锯，第九巡回法院 8 月在 Amazon 诉 Perplexity 案中撤销了初步禁令、发回重审，但这远不是“Agent 访问一律合法”的定论。
2. **支付授权与责任分配。** 虚拟卡、限额、每笔确认能挡住一部分风险，但“有授权记录”不等于“出了事有人赔”。Wells Fargo 已经在服务协议里专门写了第三方 AI Agent 条款，具体谁担责，还要看合同、支付规则和法律。
3. **隐私与凭证安全。** 连的东西越多，越要讲清楚读了什么、留了什么、怎么撤回。Reuters 报道，有员工看到了从没连接过的银行余额等异常信息，原因至今没有查清。这类事件还不能定性为跨账户泄露，但信任问题已经摆在那里。
4. **沙箱与外部内容攻击。** Profero 披露过 Grok Bot 沙箱和连接凭证的风险，但厂商是否确认、有没有修复都不清楚。测试账号里能做到的事，也不等于真实用户已经被入侵。
5. **可靠性与结果验证。** ShellBench 的一个案例里，531 次运行有 522 次选对了餐厅，却只有 152 次满足全部要求，其中 331 次只是因为没交出能证明“符合预算和时间”的文件。选对了，和能证明自己做对了，是两件事。
6. **执行成本与额度。** 常驻的云端电脑、浏览器操作、模型调用和失败重试，都在持续花钱。Musk 直接说 Grok Bot 的服务成本相对收入“不可持续”，各家也都在设用量上限。
7. **监管与合规。** 英国 ICO 已经对 Muse 提出数据保护要求。各地规则不同，会影响产品先在哪上线、企业敢不敢采购。
8. **商业推荐与组织数据。** 推荐如果受了赞助或自家货架的影响，用户应该知道；个人助理连上工作邮箱，公司也得管好权限、数据留存和离职回收。接下来我会特别留意三类事：资金纠纷怎么处理、商业推荐有没有讲清楚、员工自带 PA 会不会引发数据事故。

## 7. 后续观察与待研究问题

最后，我想把接下来想关注的方向和还没想清楚的问题放在一起：

| 主题 | 想继续弄清的问题 | 后续观察信号 |
| --- | --- | --- |
| 广告、推荐与商业化 | 用户让 Agent 选商品后，订阅、商家收费、赞助和交易费如何共存？推荐是否受商业关系影响？ | 公开收费与实际收入、推荐披露、续用和用户控制选项 |
| 商家接入与 Agent 友好度 | 商品、库存、政策、登录和售后，哪些改造最能减少失败？商家怎样接待外部 Agent？ | 官方通道的任务占比、登录失败、结账完成、履约与售后；协议能否互通 |
| 身份与授权 | 如何确认它是谁的 Agent、能做什么、授权何时失效？是否需要 Know Your Agent（KYA）机制？ | 身份验证、授权记录、最小权限、撤销能力、银行和商家的接入规则 |
| 责任与保险 | 错单、越权、欺诈和退款由谁处理？哪些日志和确认记录能支持追溯？ | 合同变化、实际争议、拒付与赔偿规则；是否出现有明确范围的担保服务 |
| 系统入口与个人上下文 | 默认助手、通知、消息、日历和支付权限怎样开放？个性化是否真的减少重复解释？ | 实际可用的跨 App 动作、用户反馈与记忆控制；界面退出后能否继续处理任务 |
| 企业与多 Agent 协作 | 团队何时需要个人 Agent，何时更适合共享状态与协调者？ | 有效任务、重复采购、共享状态、权限审计；协调成本是否超过分工收益 |
| 长期可靠性与执行成本 | 单次演示之后，能否持续完成任务？独立产品如何平衡服务成本与收入？ | 授权分层留存、虚假完成、人工干预、成功成本、重度用户算力占比 |

关于多 Agent 协作，有个研究值得留意：Anthropic 的《Worse Together》在一组涉及共享预算、日历和个人助理任务的实验里发现，一个“总管”统一协调，效果比每人各配一个 Agent 更好；在个人助理场景里，前者满足用户特定要求的次数大约是后者的两倍。

这篇笔记是我目前的阶段性理解，如果你也在用、在做或在研究 Personal Agent，非常欢迎留言或私信交流：你在用哪一款？哪件事真的交给它办成了，又在哪里翻过车？文中哪里写得不对，也请直接指正~ 😉

## 参考资料

- 产品发布、扩围与融资：[Google 官方账号原帖](https://x.com/GeminiApp/status/2128202754875441383)、[报道](https://9to5google.com/2026/12/02/gemini-tasks-free-world/)、[媒体报道](https://techcrunch.com/2026/09/28/viral-ai-agent-instinct-raises-1b-series-c-at-a-10b-valuation)、[Google 5/19 发布说明](https://blog.google/innovation-and-ai/products/gemini-app/next-evolution-gemini-app/)、[Grok Bot 8/11 发布说明](https://grok.com/news/introducing-grok-bot)、[Meta Muse 发布说明](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/)、[OpenAI dots 更新](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/)、[Wallet 发布说明](https://openai.com/index/introducing-chatgpt-wallet/)、[Sierra Poppy 说明](https://sierra.ai/blog/releasing-poppy)
- Muse 设置与日使用口径：[Meta Q3 电话会](https://s21.q4cdn.com/399680738/files/content_files/META-Q3-2026-Earnings-Call-Transcript.pdf)
- 黑五 Link 交易增长：[PPC Land](https://ppc.land/black-friday-ai-agent-spending-on-stripes-link-beat-the-old-record-by-36/)
- Uber 与 DoorDash 的外部 Agent 订单：[Uber Q3 电话会，第 16–17 页](https://s23.q4cdn.com/407969754/files/doc_events/2026/Nov/04/Uber-Q3-Earnings-Call-Transcript.pdf)、[DoorDash 订单报道](https://theoutpost.ai/news-story/doordash-ai-agents-drive-just-hundreds-of-orders-against-nearly-1-billion-in-q3-32938/)
- 消费者购物调查：[McKinsey 原报告](https://www.mckinsey.com/capabilities/growth-marketing-and-sales/our-insights/who-wins-when-ai-does-the-shopping-new-evidence-on-agentic-commerce)
- 用户、交易与节日季 AI 购物数据：[Grok Bot 周用户报道](https://www.pymnts.com/?p=4221180)、[Grok Bot 付费周用户报道](https://magica.com/news/grok-bot-serving-costs-usage-limits)、[Stripe Link 黑五交易笔数](https://pasqualepillitteri.it/en/news/37910/stripe-link-ai-agents-black-friday-record)、[Link 增速与线上零售对照](https://fourweekmba.com/ai-stripe-ai-agent-spend-set-a-record-up-95-on-black-friday/)、[DoorDash Agent 订单报道](https://techcrunch.com/2026/10/30/doordash-said-its-only-received-several-hundred-orders-from-ai-agents/)、[DoorDash 日均配送量](https://aiweekly.co/alerts/doordash-ceo-only-several-hundred-orders-so-far-from-ai-agents)、[Adobe 网络星期一](https://news.adobe.com/news/2026/12/us-cyber-monday-hits-record)、[Adobe 黑五 AI 流量](https://chainstoreage.com/black-friday-breaks-records-and-forecasts-online-spend)、[Salesforce 黑五导购 Agent 对比](https://fourweekmba.com/ai-salesforce-agent-sites-grew-11-on-an-82-7b-black-friday/)、[Gemini 用户覆盖](https://www.inc.com/aaron-mok/google-just-made-geminis-personal-assistant-free-use-it-to-handle-these-everyday-tasks/91438908)
- 通用架构、长任务与状态持久化：[Anthropic Agent 模式](https://www.anthropic.com/research/building-effective-agents)、[长任务 Harness](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)、[LangGraph 持久化文档](https://docs.langchain.com/oss/python/langgraph/persistence)
- 长任务恢复与沙箱生命周期：[Claude Managed Agents 架构](https://www.anthropic.com/research/managed-agents)、[E2B 沙箱持久化](https://docs.e2b.dev/sandbox/persistence)
- 记忆分类与上下文压缩：[LangChain 记忆概述](https://docs.langchain.com/oss/python/concepts/memory)、[Claude 上下文编辑](https://platform.claude.com/docs/en/build-with-claude/context-editing)
- Muse 凭证隔离与网络边界：[Muse 官方安全架构](https://muse.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse)
- 托管 Agent 的权限与凭证边界：[Claude Managed Agents 沙箱安全说明](https://platform.claude.com/docs/en/managed-agents/secure-deployment-risks)
- Gemini、Duet 与 dots 的模型配置：[Google 发布说明](https://blog.google/innovation-and-ai/products/gemini-app/tasks-in-gemini-free-new-features/)、[Duet 发布说明](https://claude.com/resources/articles/claude-duet)、[dots 系统卡](https://deploymentsafety.openai.com/expanding-dots-to-chatgpt-plus)
- 虚假完成研究与 dots 用户反馈：[False Success 研究](https://arxiv.org/abs/2606.09863)、[dots 反馈明细](https://feedbackbench.com/agents/dots.md)、[计数方法](https://feedbackbench.com/method.md)
- 电脑操作、工具调用、动态环境与安全评测：[OSWorld](https://os-world.github.io/)、[τ-bench／后续版本](https://github.com/sierra-research/tau-bench)、[AppWorld](https://appworld.dev/)、[ARE／Gaia2](https://ai.meta.com/research/publications/are-scaling-up-agent-environments-and-evaluations/)、[AgentDojo](https://agentdojo.spylab.ai/)
- Muse 推广与下载规模：[TechCrunch](https://techcrunch.com/2026/09/25/meta-is-putting-its-muscle-behind-muse-as-the-ai-app-takes-off/)、[PPC Land](https://ppc.land/metas-muse-gains-5-million-downloads-in-its-first-3-weeks/)
- Instinct 的授权与绑卡：[Sacra](https://sacra.com/c/instinct/)
- 假日购物授权调查：[Salesforce](https://salesforce.com/news/stories/ai-first-holiday)
- 订阅价格、额度与企业方案：[Grok 价格](https://grok.com/pricing)、[Claude 价格](https://claude.com/pricing)、[Duet 用量说明](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)、[Microsoft Autopilot](https://www.microsoft.com/insidetrack/blog/launching-the-personal-agent-era-how-were-rolling-out-autopilot-at-microsoft/)
- 平台准入与法院裁定：[Amazon 相关报道](https://thenextweb.com/news/amazon-blocks-muse-perplexity-amended-complaint)、[判决原文](https://www.govinfo.gov/content/pkg/USCOURTS-ca9-26-1444/pdf/USCOURTS-ca9-26-1444-0.pdf)
- 支付授权与责任：[Wells Fargo 在线服务协议第 15 节](https://www.wellsfargo.com/online-banking/online-access-agreement/)
- Muse 隐私报道：[Reuters 原始报道转载](https://tech.yahoo.com/ai/meta-ai/articles/meta-bets-big-muse-ai-110117371.html)、[9to5Mac 对相关报道的整理](https://9to5mac.com/2026/11/19/major-privacy-breaches-reported-in-muse-ai-including-bank-balances/)
- Grok Bot 安全披露：[Profero 原始披露，11/8](https://profero.io/blog/the-rootkit-built-into-grok-bot)
- 任务证据与 ShellBench：[ShellBench 官方报告](https://openclaw.ai/blog/shellbench/)
- Grok Bot 服务成本：[成本表态报道](https://officechai.com/ai/cost-of-serving-grok-bot-unsustainably-high-relative-to-revenue-elon-musk/)
- 英国监管与 Muse：[ICO 11 月 24 日声明](https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2026/11/statement-on-uk-launch-of-meta-muse)
- 商家接入、商务与支付协议：[UCP／Shopify](https://www.shopify.com/news/ai-commerce-at-scale)、[AP2 捐赠说明](https://blog.google/products-and-platforms/platforms/google-pay/agent-payments-protocol-fido-alliance/)、[ACP](https://www.agenticcommerce.dev/)、[Link](https://stripe.com/blog/helping-personal-agents-shop-more-intelligently-and-reliably-with-link)
- Enterpret 样本与计分方法：[Feedback Bench 1.1](https://feedbackbench.com/index.md)
- 产品入口、功能与边界（一）：[Muse](https://ai.meta.com/muse/)、[Grok Bot](https://grok.com/product/bot)、[OpenClaw](https://openclaw.ai/)、[Hermes](https://hermes-agent.nousresearch.com/)
- 产品入口、功能与边界（二）：[Google Tasks](https://support.google.com/gemini/answer/17094507)、[Instinct](https://instinct.com/)
- 声量图与产品反馈明细：[Muse](https://feedbackbench.com/agents/muse.md)、[Grok Bot](https://feedbackbench.com/agents/grok-bot.md)、[Hermes](https://feedbackbench.com/agents/hermes-agent.md)、[OpenClaw](https://feedbackbench.com/agents/openclaw.md)、[Claude Duet](https://feedbackbench.com/agents/duet.md)、[Hark](https://feedbackbench.com/agents/hark.md)、[Gemini Spark](https://feedbackbench.com/agents/gemini-spark.md)、[Instinct](https://feedbackbench.com/agents/instinct.md)
- 12 月 2 日产品扩围：[Google 可用范围](https://gemini.google/mm/overview/productivity/?hl=en-GB)
- 小豆、千问 Go!、灵光与小微的发布和实测：[小豆官网](https://www.doubao.com/xiaodou/)、[阿里季度披露，第 10 页](https://data.alibabagroup.com/ecms-files/1567773279/2c7cfa39-3aa7-466f-b4d2-fb597bc48fd5/September%20Quarter%202026%20Results.pdf)、[灵光官方应用页](https://apps.apple.com/cn/app/id6751496092)、虎嗅小豆实测、[产品整理](https://www.woshipm.com/ai/6499645.html)、[千问 Go! 报道](https://finance.eastmoney.com/a/202610133894115968.html)、[云栖大会报道](https://www.ifanr.com/1681455)、[小微披露](https://tech.ifeng.com/c/8y9qcNFehJD)、[灵光发布](https://tech.ifeng.com/c/8xYjrdVwdUO)
- 三个购物场景的跨产品实测：[a16z《Welcome to the B2A economy》](https://a16z.com/welcome-to-the-b2a-economy-how-agents-buy/)、[Visa 购物 Agent 测试报道](https://fortune.com/2026/11/05/ai-agents-shopping-ranking-best-agent/)、[Visa Agentic Commerce Benchmark 细节](https://fintechnews.sg/140652/ai/visa-ai-shopping-agents-fail-tests/)、[a16z 测试中的 Amazon 结账结果](https://fourweekmba.com/ai-muse-points-89-of-shoppers-to-retailers-in-a16z-agent-tests/)
- 多 Agent 与单协调者实验：[研究原文](https://alignment.anthropic.com/2026/worse-together/)、[论文](https://arxiv.org/abs/2610.00583)
