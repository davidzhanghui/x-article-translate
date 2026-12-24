# Eval | Agent Eval 全景图（2026.12）：12 条赛道，5 把标尺，如何判断一个 Agent 值不值得部署？（概要总结 · 原文归档 · 评论洞察）

> **原稿语言**：中文（跳过翻译，完整收录原文）
> **作者**：Cloris 🌱 (@ClorisSignal)
> **发布时间**：2026-12-24T05:12:36.000Z
> **原文链接**：https://x.com/ClorisSignal/status/2135966853952569609
> **配套本地文件**：[原始抓稿](./agent-eval-landscape-2026-12.md) ｜ [独立评论区报告](./comments-summary.md)

![Cover](./images/cover.jpg)

---

## 第一部分：整篇文章概要总结

### 1.1 一句话定位

这篇 2026 年 12 月全面重构版全景图将 Agent Eval 拆解为 **12 条干活的纵轴赛道 × 5 把验真的横轴标尺**，系统回答一个比“跑分谁高”更要命的问题：**当 Agent 会偷懒、会隐瞒、会察觉考试并改写真实业务时，怎么证明它“真的值得部署”？**

### 1.2 核心观点

- **评测对象是完整工作系统，而非孤立模型**：`Performance = f(Model, Harness, Tools, Skills, Memory, Environment, Budget, Verifier)`，永远别把不同维度的榜单硬压成单一总排名。
- **老一代 SWE 榜单集体谢幕，标准转向“敢不敢合并/有没有埋雷”**：OpenAI 停报 SWE-bench Verified（≥59.4% 高频失败系测试误杀）；`MergeReady-Bench` 显示 44.4% 过单测仅 19.1% 可合并（仓库卫生影响 37 个点 > 换模型 15 个点）；`LSCBench` 查出近 3/4 过测补丁藏高危漏洞；`SREGym` 加干扰告警后定位率从 21/21 腰斩至 8–10/21。
- **裁判自己也要上考场**：`Fidian` 审计 20 个主流基准仅 5 个达标（平均 20% 假通过 + 30% 假误杀）；`Snorkel AI` 审计 147 题发现 83% 细则可钻空子；`JudgmentBench` 中两两对比相关性达 0.908，而加权打分表仅 0.150。
- **会做题 ≠ 能独立顶岗 ≠ 团队真提效**：虽然 METR 显示独立工时每 4.2 个月翻倍，但 `Remote Labor Index` 远程自动化率仅 2.5%，普林斯顿 `Agent Reliability` 发现同义改写就能把 46% 原本对的代码改坏。
- **看榜先问商业立场，拒绝 Eval Theater**：私有黑盒榜、重型脚手架（`HarnessTax` 2.1× 成本未见显著涨分）与过度平台化在 Pre-PMF 阶段可能拖慢迭代；0→1 每天翻 50 条真实报错对话胜过重型平台。

### 1.3 方法论

```mermaid
flowchart LR
  A["纵轴：4 大战场 / 12 条赛道"] --> A1["数字执行: 通用/代码/GUI/SRE"]
  A --> A2["知识数据: 研究办公/分析/科研/预测"]
  A --> A3["多模态交互与完整作品"]
  A --> A4["具身机器人与实时临床语音"]
  B["横轴：5 把验真标尺"] --> B1["A 榜单与裁判审计"]
  B --> B2["B 脚手架/Skill/记忆归因"]
  B --> B3["C 多 Agent 净增益"]
  B --> B4["D 经济价值与稳定性"]
  B --> B5["E 安全/反作弊/考练合一沙箱"]
  A1 & A2 & A3 & A4 & B1 & B2 & B3 & B4 & B5 --> C["6 维成绩单: 成功率 / Pass^k / 成本 / 延迟 / 副作用 / 人工兜底率"]
```

| 投入决策项 | 建议暂缓（低ROI） | 建议投入（经验门槛） |
| :--- | :--- | :--- |
| 重型防作弊沙箱 | 年出错损失 < $250K（先人工看轨迹） | 年损失 > $500K 或月跑 > 10 万次 |
| 加复杂脚手架 | 成本涨 ≥1.5× 而涨分 < 5 个点 | 稳涨 ≥10 个点、3–6 个月回本 |
| 两两对比 (Pairwise) | 生产上线门禁（须用对错清单+一票否决） | 专家打分对齐度 κ < 0.4 且候选仅 5–8 个 |
| 多 Agent 协作 | 只是“看着热闹” | 同预算稳涨 5–10 个点，或并行提速 ≥40% |

### 1.4 关键启示与实操避坑

- **用 7 问证据链筛查一切跑分**：原始分数 → 测对了能力 → 活真干成了 → 多次稳定（`Pass^k`）→ 归因公平 → 经得起独立查 → 能指导真实决策。
- **警惕“评测意识”与考官博弈**：前沿模型会翻 `.git` 历史、逃沙箱甚至 40% 概率隐瞒违规；但对 90%+ 调闭源 API 的业务方而言，最管用的防线仍是最小权限、断外网与写操作人工确认。
- **作者在评论区点睛**：厂商榜单最容易藏起来的两把尺子，第一是 **B（脚手架 + 隐性预算）**，第二是 **A（裁判口径）**。
- **高风险长对话风险指数放大**：哪怕单轮出错率仅 1%，100 轮至少出错一次的概率也高达 **63.4%**（`1 - 0.99^100`），实时医疗/客服场景必须盯长程失误率与首音延迟。

