# 评论区总结：《How the Claude Code team thinks about verification》

- **原帖链接**：https://x.com/addyosmani/status/2122590683055993308
- **原作者**：Addy Osmani (`@addyosmani`)
- **采样说明**：原帖顶部显示总回复数为 **183 条**。通过 `browse` MCP 合并采集 X 评论区「最近（55 条）」与「相关（90 条）」双视图，去重后正好获得 **100 条**有效公开评论（自动过滤广告与底部折叠垃圾区）。
- **有效采集样本**：**100 条**（覆盖发布首分钟至 11 月 24 日全部主流讨论）
- **时间跨度**：`2026-11-17 07:21 UTC` 至 `2026-11-24 05:41 UTC`

---

## 一、总体概览与情绪分布

这是三篇系列文中**工程讨论纯度最高**的一篇（实质性工程讨论占比高达 **87%**，AI Bot 召唤仅占 9%），且原作者 Addy Osmani 亲自下场回复了 4 条：

```mermaid
flowchart LR
    Total["100 条公开评论"] --> Dev["实质性一线工程讨论与追问<br/>87 条 (87%)"]
    Total --> Bot["召唤 AI Bot 翻译/总结/收藏<br/>9 条 (9%)"]
    Total --> Author["作者 Addy Osmani 亲自回复<br/>4 条 (4%)"]

    Dev --> D1["“不能让改动修改裁判”深度延伸与漏洞指正"]
    Dev --> D2["E2E / 属性测试 / 差分测试一线实战共鸣"]
    Dev --> D3["单模型调优 vs 跨模型交叉审查之争"]
    Dev --> D4["给裁判打分、预算配比与 39 条清单落地追问"]
    Dev --> D5["非编码迁移难题与 Pangram 人类检测吐槽"]
```

### 一句话核心结论

> 工程界高度认同「**当 AI 写下 90% 代码时，验证本身就是核心产品，且“验证预算应当允许超过写代码预算”**」；社区最推崇的是**差分测试（旧系统做裁判）**、**39 条按 diff 触发的可靠性清单**以及**把审查规则锁在基线分支防 Agent 移动球门柱**，但同时敏锐指出了**“删除无法定位根因的 flaky test 可能破坏不可自改原则”**、**“E2E 脆弱性治理”**以及**“跨模型交叉审查往往能抓出单模型盲区”**三大关键实战议题。

---

## 二、作者 Addy Osmani 的官方补充

