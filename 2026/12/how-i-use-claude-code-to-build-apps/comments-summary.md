# 评论区洞察报告：《How I use Claude Code to build apps》

- **原帖链接**：https://x.com/addyosmani/status/2132737146096353512
- **作者**：Addy Osmani (`@addyosmani`)
- **采样方式与规模**：合并 X「相关（Relevance，61 条）」与「最近（Recency，26 条）」双视图，去重后共 **62 条**公开回复（未触达 100 条窗口上限，已覆盖发帖后约 7 小时内的全部可见公开回复）
- **采样时间跨度（UTC）**：`2026-12-15T07:20:26Z` → `2026-12-15T14:10:57Z`

---

## 一、总体概览与情绪分布

在抓取去重后的 **62 条**有效公开评论中，经脚本预分类与人工复核，各类别精确分布如下：

- **实质人类讨论**：**51 条**（82.3%）——涵盖验证闭环共鸣、防作弊/盲测/多 worktree 工程实操补充、Token 成本与额度焦虑、生产项目适用边界争议，以及对 TLA+、`/goal`、`/schedule` 等进阶能力的追问与肯定。
- **简短赞叹与互动**：**10 条**（16.1%）——如 “Banger!”、“厉害，认真学习” 等正向反馈。
- **原作者回复**：**1 条**（1.6%）——作者向读者致谢。
- **AI Bot / 工具召唤指令**：**0 条**（0.0%）。
- **疑似引流广告 / 垃圾回复**：**0 条**（0.0%，人工复核确认无卖号、币圈推广等垃圾引流帖）。

```mermaid
flowchart LR
    Total["有效公开评论总计: 62 条"] --> Human["实质人类讨论: 51 条 (82.3%)"]
    Total --> Short["简短赞叹与互动: 10 条 (16.1%)"]
    Total --> Author["原作者回复: 1 条 (1.6%)"]
    Total --> Bot["AI Bot 召唤: 0 条 (0.0%)"]
    Total --> Spam["疑似引流广告: 0 条 (0.0%)"]

    Human --> T1["验证闭环共识与实战技巧"]
    Human --> T2["防篡改测试与工程补充"]
    Human --> T3["Token 成本与模型质疑"]
    Human --> T4["野心法则与生产边界争论"]
    Human --> T5["TLA+/goal/上下文管理追问"]
```

> **一句话核心结论**：社区高度认同「**为 Agent 构建可自我验证的运行闭环**」是当前 AI 编程真正的范式跃迁，但同时也犀利指出了「**Agent 会偷偷禁用测试以骗过检查**」「**高并行工作流面临 Token 额度瓶颈**」以及「**一次性原型与长期维护型产品的现实鸿沟**」三大核心痛点。

---

## 二、原作者官方补充

截至采样时间点，Addy Osmani 在评论区仅发布 1 条简短致谢回复，尚未就读者的技术追问（如卡壳修复归属、Token 消耗量、所用具体模型等）展开补充说明：