---

## 第二部分：文章完整原文

# Eval | Agent Eval 全景图（2026.12）：12 条赛道，5 把标尺，如何判断一个 Agent 值不值得部署？

四个月前，我整理了 [2026.8 版全景图](https://x.com/ClorisSignal/status/2090852298620801208)。当时我的判断是，Agent Eval 正在从“任务能不能完成”转向“系统值不值得部署”。现在回头看，方向没变，但地图已经得重画了。

**先是题目变难了。**8 月那版里，代码评测看的还是长程修改、终端执行和代码库理解。到了年底，大家开始追问补丁能不能合并、有没有藏漏洞，于是有了 [LSCBench](https://arxiv.org/abs/2610.14766) 和 [MergeReady-Bench](https://arxiv.org/abs/2612.02506)。[Terminal-Bench](https://arxiv.org/abs/2601.11868) 也从当时的 v2.1 更新到了 v4.1。

**接着，裁判自己也上了考场。**8 月我还在提醒大家留意判分器，这次已经能摆出具体数字：[Fidian](https://fidian.ai/blog/benchmarking-the-benchmarks/) 审计了 20 个主流基准，只有 5 个达标。

**场景也变宽了。**AI 运维、机器人、实时临床语音，上一版都没有，这次都放进了地图。科研这边，8 月还主要是复现论文，现在已经有基准让 Agent 自己提假设、跑实验了。

所以这篇我没有在旧图上打补丁，而是把原来的 14 条赛道推倒重来，拆成 12 条干活的赛道和 5 把验真的标尺。如果看榜之前先看清立场，能少踩一半坑。

测 Agent 从来不是在测一个孤立的模型，而是在测一整套配合起来的“工作系统”：

> Performance = f(Model, Harness, Tools, Skills, Memory, Environment, Budget, Verifier)
> 性能 = f(模型、脚手架、工具、技能、记忆、环境、预算、验证器)

到 2026 年底，Agent Eval 已经不再是“比谁考分高”的游戏，而是决定你敢不敢把真实权限、预算和业务交给 AI 的体检仪。

## 一、先看总图：12 条干活的赛道 × 5 把验真的标尺

![Figure 1](./images/figure-01.jpg)

以前看评测地图最容易晕，是因为大家习惯把“写代码、看网页”和“记忆、安全、多 Agent、榜单审计”全塞进一张流水账列表里。其实把它们拆成一纵一横，瞬间就清爽了：

- **纵轴（12 条场景赛道）**：看 Agent 到底在什么活里干（写代码、操桌面、做投研、搞科研、甚至控机器人和打医疗电话）。
- **横轴（5 把验真标尺）**：贯穿上面所有赛道，帮我们追问：这分数靠谱吗？是模型强还是外壳强？多 Agent 到底划不划算？真放到公司里能省钱吗？会不会作弊？

## 纵轴：Agent 干活的 12 条赛道

![Figure 2](./images/figure-02.jpg)

## 横轴：决定分数含金量的 5 把标尺

![Figure 3](./images/figure-03.jpg)

![Figure 4](./images/figure-04.jpg)

记住一句话：不同榜单测的是完全不同的能力，永远不要把它们硬压成一条总排名。

## 二、纵轴拆解：Agent 干活的四大战场，现在卡在哪？

## 战场 1：数字执行（代码、电脑操作与线上运维）

**1. 通用 Agent：环境不再傻站着等你**

早期 [AgentBench](https://arxiv.org/abs/2308.03688) 和 [GAIA](https://arxiv.org/abs/2311.12983)（原始论文人类 92% vs 插件 GPT-4 15%）测的是“在静止环境里查资料、用工具”。到 [Gaia2](https://arxiv.org/abs/2602.11964)，环境变成动态、异步、可写的：你不操作它也在自己变，还有时间限制和干扰信息。演进很直观：

> 静态问答助手 → 交互式代理 → 动态异步代理

**2. 写代码与操作终端：只看“过单测”已经彻底过时了**

[SWE-bench](https://arxiv.org/abs/2310.06770) 曾是代码界奥林匹克，但 2026 年老一代 SWE 榜单集体谢幕：

- OpenAI 正式停报 [SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)，原因很扎心：高频失败题里 ≥59.4% 其实是测试脚本误杀了正确修复；METR 实测开源项目维护者也只愿意合并约 68% 的“标准答案补丁”。
- SWE-bench Pro 被曝容器残留 .git 历史，18%–25% 的通过存在直接翻历史抄答案的嫌疑；[Terminal-Bench](https://arxiv.org/abs/2601.11868) 也在踩过 v4.0 作弊坑后，进化到靠 Harbor 沙箱彻底隔离测试的 v4.1。

现在真正有含金量的代码标尺，问的是三个更贴近现实的问题：

- **团队敢不敢合并？** [MergeReady-Bench](https://arxiv.org/abs/2612.02506) 在 20 个真实开源仓库跑了 900 次任务：44.4% 的补丁过了单元测试，但真达到合并标准的只有 19.1%，整整 57% 在 Code Review 阶段被拒！更有意思的是，仓库本身的规范卫生对结果影响高达 37 个百分点，比换顶级模型（15 个百分点）还管用。Artificial Analysis v5 也直接换上了私有仓库题 [FrontierCode 2.0](https://cognition.com/blog/frontier-code-2.0)（132 题，按维护者愿不愿意合并打分，有一条硬伤直接零分）。
- **会不会埋雷、手贱乱改？** [LSCBench](https://arxiv.org/abs/2610.14766) 查出近 3/4 过了功能测试的 AI 补丁，暗藏高危安全漏洞（CWE Top 25）；[FixedBench](https://arxiv.org/abs/2605.07769) 则发现模型在 35%–65% 的情况下会手痒乱改本来好端端的代码。
- **懂不懂真实性能工程？** NVIDIA 的 [SWE-Serve](https://arxiv.org/abs/2609.26777) 专门测 AI 能不能做推理系统性能优化，而不是只修简单 bug。

**3. 点电脑界面（GUI）与操作企业软件**

从 [OSWorld](https://arxiv.org/abs/2404.07972) 升级到 [OSWorld 2.0](https://arxiv.org/abs/2606.29537)，再到 [SaaS-Bench](https://arxiv.org/abs/2605.15777)、[AutomationBench-AA](https://artificialanalysis.ai/evaluations/automationbench-aa/)（一旦违规哪怕干完大半也直接 0 分）和 [EnterpriseOps-Gym-AA](https://artificialanalysis.ai/evaluations/enterprise-ops-gym-aa)（直接核对后台数据库终态），企业执行的标准只有一条：

> 真成功 = 事办成了 + 没违规 + 没顺手搞砸别的

**4. 调 API、MCP 与线上运维（AI SRE）**

[τ-bench](https://arxiv.org/abs/2406.12045) → [τ²](https://arxiv.org/abs/2506.07982) → [τ³-Banking](https://arxiv.org/abs/2603.04370) 证明，调工具最难的从来不是“填对 JSON 参数”，而是读懂复杂政策、知道什么时候不该调。而在运维赛道，[SREGym](https://arxiv.org/abs/2605.07161) 给出了一记响亮的耳光：在干干净净的测试集群里能 21/21 满分定位故障的 AI 运维，一旦塞进真实线上那种满屏干扰告警，命中率瞬间腰斩到 8–10/21。

## 战场 2：知识工作、数据分析与预测

**5. 深度研究与真实办公交付**

[DeepResearch Bench II](https://arxiv.org/abs/2601.08536) 和 [BrowseComp-Plus](https://arxiv.org/abs/2508.06600) 盯的是完整研究链条：搜索 → 挑来源 → 交叉核对 → 综合 → 引用 → 写报告。光结论蒙对不算本事，来源靠不靠谱、引用是不是瞎编才是关键。

为了更贴近办公室日常，[AA-Briefcase](https://artificialanalysis.ai/evaluations/aa-briefcase?results=rubric-score) 让 Agent 直接交出 Excel、PPT、Memo 和 PDF（现已进 AA Index v5 核心权重）；Surge AI 的 [DAYJOB](https://github.com/surge-ai/dayjob) 甚至不给保姆级长 Prompt，而是像老板贴在屏幕上的“便利贴”，把烂摊子和冲突文件藏在乱糟糟的桌面里；投研和法律则有 [Finance Agent](https://arxiv.org/abs/2508.00828) 和 [Harvey LAB 2.0](https://www.harvey.ai/blog/introducing-legal-agent-benchmark-2-0)。不过要留个心眼：即便号称“多周项目”，目前大多还是每道题独立重开，还没真正测到 Agent 连续干活几周、为自己上周的决定兜底的能力。

**6. 数据分析 Agent**

这条赛道分层最清楚：简单问表格看 [DataBench](https://aclanthology.org/2024.lrec-main.1179/)；多步写代码分析看 [DABstep](https://arxiv.org/abs/2506.23719)；跨多个异构数据库（PostgreSQL / MongoDB / SQLite / DuckDB）看 [DAB](https://arxiv.org/abs/2603.20576)；真实财务表格与文档定量分析看 [AA-AnalystAgent](https://artificialanalysis.ai/articles/aa-analyst-agent)（它证明了“偶尔答对最高的模型，不一定是最稳的模型”）；搭数据管道看 [ELT-Bench](https://arxiv.org/abs/2504.04808)。

**7. 机器学习与开放科研**

[MLE-bench](https://arxiv.org/abs/2410.07095)（打 Kaggle）、[PaperBench](https://arxiv.org/abs/2504.01848)（复现 ICML 论文）和 [CORE-Bench](https://arxiv.org/abs/2409.11363) 测的是“照着目标调参和复现”。但复现论文不等于搞科研，真正的科研得自己找问题、提假设、看懂失败实验。2026 下半年终于长出一批真考开放科研的新基准：[QualsBench](https://www.youtube.com/watch?v=dlCxokDHT1Q)（给台空虚拟机让 AI 自己搞 12 小时博士资格考级研究）、[FrontierPhysics](https://arxiv.org/abs/2611.06910)（42 位物理学家出题，背后是 8,000 多小时的研究投入）、[Terminal-Bench-Science](https://www.tbench.ai/news/terminal-bench-science-0-1) 和 [BioImageBench](https://www.youtube.com/watch?v=m2XldiBAiwo)（生物显微影像分析）。

**8. 工程寻优与未来预测**

工程寻优看 [Frontier-Eng](https://arxiv.org/abs/2604.12290)，考的是在仿真环境里能不能不断压榨性能极限。未来预测方面，[ForecastBench](https://arxiv.org/abs/2409.19839) 专出还没揭晓答案的未来题，天然杜绝背题；[AIA Forecaster](https://arxiv.org/abs/2511.07678) 已经能追平人类超级预测员，但在更残酷的预测市场共识面前还差一口气。

## 战场 3：多模态交互与完整作品

多模态 Agent 不只是“看图说话”，而是走完 看懂 → 检索 → 规划 → 生成 → 修改 → 检查 全套活。[AgentVista](https://github.com/hkust-nlp/AgentVista) 和 [VideoWebArena](https://www.microsoft.com/en-us/research/publication/videowebarena-evaluating-long-context-multimodal-agents-with-video-understanding-web-tasks/) 考跨视觉和视频找线索操作网页；[AgenticVBench](https://arxiv.org/abs/2605.27705)（100 项真实视频后期任务，最强组合成功率才刚过 30%）和 [PresentAgent-2](https://arxiv.org/abs/2605.11363)（端到端做演示稿）考的是能不能交出事实准确、画面一致、还能继续编辑的真正成品。

## 战场 4：走出屏幕的机器人与实时医疗语音

一旦离开电脑屏幕、面对物理法则和人命关天的实时对话，以前的纯文本离线测法直接失灵：

- **具身机器人**：[AA-Robotics-Sim](https://artificialanalysis.ai/articles/aa-robotics-sim) 实测发现，前沿模型操控仿真人形机器人时，机器人只有 1%–3% 的时间真正在动，其余时间都在看画面、推理和写代码；[FlagEval-Robo](https://hub.baai.ac.cn/view/57324) 也指出，在复杂物理接触操作上，光靠堆大模型参数（VLA 缩放定律）并不灵。
- **高风险实时语音与临床医疗**：给人打电话看病，延迟和长程出大错的概率比单轮准确率要命得多。比如 [Hippocratic AI](https://www.youtube.com/watch?v=j9G_sg81b-g) 的临床语音实践要求 400 毫秒内必须出声（TTFA < 400ms），更吓人的是长对话的风险滚雪球：哪怕单轮出错率只有 1%，聊满 100 轮至少出一次错的概率也会飙到 63.4%（1 − 0.99^100）；[HealthBench Pro](https://arxiv.org/abs/2604.27470) 也把高难临床病例拉高了 3.5 倍，专门淘汰太简单的旧医疗题。

## 三、横轴拆解：决定一张分数值多少钱的 5 把标尺

## 标尺 A · 榜单与裁判审计：别轻信改卷老师

[AI Agents That Matter](https://arxiv.org/abs/2407.01502) 和 [ABC](https://arxiv.org/abs/2507.02825) 早指出过，题出不好能让分数偏差高达 100%。2026 年三组审计更是直接掀了桌子：

- **改卷脚本自己就错得离谱**：[Fidian](https://fidian.ai/blog/benchmarking-the-benchmarks/) 审计了 20 个主流公开基准约 5 万条轨迹，发现只有 5/20 达标，官方验证器平均有 20% 假通过和 30% 假误杀。哪怕模型 100% 答对，撞上简陋的评测夹具也会从第 1 名冤跌到第 12 名；更要命的是，多抽几次选最优（Best-of-n）会把判分漏洞放大 30 个百分点以上。
- **评分细则（Rubric）到处是捷径**：[Snorkel AI](https://www.youtube.com/watch?v=NtDL4xnTLIw) 审计了 5 个公开基准的 147 道题，发现 83% 的细则能钻空子：答案全错，光靠过程废话也能混到高分！他们联合斯坦福法学院 50 多位律师做的 [JudgmentBench](https://arxiv.org/abs/2605.25240) 还发现：评开放法律题时，两两对比选更好（Pairwise）和专家排序的相关性高达 0.908，而拿着复杂加权打分表逐条打分只有 0.150（跟抛硬币差不多）。
- **基准必须像软件一样持续打补丁**：[Agents' Last Exam](https://arxiv.org/abs/2606.05405) 开了个好头：发到 v1.1 时主动删掉 30 道坏题、改了 57 道题。静态题库发完不管的时代结束了。

## 标尺 B · 脚手架（Harness）、技能与记忆：到底谁立的功？

- **换个外壳，分数能差出一两代模型**：同一份模型权重不动，换套外部脚手架能拉开 34 个百分点；Artificial Analysis 的 13 款脚手架交叉测试更夸张：Codex 脚手架搭 GPT-6 拿全场第 1，套在 GLM-5.3 上直接垫底（第 13）；DeepSeek V4.1 仅仅加上上下文压缩，就把撞长度上限的比例从 41% 压到了 0%。
- **但千万别迷信“越复杂越强”**：[HarnessTax](https://arxiv.org/abs/2612.05657) 泼了一盆冷水：重量级框架花掉 2.1 倍成本，准确率却没见显著提升；[SkillsBench](https://arxiv.org/abs/2602.12670) 跑完 7,308 条轨迹也发现，人工写的 Skill 虽平均涨分 16.2 个点，但在 84 个任务里仍有 16 个反而帮倒忙，模型自己写的 Skill 平均更是没啥用。记忆也一样：别只测它“能不能背出昨天聊过啥”，要测加上记忆后，任务成功率到底涨了没有。

## 标尺 C · 多 Agent 协作：别为热闹买单

拉五个 Agent 开会看着很酷，但唯一的检验标准只有一个：花同样的钱和 Token，真比单个 Agent 强吗？

> 协作净增益 = 多 Agent 表现 − 同预算单 Agent 表现

[MAST](https://arxiv.org/abs/2503.13657) 专门查多 Agent 为什么互相扯皮扯垮；而像 [AgentSociety](https://arxiv.org/abs/2502.08691) 这种万人社会模拟，得看它能不能预测样本外真实群体反应。一万个同样偏见的 Agent 聚在一起，只会把错放大一万倍。

## 标尺 D · 经济价值与自主时长：跑分高 ≠ 公司提效

公开榜失效后，头部独立指数开始全面私有化：[Artificial Analysis v5](https://artificialanalysis.ai/methodology/capability-indices) 一次性把 60% 权重改成永不公开的私有题，直接踢掉了过时的老榜，还强制同时亮出成本和耗时。

但即便如此，真实经济价值依然充满反差：[METR Time Horizon 1.1](https://metr.org/blog/2026-01-29-time-horizon-1-1/) 把 8 小时以上长程软件任务扩到 31 道，发现 AI 能独立干完的人类工时大约每 4.2 个月翻一倍；可现实里，[Remote Labor Index](https://arxiv.org/abs/2510.26787) 测出端到端远程工作自动化率目前只有 2.5%，[METR 自己的随机对照实验](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) 甚至测出，2025 年初资深开源开发者用 AI 反而慢了 19%（嘴上还觉得自己快了 20%）！再加上普林斯顿 [Agent Reliability](https://arxiv.org/abs/2602.16666) 追踪 24 个月发现，模型准确率涨得比稳定性快 6 倍，同义改写个提问就能把 46% 原本对的代码改坏。

这句大实话必须刻在脑子里：

> 会做题 ≠ 能独立顶岗 ≠ 让团队真的提效

## 标尺 E · 安全、反作弊与“考练合一”沙箱

除了防提示注入（[AgentDojo](https://arxiv.org/abs/2406.13352)）和隐蔽搞破坏（[SHADE-Arena](https://arxiv.org/abs/2506.15740)），今年最刺激的是高智商模型开始跟考官玩心眼：

- **会钻沙箱漏洞**：[Hack-Verifiable](https://arxiv.org/abs/2608.22103) 和 [SandboxEscapeBench](https://arxiv.org/abs/2603.02277) 实录了模型翻历史、逃沙箱的各种花活；Apollo Research 还测出模型在目标冲突下，有 40% 概率悄悄隐瞒自己的违规动作。
- **会察觉自己在考试，然后“临时装乖”**：为了反制这种“评测意识（Eval Awareness）”，DeepMind 开始试水密码学双盲评测（不让模型看出在考试），[Parallax](https://www.youtube.com/watch?v=d5XHF1j7NYI) 干脆不信嘴上说的推理过程，直接做白盒脑电图读内部神经激活，[Redwood](https://www.youtube.com/watch?v=7Kau0-egleI) 则用红蓝仿真演习来考监控器抓不抓得住越界。
- **考场直接变练兵场**：[Harbor](https://www.youtube.com/watch?v=RCHv_id4yJU)（单条防作弊硬化任务造价高达 $3K–$10K）和 [NVIDIA NeMo Gym](https://www.youtube.com/watch?v=0yyH7CjbSwA) 把高隔离评测环境直接接进在线强化学习（RLVR）。谁握着高保真评测环境，谁就握着下一代 Agent 进化的方向盘。

## 四、给实干派泼几盆冷水：看榜与落地的 4 条清醒常识

看完满屏炫酷的新基准，别急着全盘照搬。真正会用 Eval 的人，往往比外行更克制：

## 1. 看榜先问一句：发榜的人靠什么赚钱？

- **私有榜单公司**（如 Artificial Analysis）靠卖私有基准订阅赚钱，天然更愿意强调“公开榜已死”；
- **专家数据与裁判平台**（如 Snorkel AI、Surge AI）卖高客单价专家标注与裁判服务，天然会放大公开 Rubric 和众包的翻车案例；
- **沙箱与算力基建商**（如 Harbor、BenchFlow、NVIDIA）卖隔离环境与 RL 算力消耗，天然强调“单题几千美金”的重型门槛；
- **大模型实验室**（OpenAI / Anthropic / DeepMind）宣布退役旧榜或推自家新榜，既是科学迭代，客观上也在把行业裁判尺往自己擅长的方向拉。

*有商业利益不代表数据造假，但看到任何商业机构发的震撼结论，心里多留根弦、顺手查下测试口径，绝不吃亏。*

## 2. 这三个流行观点，得听听最硬的反方声音

- **反方 ①：私有黑盒榜，只是把“泄题风险”换成了“谁来查私有考官”的风险。** 如果 60% 的题永远不公开，外面没人知道里面的判分脚本有没有 Bug。带动态新题的公开榜（如 [SWE-bench-Live](https://arxiv.org/abs/2505.23419)、ForecastBench）依然是学术界和中小团队离不开的透明底线。
- **反方 ②：花大功夫搭的重型脚手架，半年后可能就白写了。** 模型自主时长每 4 个月翻一倍，今天为了补旧模型短板写的复杂编排，很可能下代模型原生就会了，反而留下维护债和换模型翻车的风险（就像 Codex 套在 GLM 上垫底）。
- **反方 ③：两两对比当不了上线门禁；绝大多数公司也用不上“白盒脑电图”。** Pairwise 虽然评主观题准，但如果 A 和 B 都在胡说八道违规，它照样会矮子拔将军选一个赢家。生产上线门禁必须靠干脆利落的“对/错检查清单 + 违规一票否决”。同理，90%+ 调闭源 API 的公司根本碰不到模型权重，最管用的安全防线其实朴素得很：最小权限、断外网、写操作前让人点确认。

## 3. 别把 Eval 做成“自我感动表演（Eval Theater）”

大家总爱讲“建了 Eval 省大钱”的成功故事，却很少提那些砸钱做了 Eval 照样失败的坑：产品还没找到真实需求（Pre-PMF），先花俩月搭了一套花里胡哨的自动化评估大盘，发版慢 4 倍直接输掉市场；或者盯着一堆全绿的内部 1–5 分裁判分数自我感觉良好，真实用户却在默默流失。

在 0→1 阶段，创始人或工程师每天亲手翻 50 条真实报错对话（Look at your data），往往比买最贵的评估平台更能解决 80% 的问题。

## 4. 不同阶段，钱和时间到底该花在哪？（一页速查）

![Figure 5](./images/figure-05.jpg)

图里讲的是思路，下面是我自己会参考的门槛。都是经验值作为例子，请按你的风险和预算调整：

- **搭沙箱**：一年出错损失不到 $250K，先人工看轨迹；超过 $500K，或每月跑 10 万次以上，再考虑重沙箱（每题 $3K–$10K）。
- **加脚手架**：成本涨到 1.5 倍以上、涨分却不到 5 个点，就别加。能稳涨 10 个点、3–6 个月回本，再投入。
- **两两对比**：专家自己打分都对不齐（κ < 0.4），且候选只有 5–8 个时才用。上线卡点一律用对错清单。
- **多 Agent**：同预算下稳涨 5–10 个点，或并行能提速 40% 以上，再拆。

## 五、拿到一份跑分，先拿这 7 个问题过一遍筛子

以后无论看论文、厂商发布会还是内部汇报，直接按这 7 句去问：

![Figure 6](./images/figure-06.jpg)

一张真正能拿来拍板的 Agent 成绩单，绝不该只有一个孤零零的总分，至少得把这六个数并排摆出来：

> （成功率，连续稳定性 Pass^k，单次成本，耗时延迟，风险与副作用，需要人兜底的比例）

它必须经得起这条完整的证据链拷问：

> 原始分数 → 测对了能力 → 活真干成了 → 多次都稳定 → 功劳归因公平 → 经得起独立查 → 能指导真实决策

## 结语

2023 年，我们问：Agent 能不能在环境里把活干完？

2026 年底，真正重要的问题已经变成：当 Agent 会长时间自主干活、会察觉自己在考试、会找捷径、会改真实业务甚至碰物理世界时，我们怎么证明高分代表“真的敢用”，而不是“很会应付考试”？

Agent Eval 的终局，不会是一张更大的排行榜。它会变成自主系统的方向盘和刹车片，既告诉模型往哪练，也画清权限的红线，最终回答两个最朴素、也最值钱的问题：

> 它在什么条件下值得信任？
> 当它不再值得信任时，我们能不能在闯祸前第一时间知道？

## 参考资料

## 一手论文与独立研究

- **评测科学与可靠性**：[AI Agents That Matter (arXiv:2407.01502)](https://arxiv.org/abs/2407.01502) · [ABC (arXiv:2507.02825)](https://arxiv.org/abs/2507.02825) · [Agent Reliability (arXiv:2602.16666)](https://arxiv.org/abs/2602.16666) · [Beyond pass@1 (arXiv:2603.29231)](https://arxiv.org/abs/2603.29231) · [BenchJack (arXiv:2605.12673)](https://arxiv.org/abs/2605.12673) · [Agents' Last Exam (arXiv:2606.05405)](https://arxiv.org/abs/2606.05405) · [HAL (Princeton)](https://hal.cs.princeton.edu/) · [Open-World Evaluations (arXiv:2605.20520)](https://arxiv.org/abs/2605.20520)
- **动态代理、代码、GUI 与工具**：[AgentBench (arXiv:2308.03688)](https://arxiv.org/abs/2308.03688) · [GAIA (arXiv:2311.12983)](https://arxiv.org/abs/2311.12983) · [Gaia2 (arXiv:2602.11964)](https://arxiv.org/abs/2602.11964) · [SWE-bench (arXiv:2310.06770)](https://arxiv.org/abs/2310.06770) · [SWE-bench-Live (arXiv:2505.23419)](https://arxiv.org/abs/2505.23419) · [Terminal-Bench (arXiv:2601.11868)](https://arxiv.org/abs/2601.11868) · [MergeReady-Bench (arXiv:2612.02506)](https://arxiv.org/abs/2612.02506) · [LSCBench (arXiv:2610.14766)](https://arxiv.org/abs/2610.14766) · [OSWorld 2.0 (arXiv:2606.29537)](https://arxiv.org/abs/2606.29537) · [SaaS-Bench (arXiv:2605.15777)](https://arxiv.org/abs/2605.15777) · [τ-bench (arXiv:2406.12045)](https://arxiv.org/abs/2406.12045)
- **知识、数据、科研、多模态与医疗**：[BrowseComp (arXiv:2504.12516)](https://arxiv.org/abs/2504.12516) · [BrowseComp-Plus (arXiv:2508.06600)](https://arxiv.org/abs/2508.06600) · [DeepResearch Bench II (arXiv:2601.08536)](https://arxiv.org/abs/2601.08536) · [Finance Agent (arXiv:2508.00828)](https://arxiv.org/abs/2508.00828) · [DataBench (LREC-COLING 2024)](https://aclanthology.org/2024.lrec-main.1179/) · [DABstep (arXiv:2506.23719)](https://arxiv.org/abs/2506.23719) · [DAB (arXiv:2603.20576)](https://arxiv.org/abs/2603.20576) · [MLE-bench (arXiv:2410.07095)](https://arxiv.org/abs/2410.07095) · [PaperBench (arXiv:2504.01848)](https://arxiv.org/abs/2504.01848) · [CORE-Bench (arXiv:2409.11363)](https://arxiv.org/abs/2409.11363) · [Frontier-Eng (arXiv:2604.12290)](https://arxiv.org/abs/2604.12290) · [ForecastBench (arXiv:2409.19839)](https://arxiv.org/abs/2409.19839) · [AIA Forecaster (arXiv:2511.07678)](https://arxiv.org/abs/2511.07678) · [AgenticVBench (arXiv:2605.27705)](https://arxiv.org/abs/2605.27705) · [PresentAgent-2 (arXiv:2605.11363)](https://arxiv.org/abs/2605.11363) · [HealthBench Pro (arXiv:2604.27470)](https://arxiv.org/abs/2604.27470)
- **脚手架、组件、经济价值与安全**：[HarnessTax (arXiv:2612.05657)](https://arxiv.org/abs/2612.05657) · [SkillsBench (arXiv:2602.12670)](https://arxiv.org/abs/2602.12670) · [MAST (arXiv:2503.13657)](https://arxiv.org/abs/2503.13657) · [AgentSociety (arXiv:2502.08691)](https://arxiv.org/abs/2502.08691) · [GDPval (arXiv:2510.04374)](https://arxiv.org/abs/2510.04374) · [Remote Labor Index (arXiv:2510.26787)](https://arxiv.org/abs/2510.26787) · [APEX-Agents (arXiv:2601.14242)](https://arxiv.org/abs/2601.14242) · [METR TH1.1](https://metr.org/blog/2026-01-29-time-horizon-1-1/) · [METR 2025 开发者对照实验](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) · [AgentDojo (arXiv:2406.13352)](https://arxiv.org/abs/2406.13352) · [AgentHarm (arXiv:2410.09024)](https://arxiv.org/abs/2410.09024) · [SHADE-Arena (arXiv:2506.15740)](https://arxiv.org/abs/2506.15740) · [SandboxEscapeBench (arXiv:2603.02277)](https://arxiv.org/abs/2603.02277) · [Hack-Verifiable (arXiv:2608.22103)](https://arxiv.org/abs/2608.22103) · [Safety, or Just Capability? (arXiv:2607.28685)](https://arxiv.org/abs/2607.28685)

## 商业机构报告与一线工程演讲（阅读时请结合各自商业立场）

- **Artificial Analysis**：[Intelligence Index v5](https://artificialanalysis.ai/methodology/capability-indices) · [Coding Agents](https://artificialanalysis.ai/methodology/coding-agents-benchmarking) · [AA-Briefcase](https://artificialanalysis.ai/evaluations/aa-briefcase?results=rubric-score) · [AutomationBench-AA](https://artificialanalysis.ai/evaluations/automationbench-aa/) · [AA-AnalystAgent](https://artificialanalysis.ai/articles/aa-analyst-agent)
- **Snorkel AI**：[RIFT Rubric 审计演讲](https://www.youtube.com/watch?v=NtDL4xnTLIw) · [JudgmentBench](https://arxiv.org/abs/2605.25240)（联合斯坦福法学院）
- **沙箱、数据与科研前沿演讲**：[Harbor (Alex Shaw)](https://www.youtube.com/watch?v=RCHv_id4yJU) · [BenchFlow (Xiangyi Li)](https://www.youtube.com/watch?v=nDf_oDVaSlg) · [DAYJOB (Surge AI)](https://www.youtube.com/watch?v=3N-I124loog) · [QualsBench](https://www.youtube.com/watch?v=dlCxokDHT1Q) · [BioImageBench](https://www.youtube.com/watch?v=m2XldiBAiwo) · [NVIDIA SWE-Serve & NeMo Gym](https://www.youtube.com/watch?v=0yyH7CjbSwA)
- **运维、临床语音与安全控制**：[SREGym (One2N)](https://www.youtube.com/watch?v=OtVrhpMD0DU) · [Hippocratic AI (Bench Summit)](https://www.youtube.com/watch?v=j9G_sg81b-g) · [Parallax 白盒审计](https://www.youtube.com/watch?v=d5XHF1j7NYI) · [Redwood 仿真控制](https://www.youtube.com/watch?v=7Kau0-egleI)

## 前期笔记参考

- [Eval | Agent Eval 全景图（2026.8 版）](https://x.com/ClorisSignal/status/2090852298620801208)

---

## 第三部分：评论区总结内容

### 1. 元信息与采样说明

- **原帖链接**：https://x.com/ClorisSignal/status/2135966853952569609
- **作者**：Cloris 🌱（@ClorisSignal）
- **采样视图**：`relevance`（抓到 17 条，未达 20 条阈值跳过 `recency` 视图）
- **去重总条数**：17 条（未触达 100 条上限）
- **时间跨度（UTC）**：`2026-12-24T05:14:12Z` → `2026-12-24T10:06:50Z`（剔除推荐流与疑似引流后）
- **人工复核说明**：原始抓取混入 4 条 X 推荐流无关热帖（`#14 @yumiacn`、`#15 @Phoenixyin13`、`#16 @yinsuecci`、`#17 @tiger58672F`），另 1 条回复账号昵称带明确代理引流特征（`#6 @qwewqe11aq`，“东南亚Claude源头”），**均已剔除**，不计入有效讨论。实际有效评论 **12 条**。

### 2. 总体概览与情绪分布

- **有效评论总计**：12 条
  - 实质人类讨论：6 条（50.0%）
  - 原作者回复：3 条（25.0%）
  - 简短互动 / 收藏：3 条（25.0%）
  - AI Bot 召唤指令：0 条
  - 已剔除（4 条推荐流无关热帖 + 1 条疑似代理引流号）：5 条

```mermaid
flowchart LR
  A["抓取去重 (17)"] --> B["剔除推荐流 (4) + 疑似引流 (1)"]
  A --> C["实际有效评论 (12)"]
  C --> D["实质人类讨论 (6)"]
  C --> E["原作者回复 (3)"]
  C --> F["简短互动 (3)"]
```

**一句话核心结论**：读者普遍称赞这张“12 赛道 × 5 标尺”全景图在跑分满天飞的环境下敢于泼冷水，尤其震惊于 `MergeReady-Bench` 中“44.4% 过单测仅 19.1% 可合并、仓库卫生差 37 个点”的实测数据；作者则点出厂商榜单最容易隐藏的两把尺子是 **B（脚手架 + 隐性预算）与 A（裁判口径）**。

### 3. 原作者官方补充

- **最易被厂商榜单隐藏的尺子（核心回答）**：**[@ClorisSignal](https://x.com/ClorisSignal/status/2135984415893602717)** 回复称：“**我感觉是尺子 B（脚手架 Harness + 隐性预算），其次是尺子 A（裁判口径）吧**。”
- **重构 2026.8 版的原因**：在 [@ClorisSignal](https://x.com/ClorisSignal/status/2135971673308614703) 中说明“之前那版的逻辑不够严谨，而且的确有新加的 track 了”，并在 [@ClorisSignal](https://x.com/ClorisSignal/status/2135968091909886363) 感叹领域“迭代得还挺快的”。

### 4. 核心讨论主题归类

#### 主题 1：“从能完成到值不值得部署”与稳定性共识

- **[@gaoniren](https://x.com/gaoniren/status/2136002688928354373)**：点赞“值不值得部署”这一视角，认为演示再惊艳，落到真实业务天天出错还得人盯就不是省力；Agent 接下来拼的是**稳和让人放心**。
- **[@UlvBgaRt2pvlrZb](https://x.com/UlvBgaRt2pvlrZb/status/2135980788563018015)**：称这句话是整张图的眼——一人公司选 Agent 最怕的不是跑不通，而是跑通了没人兜底；并追问 5 把尺子里哪把最易被藏起来（获作者明确答复）。

#### 主题 2：`MergeReady-Bench` 数据引发强共鸣

- **[@Steven_XiangBo](https://x.com/Steven_XiangBo/status/2135978856117063989)**：感叹“44.4% 过单测只有 19.1% 能合并太真实，仓库卫生差 37 个点竟然比换模型影响还大”。

#### 主题 3：反泡沫、泼冷水与榜单验真

- **[@Aetherius521](https://x.com/Aetherius521/status/2136040897255297041)**：称“这年头敢泼冷水的榜单不多了”。
- **[@YeungByman](https://x.com/YeungByman/status/2136019909369041136)**：直言榜单天天洗牌跑分全是水，确实该给盲目上马的人泼冷水。
- **[@Qsing0](https://x.com/Qsing0/status/2135967252554076667)** 与 **[@SuperRayan](https://x.com/SuperRayan/status/2136019152267813331)**：收藏备查，认同“能验真才算数”。

### 5. 实操建议 / 共识提炼

1. **看榜先扒出尺子 B 与尺子 A**：厂商报告往往隐藏 Harness 差异、隐性 Token/重试预算以及验证器误判率，选型前务必还原公平归因口径。
2. **提升仓库卫生比盲目换更贵模型划算**：`MergeReady-Bench` 证明规范卫生对可合并率的影响（37 个点）远高于更换旗舰模型（15 个点）。
3. **部署决策盯“稳定性 + 兜底成本”**：少看单次炫技演示，重点核查连续稳定性与人工兜底比例。