1. **提供独立网页版博客入口**：针对读者请求提供非 X 平台的网页版文章（`@AayanShips`、`@oriSomething`），Addy 回复了 `https://claude.dev`（[查看回复](https://x.com/addyosmani/status/2122729535703769416)）。
2. **重申对 E2E 测试的重投入**：回复 `@DeaglePc`（“90% AI 写的代码依然需要好测试”），明确表示：“确实如此，我们在高质量 E2E 等测试上投入了大量精力”（[查看回复](https://x.com/addyosmani/status/2122729364064506009)）。
3. **开放收集文档改进意见**：回复表示要落地到自家代码库的 `@immichaelbayron`，欢迎反馈指南中哪些地方还能写得更清晰（[查看回复](https://x.com/addyosmani/status/2122729958619644234)）。

---

## 三、五大核心讨论主题

### 1. 「绝不能让改动修改裁判」获全场最高共鸣，也揪出关键边界漏洞

- **全场最高赞洞见**：`@klorityx`（16 赞）直指精髓——*“把检查锁在改动无法触碰的分支里，正是让整个闭环可信的关键细节，否则 Agent 只会靠移动球门柱来让测试变绿。”*（[原评](https://x.com/klorityx/status/2122695205669548466)）
- **延伸到测试断言层面**：`@yunhaojiao` 补充了一个极为关键的工程细则——UI 改动后 E2E 挂了，可以允许 Agent 更新定位元素的方式（selector），但**测试的预期断言（what the test expects）必须交由人类确认**（[原评](https://x.com/yunhaojiao/status/2122741689274245606)）。
- **直击原文潜在矛盾**：`@waitingforASI_` 敏锐挑刺——文中说如果 Agent 找不到 flaky test 根因就删掉它并写明原因，*“除非有人工签字批准，否则这本身就是一次改动删掉了自己的检查”*（[原评](https://x.com/waitingforASI_/status/2122612045476741610)）。
- **防作弊延伸追问**：智能合约安全工程师 `@TheBlockChainer` 指出 Agent 在 fuzz 测试中会靠放宽不变量来骗绿灯，追问是否也锁死了 property tests；`@bckth34d` 追问同一个 Agent 写修复和写回归测试时，是否强制要求新测试先在 base commit 上失败、再在 fix commit 上通过；`@wandoliver` 与 `@cetabosa` 主张彻底隔离写代码工具与测试/评分标准的修改权。

### 2. 三大测试类型（E2E / 属性 / 差分）的一线实战经验分享

- **差分测试（Differential）与属性测试（Property）备受推崇**：
  - `@vincenzo_naked` 与中文博主 `@king_ldp` 一致点赞“拿旧系统当裁判”——旧实现不是 Agent 写的，它想悄悄篡改糊弄都糊弄不过去（[原评](https://x.com/vincenzo_naked/status/2122598262829896031)）。
  - `@voceses` 分享硬核实战：自家文本换行器的快路径用**等价性属性（Equivalence）**对照完整 Knuth-Plass 算法在随机生成段落上跑测试——“Agent 可以一整天拼命优化快路径速度，但绝不可能让结果产生丝毫偏差”（[原评](https://x.com/voceses/status/2122709726760976660)）。
  - `@michbarsinai` 建议在 `/verify` 阶段引入形式化方法生成测试；`@kartikb753` 分享在 RL 环境中通过改变假设重算每个单元来防止 Agent 硬抄预期数字作弊。
- **E2E 测试的甜头与脆弱性痛点**：
  - `@keane42443` 盛赞让 Claude Code 按 spec 完整点击真实用户旅程是生产力倍增的隐藏大招；`@staticvar_dev` 分享 Android 移动端实操技巧——先用 `build-brief` 过滤 Gradle 刷屏日志，只把失败任务喂给 Agent，verify 循环立刻大幅好转（[原评](https://x.com/staticvar_dev/status/2122741893708788209)）。
  - `@cosmastech`、`@lunarisvei` 和 `@VolpatoDavide` 集中关注 E2E 因第三方接口、限流和最终一致性引发的 flaky 问题，建议先隔离（quarantine）不稳定用例再交给 Agent；`@ev_whitehouse` 提到用确定性仿真破局；`@ensyiot` 提出盲区警示：“主路径全绿时，怎么抓出 Agent 不小心悄悄删掉的一个快捷键？”

### 3. 「单审查器调优 vs 跨模型堆叠」的实战反驳

- 针对文中“与其叠加更贵的第二审查器，不如调优主审查器”的观点，`@neelshetram` 用亲身实测提出反问：**跨模型厂商是否同样如此？** 他上次构建时把同一份审查分别跑了 Claude、Codex 和 Gemini，结果**每一个模型都抓出了另外两个模型放过的 Bug**（[原评](https://x.com/neelshetram/status/2122637607490211983)）；`@SlivenRed` 也询问这套流程能否套用在 Codex 或 Gemini 上。
- `@yicheng47` 探讨角色拆分：目前把用 computer-use 跑 E2E QA 的角色和纯代码审查者拆开，询问两者上下文是该合并还是继续隔离。

### 4. 「给裁判打分」、预算配比与 39 条清单的落地追问

- **金句与高共鸣点**：
  - `@zomeha38` 提出振聋发聩的观点：**“验证预算应当允许超过写代码的预算（The verification budget should be allowed to exceed the coding budget）”**（[原评](https://x.com/zomeha38/status/2122606099019018529)）。
  - `@plkiouyhh` 对比企业调研数据总结：“写代码从不缺生成器，缺的是能叫停的验收闸”（[原评](https://x.com/plkiouyhh/status/2122611211070005347)）。
- **高频实操追问**：
  - `@woq_si` 最想抄的是“给审查 Agent 本身打分”，追问单句答案钥匙评测集有多大、更新频率多高；
  - `@YXxquf` 追问从 `observe` 切入 `enforce` 是否由真实拦截回归数与误报率量化决定；
  - `@senthazalravi` 对 **39 条按 diff 触发的可靠性清单（每次仅跑 3–10 条）** 印象极深，追问小团队是否同样适用；
  - `@captain_kuro`（1,086 浏览）直接催更：“你们打算公开 `REVIEW.md` 吗？”；`@pwguler` 质疑那 10 个百分点的成功率提升是否只在评分标准容易写的任务上测出。

### 5. 非编码工作迁移担忧与 Pangram 人类检测吐槽

- **向非编程领域迁移的难度**：`@jinaniLXD` 与 `@MauroJPelle` 思考这套 `verify` Skill 能否迁移到内容创作或通用知识工作，担忧非编码任务标准模糊、千人千面，很难做到像代码验证这么干净。
- **细节打假与文长反馈**：`@TommiSap`（1,894 浏览）犀利吐槽文末配图（`Figure 2`）贴出的 Pangram “100% 人类撰写”检测结果——指出文中出现了 4 次默认键盘打不出的短破折号 `–`（en dash），调侃“用 Claude 辅助写文章没关系，但别贴 100% 人类撰写截图”（[原评](https://x.com/TommiSap/status/2122599958474104938)）；`@anyulled` 吐槽把经典的 golden master test 重命名徒增认知负荷；`@steida` 与 `@vishalsingh2972`（“太长不看”）建议下次文首加 TL;DR；`@CananiRoy`（7 赞、3,014 浏览）和 `@adam_north11` 还专门制作了可视化图解总结。