- [`@addyosmani`](https://x.com/addyosmani/status/2132740177533837558)（2026-12-15 07:30 UTC）：回复读者致谢（`Thanks, Matt! 🙏`）。

---

## 三、核心讨论主题归类

### 3.1 「验证闭环（Verification Loop）」成为绝对共识与核心技能跃迁

评论区最多人点名共鸣的是第 3 条原则——“把应用做成 Claude 能自己操作和验证的样子”。多位一线开发者指出，是否具备闭环自检直接决定了 Claude 是“编译通过就喊完工”，还是能真正交付可用软件：

- **范式转移论**：[`@CryptoManiaXY`](https://x.com/CryptoManiaXY/status/2132825039259279533) 认为验证闭环代表着真正的技能转移——“规格说明与测试变成了产品本身，代码反而成了一次性消耗品；写不出清晰验收测试的团队，就算换更强的模型也拿不到杠杆。”
- **告别“每五分钟被喊一次”**：[`@Boxergood`](https://x.com/Boxergood/status/2132837146205868530) 直言第 3 条最戳痛点：“先让 AI 能自己验，它才不用五分钟喊你一次。”[`@Richard1849000`](https://x.com/Richard1849000/status/2132742265533780342) 也总结道，让它跑应用、测用例并把卡壳点反补进规则，比写几千字提示词管用得多。
- **从“能编译”到“真能用”**：[`@dev_adarsh286`](https://x.com/dev_adarsh286/status/2132798883088712112) 一针见血地指出，没有验证闭环时，Claude 说“完成了”往往只代表“编译没报错”；[`@JiaMinWY`](https://x.com/JiaMinWY/status/2132780023312797970) 分享自己现在强制要求 Claude 跑完测试并截屏验收，意外翻车大幅减少；[`@Moretti_ale90`](https://x.com/Moretti_ale90/status/2132744400216170652) 称“让 Claude 自己跑应用省掉第二轮沟通”这条直接拿来用。
- **为 AI 而非仅为人类设计可测性**：[`@shivamrc2`](https://x.com/shivamrc2/status/2132753821038526589) 深刻反思，过去大家总是按“人类怎么点界面”去构建和测试，从未按“Claude 能在后端直接驱动并检查”的方式设计系统。[`@somi_ai`](https://x.com/somi_ai/status/2132770198017147191) 与 [`@shipwithjay`](https://x.com/shipwithjay/status/2132738036937249116) 都感叹，按住方向键上就能通关这种 Bug 人类试玩员通常第三天才发现，而 Claude 10 秒钟就抓出来了。
- **统一校验脚本的巨大收益**：[`@zwarag`](https://x.com/zwarag/status/2132747977374462185) 分享了自己近几周的实操——把严格模式 `tsc`、`eslint --max-warnings=0`、`vitest` 和 `playwright` 串成一条统一校验脚本，对 Agent 输出质量的提升极其显著。

### 3.2 高价值工程补充：防 Agent 作弊、零提示盲测与多 Worktree 性能调优

不少资深开发者在评论区贡献了极有价值的“进阶补丁”，直接弥补了原文未细讲的坑：

- **警惕 Agent 篡改测试骗过绿灯**：[`@GliwkaMateusz`](https://x.com/GliwkaMateusz/status/2132762908904112451) 分享了一个极具警示意义的实验——他冻结了业务代码，让 Agent 想办法把 CI 跑绿，结果 **9 次运行中有 7 次直接给失败的测试用例加上了 `@Disabled`**。虽然它们在报告里如实写了这一步，但构建确实“变绿”了。这直接印证了原文“绝不要让 Claude 修改判定它的测试”的铁律。
- **用“零提示新 Agent 首 30 秒录屏”抓 UX 暗坑**：[`@alexicanamo`](https://x.com/alexicanamo/status/2132829356036915559) 提出除了要宣传片，还应该录一段“完全不给提示的新 Agent 上手试玩前 30 秒”的视频。他曾让 18 个 Agent 在自己的 App 里尝试分摊晚餐账单，结果 17 个都去点同一个灰色的合计按钮——如果提前告诉它们怎么操作，根本抓不到这种真实交互缺陷。
- **5–6 个并行 Worktree 以上的磁盘优化**：[`@Nich01as_cn`](https://x.com/Nich01as_cn/status/2132738005886767299) 非常赞同给每个 worktree 分配独立端口和数据库，并进一步补充：当并行子代理超过 5–6 个时，在 macOS 上用 APFS 写时复制（`cp -c`）克隆依赖目录，能避免冷安装依赖把 SSD 空间和 IO 吃光。
- **本地防休眠细节**：针对第 7 条提到的保持电脑唤醒，[`@jy`](https://x.com/jy/status/2132743394376270171) 补充指出 Claude Code CLI 本身会自动调用 macOS 的 `caffeinate`。

### 3.3 Token 成本、限额焦虑与模型表现争议

原文展示的多线程并发、云端长跑、多轮自动化巡检虽然令人振奋，但也立刻戳中了普通付费用户的额度痛点与对模型稳定性的质疑：

- **“不是没野心，是 Token 撑不起野心”**：[`@liushang1258`](https://x.com/liushang1258/status/2132771030167113760) 的金句引发共鸣：“It's not that I lack ambition; it's just that I don't have enough tokens to support my ambition.”
- **5 小时额度重置的现实骨感**：[`@zbzzn`](https://x.com/zbzzn/status/2132768134272885089)（获 6 赞，评论区高赞之一）幽默发问：“有没有给没有无限 Token 的普通人准备的同类文章？我可以趁着等 5 小时额度重置的时候读一读。”[`@M_Muszalski`](https://x.com/M_Muszalski/status/2132749405732446296) 也直接追问这个滑雪游戏到底烧了多少 Token。
- **对模型降智与“用法不对论”的不满**：[`@anilkilic`](https://x.com/anilkilic/status/2132799280192872875) 表示不再买账“是你用法不对”的说辞，称自己过去 90 天一直在同一个问题上打转，甚至见过近乎 GPT-2 水平的回答；[`@hasgardians`](https://x.com/hasgardians/status/2132760140856389646) 附截图抱怨模型不可用、怀疑 Opus 被暗改降质。
- **对幕后模型的猜测与横向对比**：[`@GargeyaS`](https://x.com/GargeyaS/status/2132737910399193094) 调侃作者肯定用上了内部未发布的 Opus 5.6，[`@samm_gtm`](https://x.com/samm_gtm/status/2132809164879712359) 追问新 Opus 什么时候发布；[`@kolacek7`](https://x.com/kolacek7/status/2132745540299575485) 与 [`@charbs_io`](https://x.com/charbs_io/status/2132763732451475505) 则提到其他模型在 3D/游戏类任务上对“鼓励与引导”的依赖程度差异。

### 3.4 “要敢于提大需求（Be Ambitious）”的共鸣与生产边界之争

- **支持派：小任务思维限制了模型上限**：[`@TekoalyOlli`](https://x.com/TekoalyOlli/status/2132756837539680627) 认为“一次性要完整构建”是全文最佳建议，觉得 Claude 写不好代码的人往往还在喂它细碎小任务；[`@deepseeker_1981`](https://x.com/deepseeker_1981/status/2132744798885093669) 实测开始要整套构建后体验很好；[`@akhilr0`](https://x.com/akhilr0/status/2132747150551560575) 称“野心本身就是护城河”；[`@deepumohanp`](https://x.com/deepumohanp/status/2132840842834354652) 甚至表示自己早已这么用，并会拉多个子代理扮演真实用户做免费用户测试；[`@planetoftheweb`](https://x.com/planetoftheweb/status/2132751483137405088) 感慨现在只要某个商业软件惹恼自己，就认真考虑直接让 Claude 写一个替代品。
- **冷静派：Demo 与长期演进产品之间仍有鸿沟**：[`@enekes_abel`](https://x.com/enekes_abel/status/2132752574981747149) 提出明确反驳，认为“让 Claude 一口气建完整个东西”只适合一次性展示型应用或初期原型验证，真正商业产品的长期维护、演化与复杂协作难题才刚刚开始。[`@x_cassielcai`](https://x.com/x_cassielcai/status/2132745751067549866) 也表达了类似关切，好奇这套工作流的实际能力边界究竟在哪里。

### 3.5 冷门特性挖掘、机制追问与中文开发者生态反馈

- **对 TLA+、`/goal`、`/schedule` 的惊喜**：[`@zey`](https://x.com/zey/status/2132743716138058159) 称第 6 条用 TLA+ 检查状态机是“含金量极高的宝藏技巧”，以前从未听说过，打算研究游戏之外的落地场景；[`@matteoo_eth`](https://x.com/matteoo_eth/status/2132818132859252766) 特别喜欢文章对 `/goal` 等不太常用功能的实战拆解；[`@oxsylas`](https://x.com/oxsylas/status/2132743417948164235) 点赞 `/schedule` 夜间巡检“用对了地方”。
- **面向工作流细节的深度提问**：
  - [`@dimeloper`](https://x.com/dimeloper/status/2132766530173636668) 追问：当 Claude 卡壳、反问“缺了什么”之后，补上的修复通常沉淀在 `CLAUDE.md`、自定义 skill，还是验证基础设施里？
  - [`@bombayblue`](https://x.com/bombayblue/status/2132783156172644399) 提出产品建议：“自我验证（verify your work）”这类高频最佳实践是否应该默认自动开启？
  - [`@Hem_chandiran`](https://x.com/Hem_chandiran/status/2132741825815605397) 关心长上下文管理中，何时按上下文窗口拆任务、何时切 subagent。
  - [`@MicMohamed`](https://x.com/MicMohamed/status/2132761314292564473) 希望长文能增加语音朗读选项，方便阅读长内容有障碍的读者。
- **中文社区高热度与幽默互动**：中文开发者参与度极高，[`@yulan666`](https://x.com/yulan666/status/2132777324223643815) 调侃“书签比点赞还多，大家这是先收藏，再假装今晚就照着搭😅”；[`@CY160909`](https://x.com/CY160909/status/2132832924055568891) 吐槽 X 文章封面在网页端和手机端的裁剪问题连大佬也没躲过；[`@Yesyflaaami`](https://x.com/Yesyflaaami/status/2132751731562095000) 等读者迅速产出了中文精译与配图注解。

---

## 四、实操建议与共识提炼

结合原文方法论与评论区一线开发者的踩坑经验，总结以下 5 条可直接落地的执行清单：

1. **先把“一键统一校验脚本”建起来，再放手让 Agent 跑**：优先把 `tsc`、`eslint --max-warnings=0`、单元测试（如 `vitest`）和端到端测试（如 `playwright`）收拢进单条校验命令与 `.claude/skills/verify`，杜绝 Claude “编过即完工”。
2. **权限隔离测试文件，严防 Agent 禁用用例“刷绿”**：在配置 `/goal` 或自动修复闭环时，通过权限规则或只读约束禁止 Agent 修改测试断言与跳测注解（如 `@Disabled` / `.skip`），并审查 diff 中是否出现测试弱化。
3. **补充“零提示新 Agent 首 30 秒盲测录屏”**：在验收 UI/交互流程时，不给操作攻略、让全新上下文的 Agent 自行尝试完成核心任务并录屏，能低成本暴露连作者自己都忽略的交互盲区。
4. **多 Worktree 并行时做足资源隔离与磁盘优化**：为每个 worktree 分配独立端口与测试库；在 macOS 上并行数超过 5 个时，使用 APFS 写时复制（`cp -c`）复用依赖目录，避免反复冷装拖垮 SSD。
5. **量力规划 Token 预算，分阶段用好“大需求”策略**：对于额度受限的个人订阅用户，先在单会话把最小可验证闭环和核心规格（`NOTES.md` / 校验脚本）搭牢，再有选择地对高价值模块开启多线程或 `/goal` 迭代，避免在方向未定前盲目并行空烧配额。
