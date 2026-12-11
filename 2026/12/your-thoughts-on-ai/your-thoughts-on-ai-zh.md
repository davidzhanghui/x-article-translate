# 50 万人想要怎样的 AI：Anthropic 覆盖 180 国的全球定性研究报告（概要总结 · 全文翻译 · 受访者原声洞察）

> **英文原标题**：What half a million people want from AI (Your thoughts on AI)
> **作者**：Societal Impacts, The Anthropic Institute（`@AnthropicAI`）
> **发布时间**：2026-12-10T00:00:00.000Z
> **原文链接**：https://institute.anthropic.com/your-thoughts-on-ai/
> **配套本地文件**：[英文原稿](./your-thoughts-on-ai.md) ｜ [独立受访者原声洞察报告](./comments-summary.md)

![Cover](./images/cover.png)

---

## 第一部分：整篇文章概要总结

### 1.1 一句话定位

Anthropic 社会影响团队通过 Anthropic Interviewer 对全球 **180 个国家的 490,074 人** 开展每人约 15 分钟的深度开放式访谈（总时长折合逾 14 年，其中 187,098 份实录公开），完成了迄今人类历史上规模最大的定性调研，系统揭示全球公众对 AI 的真实诉求、经济体感错位、人性底线与未来期待。

### 1.2 核心观点

- **安全 vs 普惠的全球经济分层**：国家越富裕，民众越要求 Anthropic 把 AI 做得更安全（相关性 $r = 0.886$），欧美澳更倾向呼吁减速/暂停；国家收入越低，民众越抱怨 AI 太贵（$r = -0.894$），非洲与拉美最核心的诉求是降价与扩大访问权限；而东亚与中亚则更倾向加速发展以应对老龄化与劳动力短缺。
- **“我受益、他人受损”的显著经济与认知错位**：谈及自身经济境况时，**76%** 的案例表示 AI 带来了改善（蓝领/服务业跃迁率最高，艺术与创意行业受损最重，软件工程师两极分化接近五五开）；但一谈到身边人，比例彻底反转——**82%** 的案例都在讲 AI 让别人处境变糟。同样地，谈负面经历时提及“他人或泛指 AI”的比例是正面经历的 6 倍（24% vs 4%）。
- **最想保护的三大人类领地**：**工作、友谊与艺术**。北美与西欧最怕失去友谊与真实社交，东亚与东欧最想守住艺术，其余大多数地区最想守住工作。此外，即便问卷未直接提问，仍有 **215,038 人** 自发表达了对「过度依赖 AI、丧失独立思考能力」的深层忧虑。
- **最期待 AI 重塑的三大领域**：**教育、工作与政府**（以及自发高频提及的医学/癌症科研）。但课堂内存在巨大撕裂——**74%** 的学生觉得 AI 帮了自己，却只有 **34%** 觉得 AI 帮了同学、仅 **14%** 的教师认为 AI 帮了学生。

### 1.3 核心数据全景对比

```mermaid
flowchart TD
    Study["Anthropic 全球定性研究<br/>490,074 名受访者 · 180 国 · 2026年10月"]
    Study --> P1["发现 01：对 Anthropic 的诉求"]
    Study --> P2["发现 02：经济与任务体感"]
    Study --> P3["发现 03：最想守护的边界"]
    Study --> P4["发现 04：最想重塑的领域"]

    P1 --> P1A["欧美东亚大洋洲：更安全<br/>欧美澳偏向放慢 · 东亚偏向加速"]
    P1 --> P1B["非拉中东及南亚东南亚：更普惠低价"]

    P2 --> P2A["自身经济：76% 改善 / 24% 受损<br/>蓝领服务跃迁最高 · 创意行业受损最重"]
    P2 --> P2B["身边人经济：82% 受损 / 18% 改善<br/>软件业代码审查 2/3 负评（认知疲劳）"]

    P3 --> P3A["北美西欧：友谊与社交<br/>东亚东欧：艺术 · 其余地区：工作"]
    P3 --> P3B["21.5 万人自发警示“过度依赖”"]

    P4 --> P4A["教育：学生 74% 好评 vs 教师 14% 好评<br/>工作：去枯燥 vs 保岗位"]
    P4 --> P4B["政府：欧美减繁文缛节 · 发展中国家反腐<br/>科研：攻克癌症与罕见病"]
```

| 观测维度 | 关键量化指标 / 对比 | 区域或人群显著分化 |
| :--- | :--- | :--- |
| **安全 vs 价格相关性** | 国家 GDP 与“要安全” $r = 0.886$；与“太贵” $r = -0.894$ | 撒哈拉以南非洲抱怨太贵的比例是北美的 4 倍 |
| **开发节奏态度** | 东亚：8.0% 呼吁加速 vs 2.3% 呼吁减速；大洋洲：6.8% 减速 vs 3.3% 加速 | 东亚/中亚偏加速（缓解劳动力短缺）；欧美澳偏减速 |
| **经济影响（自己 vs 身边人）** | 谈自己：76% 帮助 vs 24% 伤害；谈身边人：18% 帮助 vs 82% 伤害 | 体力/服务业跃迁率最高；艺术媒体受损概率高 2 倍；程序员两极分化 |
| **任务满意度** | 8 大任务类别总体 76% 正面；情感自我反思 90% 正面，政治社会议题 40% 正面 | 软件开发中前端/桌面开发多好评，但代码审查（Code Review）2/3 为负评 |
| **课堂 AI 评价** | 学生评自己 74% 正面、家长评孩子 62% 正面、学生评同学 34% 正面、教师评学生 14% 正面 | 教师普遍担忧“虚假掌握感”与脱离工具后的能力真空 |
| **隐私回避偏好** | 最常回避向 AI 透露个人隐私，主要担忧数据去向与输出质量 | 南亚避传个人/家庭照片；日韩避传工作细节；欧美澳避传健康隐私 |

### 1.4 关键启示与实操避坑

1. **做 AI 产品与定价时正视全球支付能力落差**：对发达市场而言痛点是功能边界与额度上限，而对新兴市场而言月费可能等同于四分之一月薪；区域差异化定价与低成本推理是真正的全球化杠杆。
2. **警惕工程与教育中的“高频审查认知疲劳”与“虚假掌握感”**：AI 生成代码极快，但代码审查已成为软件团队的头号负评痛点（从日审 1 次暴增到 10 次）；在学习与新人培养中，必须守住“先懂第一性原理，再用电动工具”的底线，避免陷入离开工具就得零分的假繁荣。
3. **设计“保留人类主体性”的交互边界**：超 21 万人对丧失思考力与情感外包（连回复母亲或伴侣都交给 AI）感到不安——真正长期赢得信任的 AI 产品，应当是增强人类能力与留出思考空间的协作伙伴，而非替人活着的替代品。

---

## 第二部分：文章中文全文翻译

# 50 万人想要怎样的 AI

我们向 180 个国家的民众询问了他们对“被 AI 重塑的世界”的愿景。

*社会影响团队，Anthropic 研究院（Societal Impacts, The Anthropic Institute） · 2026 年 12 月 10 日 · [下载 PDF 报告](https://institute.anthropic.com/your-thoughts-on-ai/analysis/what-half-a-million-people-want-from-ai.pdf)*

今年秋天，我们就“希望从 AI 获得什么”这一主题访谈了近 50 万人。我们询问 AI 对他们意味着什么、迄今为止为他们解锁了哪些可能，以及是否带来了任何代价；我们也询问他们希望 AI 重塑社会的哪些方面，又希望哪些领域保持原样、不受触碰。我们一共收到了来自 180 个国家的回复，这很可能是人类迄今开展过规模最大的一项定性研究。

我们的分析覆盖了全部 **490,074 份访谈**。在征得受访者同意后，我们公开了其中的 **187,098 份访谈实录**（[注 1](https://institute.anthropic.com/your-thoughts-on-ai/analysis/#note-1)），你可以在线[浏览探索](https://institute.anthropic.com/your-thoughts-on-ai/explore/)或[下载](https://institute.anthropic.com/your-thoughts-on-ai/download/)这些完整文字稿。

多项显著规律浮出水面：

- 在高收入国家，人们最常呼吁的是“更安全的 AI”；而在低收入国家，人们更倾向于呼吁“更便宜、更易获取的 AI”。
- 在表示 AI 改变了自身经济状况的人群中，大多数人称 AI 让自己的处境变好了——尤其是从事体力劳动、服务业以及医疗、法律等领域的从业者。但创意行业从业者更有可能表示 AI 让他们失去了工作或客户。
- 当被问及“不希望 AI 改变什么”时，最常见的回答是**工作、友谊与艺术**。许多人还担忧自己会丧失独立思考的能力。
- 放眼全球，人们一致希望 AI 能够改善**教育、工作与政府治理**，但首要诉求因地区而异：非洲、南亚和拉丁美洲最期待改善教育；西欧最期待改善政府；而北美、东亚和大洋洲则最期待改善工作。

## 我们如何设计并开展这项研究

在 2026 年 9 月 29 日至 10 月 7 日期间，我们向 Claude 用户展示了一条弹窗，邀请他们参与调研。

每次访谈均由 [Anthropic Interviewer](https://www.anthropic.com/about-anthropic-interviewer) 完成——这是一款使用 Claude 开展开放式深度对话的工具。每场访谈历时约 15 分钟，围绕 9 个问题探讨 AI 正在如何改变受访者的生活，以及他们对 AI 未来的期许。如需了解完整研究方法与局限性，请参阅[关于本研究](https://institute.anthropic.com/your-thoughts-on-ai/about/)。

我们赋予每位参与者自主决定是否公开访谈的权利。对话开始前，我们详细说明了公开流程，包括提醒读者有可能从分享内容中识别出其身份，并列举了应当略去的敏感信息示例。访谈结束后，参与者会通读整段对话记录，再决定是否公开。关于知情同意流程的更多细节，请参阅[本研究公告文章](https://www.anthropic.com/research/your-thoughts-on-ai)及我们的[隐私说明页面](https://privacy.claude.com/en/articles/17232486-anthropic-interviewer-sessions-completed-after-september-29-2026)。

## [01](https://institute.anthropic.com/your-thoughts-on-ai/analysis/#anthropic) 放眼全球，人们对 Anthropic 最大的诉求是更安全的 AI；但在低收入国家，首要诉求是更好的可及性

我们询问受访者希望从 Anthropic 得到什么，包括认为我们应当做出哪些改变。收到的回答主要归为两大类：**更安全地开发 AI**，或**提升 AI 的可及性（access）**。在北美、欧洲、东亚和大洋洲，“更安全的 AI”占据主导；而在非洲、拉丁美洲、中东以及中亚、南亚和东南亚，更多人呼吁通过降低价格、增加不同功能或提高使用额度来改善可及性。

*人们最希望 Anthropic 做什么*
*[图 1](https://institute.anthropic.com/your-thoughts-on-ai/analysis/#anthropic-figure)：各地区按受访者更常呼吁“更安全的 AI”还是“更易获取的 AI”着色。“安全”涵盖更审慎地开发 AI（例如放慢速度、坚守 Anthropic 价值观、提高透明度、阻断滥用及保护隐私）；“可及性”指让更多人用得起、用得上 AI（如降价或扩充功能）。由于受访者常同时提及多项，百分比之和不等于 100%。东欧呈较浅色调，因为当地呼吁安全与呼吁可及性的比例相差不到 2 个百分点。*

**更安全地开发 AI。** 一个国家越富裕，呼吁更安全 AI 的比例就越高（[r = 0.886](https://institute.anthropic.com/your-thoughts-on-ai/analysis/#safety-gdp-figure)）；国家越不富裕，认为 AI 太贵的比例就越高（[r = −0.894](https://institute.anthropic.com/your-thoughts-on-ai/analysis/#too-expensive-figure)）。在高收入国家，最普遍的安全担忧是 AI 正在失控、跑在人类掌控能力的前面；约有 6% 的高收入国家受访者明确呼吁放慢或暂停 AI 研发。

> “值得退后一步、稍微慢一点……我希望我们不要为了把世界照得更亮，反而把世界点着了。” — *受访者（西班牙）*

另一些人则担心 AI 会被滥用（最常提及用于战争），或者对那些在他们看来“利益至上”的公司心存不信任。在低收入国家，呼吁更安全 AI 的人数比例较低，但一旦提及安全，他们最首要的担忧完全相同：AI 超出人类控制。

*高 GDP 国家的民众更有可能呼吁更安全的 AI*
*[图 2](https://institute.anthropic.com/your-thoughts-on-ai/analysis/#safety-gdp-figure)：各国向 Anthropic 呼吁更安全 AI 的受访者占比与劳动年龄人口人均 GDP 的关系。气泡代表至少有 15 人给出该回答的国家，气泡大小与该国访谈样本数成正比。*

**提升 AI 的可及性。** 在低收入国家，人们更有可能直言 AI 太昂贵，有些人甚至要在 AI 订阅费与吃饭或房租之间反复权衡。[喀麦隆的一位教师](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-9vl7o7ba)说：

> “……一个月的套餐费就要花掉我四分之一的工资，真的很难负担得起。” — *受访者（喀麦隆）*

还有些受访者已经高度依赖 AI 维持生计。[乌干达一位从事数据工作的受访者](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-z2ty4v9q)表示，AI 帮自己省下了大量时间，使其得以再打一份工；要是没有这份额外收入，就根本负担不起全家人的温饱和孩子的学费。

不出所料，在高收入地区，抱怨价格的人少得多。受访者更常谈论希望 AI 新增的功能，或是抱怨使用额度（usage credits）耗尽得太快。也有人分享了 AI 犯错导致自己丢掉工作的惨痛经历：[美国一位受访者](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-s3t9jedh)在担任专家证人时使用了 AI，结果 AI 在研究简报中生成了错误脚注并引用了网络论坛，被对方律师抓个正着，最终导致这位受访者被移出该案件。

*低 GDP 国家的民众更有可能表示 AI 太贵*
*[图 3](https://institute.anthropic.com/your-thoughts-on-ai/analysis/#too-expensive-figure)：各国主要因费用过高而希望提升可及性的受访者占比与劳动年龄人口人均 GDP 的关系。气泡显示至少有 15 人给出该回答的国家。*

**把握 AI 发展的节奏。** 支持放慢或暂停 AI 研发的声音在北美、西欧和大洋洲更为常见，而[支持加速发展的声音](https://institute.anthropic.com/your-thoughts-on-ai/analysis/#pace-figure)则在中亚和东亚更为普遍。赞成加速的人往往会指出自己或所在国家已经面临的现实压力。例如，日本受访者希望 AI 接管工作或缓解劳动力短缺的比例大约是美国的两倍。[一位日本上班族](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-1xnwt2xh)坦言，想把生活中尽可能多的事情交给 AI，并希望这项技术“赶紧把劳动从人类手里接过去”。[韩国的一位程序员](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-b3iqjxl0)认为大规模失业不可避免，并表示国家越早跨过这个阶段，就能越早建立起某种形式的全民基本收入。还有人在权衡 AI 风险与科学回报后表达了如下看法：

> “……AI 毁灭人类确实是一种可能的情景，但那只是概率问题。而如果你让 AI 慢下来，科学进步也会随之放慢，这意味着本可以被挽救的生命将无法获救。那不是概率问题；只要你慢下来，这就是必然发生的结局……” — *受访者（日本）*

在北美、西欧和大洋洲，大多数呼吁放慢脚步的人同样承认 AI 的益处，但对当前的开发方式忧心忡忡。“我简直不敢相信这话会从我嘴里说出来，”[一位 98% 代码都由 AI 编写的创业公司创始人](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-plm97tli)说，“慢一点吧。”

*东亚民众偏向加速发展 AI；北美、西欧与大洋洲民众偏向放慢脚步*

| 地区 | 希望放慢或暂停 AI | 希望加速发展 AI |
| :--- | :---: | :---: |
| 东亚（East Asia） | 2.3% | 8.0% |
| 中亚与高加索（Central Asia and the Caucasus） | 2.5% | 4.8% |
| 中东（Middle East） | 3.0% | 4.3% |
| 东南亚（Southeast Asia） | 2.3% | 3.5% |
| 拉丁美洲与加勒比（Latin America and the Caribbean） | 2.0% | 2.7% |
| 北非（North Africa） | 2.9% | 3.5% |
| 撒哈拉以南非洲（Sub-Saharan Africa） | 2.2% | 2.4% |
| 南亚（South Asia） | 3.2% | 3.0% |
| 东欧（Eastern Europe） | 4.5% | 4.2% |
| 北美（North America） | 5.9% | 4.0% |
| 西欧（Western Europe） | 5.3% | 3.2% |
| 大洋洲（Oceania） | 6.8% | 3.3% |

*[图 4](https://institute.anthropic.com/your-thoughts-on-ai/analysis/#pace-figure)：各地区提及希望加速与希望放慢 AI 研发的受访者占比对比。*

**人们的共识远大于分歧。** 尽管全球各地的优先级各不相同，但讨论依然聚焦在许多共同议题上。在全部 12 个地区中，“更安全的 AI”均位列前三诉求；而在安全议题内部，“AI 跑在人类控制之前”在每一个地区都是排名第一或第二的担忧理由。与此同时，每个地区也至少有五分之一的人呼吁通过更多功能、更低价格或更高额度来改善可及性。即便在富裕国家，也有人为价格发愁。[德国的一位受访者](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-uoio5uez)表示，生活成本越来越高，如今已经演变成了“在买食物还是买 AI 之间二选一”。

许多人同时表达了对 AI 安全与普惠可及性的双重关切：

> “坚守你们的原则。继续把安全放在心上。同时努力降低成本，让这项技术人人可用，不要让智能被锁在许多人跨不过去的金钱高墙之后。” — *受访者（美国）*

## [02](https://institute.anthropic.com/your-thoughts-on-ai/analysis/#helped) 谈到 AI 对自身生活的经济影响，人们大多持正面看法；但一谈到身边人，则几乎压倒性地转为负面

许多受访者告诉我们，AI 对他们的经济境况产生了实质性影响。最常见的例子包括用 AI 打造出一款产品、完成了原本需要花钱请人代劳的工作，或者借助 AI 成功找到一份工作。总体而言，四分之三的亲身经历都在讲述 AI 改善了经济结果。

> “Claude 全程辅导我走完了求职面试流程，甚至帮我准备了录用谈薪；我把最终多谈下将近 1 万美元年薪的功劳，很大程度上归功于它的建议和指导。” — *受访者（美国）*

但另一些人则讲述了 AI 如何让自己的经济处境雪上加霜：随着越来越多人用上 AI，他们失去了客户；雇主用 AI 替代员工，令他们在就业市场上举步维艰；还有人因为 AI 工具的失误付出了高昂代价。

> “……我靠帮人做网站谋生，现在越来越多认识的人会说：‘这种网站你用 AI 随手就能做出来吧？别收钱了，免费帮我弄一个吧。’现在向客户收费变得越来越难了。” — *受访者（日本）*

*从体力与服务业起步的劳动者最常表示 AI 助其向上跃迁，而创意从业者更常表示 AI 令其受挫*
*[图 5](https://institute.anthropic.com/your-thoughts-on-ai/analysis/#mobility)：我们分析了 10,585 条 AI 影响受访者经济状况的亲历故事，并按受访者初始职业分组。绿色柱条代表该职业中正面经济影响故事多于负面，紫色柱条代表相反。例如在管理、商业与办公室职员群体中，75% 的故事描述了获益，25% 描述了受损，净差值为 +50 个百分点。*

**按职业维度看。** 最初从事技工及其他体力或服务业岗位的劳动者，报告因 AI 实现阶层向上流动的比例最高。他们讲述了如何借助 AI 跨行进入软件开发、白领办公或远程工作领域。[阿根廷的一位卡车司机](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-3r29xv34)分享道，尽管自己“对计算机一窍不通”，却已经开始用 AI 为小微企业开发库存管理软件。

企业主群体同样分享了大量正向收益案例，教育、医疗、法律和科研等需要高等教育的领域亦是如此。但艺术与创意领域从业者更有可能表示 AI 在经济上打击了自己。值得注意的是，软件工程师群体在 AI 带来的向上流动与向下受挫两端的比例都很高，整体上几乎呈五五开分化。[日本的一位开发者](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-5v9h5tev)一语道破了这种张力：

> “我的报酬上涨了，但我身边的初级工程师都消失了。” — *受访者（日本）*

这位开发者的故事同时折射出另一条规律：尽管人们对 AI 给**自己**生活带来的经济影响总体偏乐观，但当他们谈及 AI 对**身边人**的经济影响时，超过 80% 的描述都是负面的（[注 2](https://institute.anthropic.com/your-thoughts-on-ai/analysis/#note-2)）。

*人们报告 AI 在经济上帮到了自己，却伤害了身边的人*

| 评价对象 | AI 造成了伤害 | AI 带来了帮助 |
| :--- | :---: | :---: |
| AI 对受访者**自身**的经济影响 | 24% | 76% |
| AI 对**身边人**的经济影响 | 82% | 18% |

*[图 6](https://institute.anthropic.com/your-thoughts-on-ai/analysis/#economic-effects-figure)：在 22,285 条关于 AI 对受访者自身经济状况影响的案例，以及 9,062 条关于 AI 对身边人经济状况影响的案例中，正面与负面效应的占比对比。*

**按任务维度看。** 我们还请受访者分别回忆一次“AI 让事情变得更好”和一次“AI 让事情变得更糟”的经历。正面益处高度集中在生产力提升上——尤其是编写软件、学习研究和写作。举个例子，[德国的一位养蜂人](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-zyfbcyxi)用 AI 搭建了一套每天三次自动给蜂箱称重的系统，让他和同行养蜂人能随时判断蜂群是否缺粮。

*人们对 AI 的使用感受高度取决于具体任务*
*[图 7](https://institute.anthropic.com/your-thoughts-on-ai/analysis/#strips)：访谈中讨论的八大任务类别及其细分任务，按提及中正面体验的百分比绘制。若语境表明 AI 让事情变得更好则计为正面，反之计为负面；虚线代表所展示全部提及的平均值（76%）。*

人们对 AI 的好恶，强烈取决于具体拿它干什么活。外界很容易把 AI 笼统归为“擅长某类工作”或“不擅长某类工作”，但人们的真实体验要参差尖锐得多。尽管在这八大任务类别中总体正面体验达到 76%，但在每个大类内部，不同子任务的情绪落差极大。

以软件开发为例，大家对前端开发和桌面应用构建大多赞不绝口，但在提及**代码审查（code review）**时，有三分之二的反馈是负面的。[法国的一位主程开发者](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-7tu39n32)形容，看着产品在 AI 助力下拔地而起就像读一本爱不释手的好书；但与此同时，他每天要做的代码审查从大约 1 次暴增到多达 10 次，“一种认知疲劳”已然袭来。

我们还考察了“情感支持与陪伴”这一大类，其中涵盖用 AI 进行自我反思（90% 正面）以及讨论政治和社会议题（40% 正面）等场景。[日本的一位受访者](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-aruwcyvt)很欣赏当自己对新闻发表带有偏见的观点时，AI 会温和地促使自己停下来反思；但也觉得一旦话题触及政治正确，AI 就会直接反驳，而根本不去尝试理解自己想表达的真正含义。

**按使用者身份看。** 究竟是谁在使用 AI，也会显著左右评价。受访者往往对自己使用 AI 抱有更积极的看法，而对别人使用 AI 挑剔得多。几乎所有关于“AI 改善生活”的故事都是受访者自己的亲身经历；但当人们讲述“AI 把事情弄糟”的经历时，有 24% 的案例讲的是别人使用 AI 或泛指 AI 整体——这一比例是正面案例中同类占比的整整 6 倍（[注 3](https://institute.anthropic.com/your-thoughts-on-ai/analysis/#note-3)）。[巴西的一位医生](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-9pbt8wto)分享道：

> “我给出的诊断结论和 AI 给的不一样，结果病人拒绝接受我的诊断。AI 那个明明是错的，但病人依然相信 AI。” — *受访者（巴西）*

*分享负面经历时，人们谈论他人使用 AI 或泛指 AI 的概率是分享正面经历时的 6 倍*

| 经历性质 | 谈论自己使用 AI | 谈论他人使用 AI 或泛指 AI |
| :--- | :---: | :---: |
| AI 让事情变得更好 | 96% | 4% |
| AI 让事情变得更糟 | 76% | 24% |

*[图 8](https://institute.anthropic.com/your-thoughts-on-ai/analysis/#own-use-figure)：在 394,655 条“AI 让事情变得更好”与 338,388 条“AI 让事情变得更糟”的案例中，涉及受访者自身使用对比涉及他人使用或泛指 AI 的占比。*

## [03](https://institute.anthropic.com/your-thoughts-on-ai/analysis/#protect) 人们最想保护、不愿让 AI 改变的领域是工作、友谊与艺术

我们询问受访者最不希望 AI 改变什么。在非洲、拉丁美洲、大洋洲、中东以及亚洲大部分地区，最常见的答案是**工作与就业**；在北美和西欧，人们最频繁提到的是**友谊与社交生活**；而在东亚和东欧，排名第一的是**艺术**。

*人们不愿让 AI 改变的事物存在明显地域差异*
*[图 9](https://institute.anthropic.com/your-thoughts-on-ai/analysis/#keep_what-figure)：各地区按当地最常见的回答着色，列表展示了占比最高的各项回答。*

**工作与就业。** 最普遍的恐惧是 AI 会抢走饭碗。[约旦的一位文字工作者](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-8bfubwv5)说，他们团队刚刚被要求去训练一个 AI 模型，让它来接替他们平时自己做的工作。还有些人害怕失去让工作本身充满意义的核心体验——例如[西班牙的一位程序员](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-uihyyp8q)表示，自己当初入行是因为热爱写代码，但如今在工作中已经一行代码都不用自己写了。[印度尼西亚的一位政策分析师](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-oq0csjq6)甚至希望 AI 连工作里令人疲惫的部分也一并留给人类：

> “……我希望 AI 不要改变工作带来的那种温暖感觉、完成工作时的喜悦感，以及工作后的那份疲惫——因为正是那种疲惫感，让我们成其为人。” — *受访者（印度尼西亚）*

**友谊与社交生活。** 最大的担忧在于人们开始转向 AI 倾诉，而不再彼此靠近。[几内亚的一位受访者](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-gq27uioq)有时会彻夜与 AI 聊天，他说妻子抱怨 AI 已经成了“她的共夫姐妹（co-wife）”。[西班牙的一位受访者](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-4meg7dtn)描述自己问 AI 该怎么回复男朋友，而男朋友也在干同样的事，“到头来其实是两个 AI 在谈恋爱。”[阿根廷的一位受访者](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-fd2ag68y)说：

> “我把妈妈发来的想法丢给 AI，它给了我一段发回去的回复。如果我连自己的妈妈都无法亲自回复，那生而为人还有什么意义？” — *受访者（阿根廷）*

也有人提到，AI 已经让现实中的人际关系变得紧绷。[美国的一位平面设计师](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-kcjpxctb)身边朋友大多是艺术家或艺术支持者，因为跟 AI 聊天机器人玩角色扮演而被朋友当面指责：“你正在用的，恰恰就是让你丢掉自由职业生计的东西。”

但对另一些人而言，AI 反而减轻了亲密关系的压力，或在无人可依时提供了慰藉。[日本的一位受访者](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-rbnrbgb0)说，过去两个人都状态低迷时，向伴侣寻求安慰常常演变成争吵；如今他把沉重的情绪先倾诉给 AI，并表示这种改变似乎也帮伴侣松了一口气。

**艺术。** 希望守护艺术的人主张，艺术必须源于并根植于人类的生命体验。[一位受访者](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-hqrvdsvv)说，表演者就该有一点点走音、稍微慢半拍，因为“让艺术成其为艺术的，正是它身上的人性”。另一些人担忧艺术与文化会走向同质化，最终一切看起来、听起来都千篇一律。还有人的恐惧直接关乎生计——艺术家将再也无法靠创作养活自己。[波兰一位毕生苦学插画的受访者](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-8ixm5k6l)形容，AI 拿着自己偶像们的作品训练出来，反手就让插画师们失去了所有客户。也有不少人指出，表面上 AI 让艺术变得更“平权、易得”，但 AI 艺术终究缺乏不可或缺的人味：

> “……没错，我承认 AI 让很多事变得更容易触及，但我绝不认为 AI 创造的任何东西，能比得上源自人类挣扎的作品那样动人。正因如此，我认为 AI 不应彻底取代人类的创造力。” — *受访者（韩国）*

**过度依赖（Overreliance）。** 尽管我们在访谈问题中并未直接提及这一话题，仍有大量受访者主动表达了对“过度依赖 AI”的忧虑，而且其中大多数人已经亲眼看到这种现象发生在自己或身边人身上。许多人害怕失去独立思考的能力，也有人担忧与他人的真实联结受损。[德国的一位家长](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-0tdv0h0k)某晚实在太累，给儿子读了一个 AI 写的睡前故事；结果孩子此后总央求对着手机听故事，这位家长最终决定再也不让 AI 替自己讲睡前故事了。[美国的一位受访者](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-8d9uswqi)告诉我们：

> “……有一次我处理一件极其基础的体力小事，居然下意识伸手去问 AI 最好的做法是什么。就在它生成回复的功夫，我自己试了 5 秒钟就搞明白了。看到自己如此本能地去求助 AI，真的有点让人发毛……” — *受访者（美国）*

*绝大多数提及过度依赖的人，都已在自己或他人身上亲历其境*
*[图 10](https://institute.anthropic.com/your-thoughts-on-ai/analysis/#overreliance)：在主动提及过度依赖 AI 的 215,038 名受访者中，各类经历人群的占比分布。*

部分日本和韩国受访者描述了“丢失自己语言”的感受。[日本一位让 AI 代写全部消息回复的受访者](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-ib9kzfkg)说：“真正的我，最近已经很久没有在这个世界上出现过了。”[韩国的一位受访者](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-d0sm88qp)则深深自责，因为自己竟然去问 AI 该如何回复一则亲友离世的讣告。[另一位日本受访者](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-7ql112mb)说：

> “我已经停止思考了。起初在交给 AI 之前，我还会多走一步，自己先想一想、列好要点；但最近连这点思考都懒得动了，张口就问。感觉自己就像个动不动喊着‘去问妈妈吧’的小学生。” — *受访者（日本）*

**人们刻意避免用 AI 做什么。** 我们还询问受访者，是否存在决定绝不用 AI 处理、或者用了却心里发毛的事情。最常见的禁忌是**拒绝向 AI 透露个人隐私信息**，且回避的具体内容因地域而异：在南亚，人们更常避免上传自己和家人的照片；在日本和韩国，更常避免透露工作细节；而在欧洲、北美和大洋洲，人们最避讳分享个人健康隐私。

人们避用 AI 或心存不安的两大主因，是对“数据最终会流向何方”的担忧，以及对“AI 输出结果是否足够靠谱”的怀疑。[印度的一位受访者](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-09wpc62r)透露，为了不把个人信息交给 AI，自己会把现实抉择改编成一个虚构故事，再问 AI“故事里的角色该怎么做”。还有人提到，有些事必须由人类亲力亲为、自己想保住原本的技能、AI 会编造错误事实，或者担心做出来的成果不再真正属于自己。

## [04](https://institute.anthropic.com/your-thoughts-on-ai/analysis/#future) 教育、工作与政府位居人们最希望 AI 重塑的领域榜首

当被问及最希望 AI 帮助改变什么时，非洲、南亚、拉丁美洲、中东、中亚与高加索以及东欧的受访者最寄望 AI 赋能**教育与学习**；西欧受访者最希望 AI 改造**政府与政治**；北美、大洋洲以及东亚和东南亚受访者则最希望 AI 改变**工作与经济**。由于我们的提问中将工作、学校、医疗和政府列为了示例，这大概率引导了部分回答方向，因此**不同地区之间的差异对比**比总榜单排名更具洞察价值。

*人们寄望 AI 助力改变教育、工作与政府*
*[图 11](https://institute.anthropic.com/your-thoughts-on-ai/analysis/#change-figure)：各地区按当地最常见的回答着色，列表展示最常被提及的领域占比。因受访者常同时提及多项，百分比总和超过 100%。*

**教育与学习。** 在教育领域，许多人的诉求彼此针锋相对——一部分人希望学生脱离 AI 独立思考，另一部分人则希望 AI 为学生提供更加个性化的因材施教。

许多强调独立思考的人主张限制甚至禁止 AI 进入校园。[喀麦隆的一位护士](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-bcc7lk41)甚至提议打造一款“每天下午 5 点之后才开放的 AI”，好让每个人白天都能靠自己的大脑思考。

> “……对我来说，AI 就像一件电动工具。如果你已经掌握了第一性原理，它非常棒；但我认为孩子们应该先把基本原理学扎实，再去依赖 AI……” — *受访者（加拿大）*

而期待个性化教学的人中，不少人已经在向 AI 学习了。[日本一位早年错过大量正规教育的受访者](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-sdmej3uu)说，AI 能够精准匹配他的理解水平，耐心讲解日语汉字、英语和历史知识。

但对于已经进入课堂的 AI，**学生与教师的看法南辕北辙**。[大多数学生的讲述都在强调 AI 帮到了自己](https://institute.anthropic.com/your-thoughts-on-ai/analysis/#classroom-figure)，例如帮他们更好理解学科知识或完成课业；而绝大多数教师认为 AI 正在伤害学生，通常表现为助长作弊或削弱思考能力。多位教师指出，AI 给了学生一种“我已经学懂了”的虚假幻觉。例如，[美国的一位教师](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-whiadhxw)说，学生交上来的作业堪称完美，却在考场惨遭挂科时满脸震惊，因为他们“真心以为光看一遍 AI 写的讲解，自己就已经掌握了知识”。[伊拉克的一位英语教师](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-chmltedg)表示，让学生把写作全权交给 AI 会令他们几乎学不到任何东西，这比单纯作弊更令人忧心：“学生以为自己在进步，老师看到了更漂亮的作业，所有人都很开心——直到工具离开的那一天。”[厄瓜多尔的一位教师](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-mihgg5gh)让学生画一张散热器结构图，结果学生直接交上来一段教 AI 怎么画散热器的提示词。

有趣的是，学生评价同学时比评价自己严苛得多，许多人直言同学把整份作业直接甩给 AI。而教育工作者对自己使用 AI 却往往颇为认可，分享了自己如何借助 AI 为学生开发新教学工具、设计个性化课程方案。

*学生、家长与教师对 AI 在学习中的作用看法迥异*

| 评价视角 | 认为 AI 带来了帮助的占比 |
| :--- | :---: |
| 学生评价**自己**使用 AI | 74% |
| 家长评价**孩子**使用 AI | 62% |
| 学生评价**同学**使用 AI | 34% |
| 教师评价**学生**使用 AI | 14% |

*[图 12](https://institute.anthropic.com/your-thoughts-on-ai/analysis/#classroom-figure)：按受访者身份拆分，关于学生使用 AI 的一手案例中持正面评价的比例。*

> “在我教的编程课上，学生们都用 AI 写作业，结果大约 40% 的全班同学在期末考试里考了零分。” — *受访者（日本）*

> “……AI 对我的学习帮助太大了。每当我搞不懂一个概念时，我通常会变得充满攻击性、暴躁易怒甚至口出恶言。我绝不可能这样对待课堂上的老师……但对着 AI 我可以尽情发泄，而它始终保持冷静，一步步拆解我的质疑，直到我彻底弄懂。” — *受访者（爱尔兰）*

**工作与经济。** 希望 AI 改变经济的人，最常期待的是提高工作效率、彻底消灭枯燥重复的杂活。[美国某夏令营的一位副主任](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-x7qpun2o)过去每天都要花 30 分钟打印营员邮件并按木屋分拣归档，直到 AI 接手了这项工作。也有人希望 AI 能推动财富分配走向更公平：

> “我希望 AI 能把财富从亿万富翁手里重新分配给普罗大众。在那之后，我希望它去包揽那些枯燥琐碎的活儿，比如整理笔记转录、缴账单、报税和填各种表格……” — *受访者（加拿大）*

不过对另一些人来说，AI 已经让找工作变得更加艰难。[希腊一位拥有 10 年经验的开发者](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-s3ysanvv)说，市面上已经没有留给自己的岗位了，他正在认真考虑转行去捕金枪鱼。

在非洲，“工作”同时高居“最不希望 AI 改变”和“最希望 AI 改变”两大榜单前列——它是当地民众[最想让 AI 别碰的第一名](https://institute.anthropic.com/your-thoughts-on-ai/analysis/#keep_what-figure)，同时也是[最想让 AI 改变的第二名](https://institute.anthropic.com/your-thoughts-on-ai/analysis/#change-figure)。这两种诉求未必矛盾：希望 AI 改变工作的人，大多期待它让工作更轻松、或帮人们谋生（如接管日常杂务、帮人找工作或创业）；而希望别动工作的人，核心是不想让 AI 夺走饭碗。[多哥的一位受访者](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-11si3elh)希望 AI 能为失业者发掘并推荐薪酬最高的工作机会，但不要取代劳动力本身；[摩洛哥的一位受访者](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-7m6x68q6)则希望 AI 让工作更轻松、缩短工时，同时保住大家的工作。

**政府与政治。** 在政府治理方面，排名第一的诉求是让民众与公共部门打交道变得更容易——更短的排队等待、更少的繁杂表格，以及更通俗易懂的政策法规。也有人期待更专业称职的政策制定。[德国的一位居民](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-vf0ejl34)说：

> “我希望填表之类的行政事务能变得更简单。也希望一切能更公平，让真正需要公共福利的人领得到，而不是只有那些最擅长填表的人才能领到。” — *受访者（德国）*

在拉丁美洲、撒哈拉以南非洲以及南亚和东南亚，民众更常呼吁用 AI 减少腐败与犯罪。[印度的一位受访者](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-cqacg24h)表示，明明只是官员顺手翻出来递给自己的文件，自己却不得不行贿才能拿到。[墨西哥的一位受访者](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-6fw1tl8m)说：

> “……在我生活的国家里腐败和受贿横行，但如果由 AI 来处理一切事务，就几乎不可能从它手里偷钱，也不可能贿赂它。” — *受访者（墨西哥）*

还有人提出希望由 AI 取代政客来治理国家。[波兰的一位受访者](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-qtxx30tg)期待政治交由无法被贿赂、为全人类服务的软件来运转——就像 AI 订阅服务忠实服务于每一位付费用户那样。

**科学与技术。** 在我们问卷列举的示例之外，推动科学研究进步——尤其是医学研究——是人们对 AI 最普遍的共同期盼。呼吁 AI 推进科学发展的声音在北美、大洋洲和欧洲最为集中，其中呼吁“攻克癌症”的频率高得惊人，癌症的提及次数超过任何其他疾病。另一些人则希望 AI 助力罕见病研究，因为这类疾病历来缺乏商业研发动力。[澳大利亚的一位受访者](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-36v5inhv)提到自己有朋友专门研究“孤儿病（orphan conditions）”——罕见到研发疗法无利可图的病症——期盼 AI 能伸出援手。还有人希望 AI 改变科研开展的方式：[中国台湾的一位受访者](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-pp2oi43f)希望由 AI 操作实验室仪器，因为生育率下降导致实验室人手日益短缺。而对[美国的一位受访者](https://institute.anthropic.com/your-thoughts-on-ai/explore/#read=r1-nl43uui2)来说，心愿朴素而真挚：

> “我希望人们能少一些死亡与病痛。我希望自己能学到更多。有太多东西我想知道了。” — *受访者（美国）*

## 作者与致谢

衷心感谢与我们分享思考与时间的 490,074 位受访者。他们与我们对话的总时长累计折合超过 14 年。

Kunal Handa 领导了本项目，负责研究与知情同意流程设计、数据分析、访谈公开集筹备、网站文案撰写及发布协调。Shan Carter 领导了数据可视化设计，参与撰写与分析，并为项目各环节提供支持。Kyle Turman 领导了网站视觉设计。Miranda Zhang 统筹发布协调并参与项目各项工作。Jerry Hong 与 Chelsea Larsson 设计了访谈体验与知情同意流程。Mo Julapalli、Brian Chen、Jerome Swannack 与 Devin Kuokka 搭建了项目技术基础设施。Nathan Wilmers、Carolyn Zou、Maxim Massenkoff 与 Saffron Huang 贡献了数据分析工作。Miles McCain 提供了技术方案反馈。Aisling Keenan、Ankur Rathi 与 Heather Whitney 协助设计知情同意流程并筹备访谈公开集。Adam Farina 提供了传播支持，Jake Eaton 提供了编辑支持。Jack Clark、Deep Ganguli 与 Michael Stern 全程给予了宝贵反馈、方向指导与组织支持。

我们同样感谢 Daniela Amodei、Alix Angelopulo、Nicholas Carlini、Sue Chen、Daniel Destefanis、Maria Gonzalez、Logan Graham、Stef Hairston、Sam Halle、Lindsay Harris、Rebecca Hiscott、Jane Leibrock、Olenka Malarecka、Peter McCrory、Wes Mitchell、Kim O’Rourke、Sarah Pollack、Cameron Roland、Nate Sann、David Saunders、Charles Yang、Bing Zhang 以及整个 Societal Impacts 团队的反馈与支持。

```bibtex
@techreport{handa2026thoughtsonai,
  author = {Kunal Handa and Shan Carter and Kyle Turman and Miranda Zhang and Jerry Hong and Chelsea Larsson and Mo Julapalli and Brian Chen and Jerome Swannack and Devin Kuokka and Nathan Wilmers and Carolyn Zou and Maxim Massenkoff and Saffron Huang and Miles McCain and Aisling Keenan and Ankur Rathi and Heather Whitney and Adam Farina and Jake Eaton and Jack Clark and Deep Ganguli and Michael Stern},
  title = {What Half a Million People Want from {AI}},
  institution = {Anthropic},
  month = {December},
  year = {2026},
  url = {https://institute.anthropic.com/your-thoughts-on-ai/},
}
```

## 附录

更多详情请参阅[关于本研究（About this study）](https://institute.anthropic.com/your-thoughts-on-ai/about/)，内容涵盖：

- [我们如何开展访谈](https://institute.anthropic.com/your-thoughts-on-ai/about/#how)
- [我们如何收集公开分享访谈的知情同意](https://institute.anthropic.com/your-thoughts-on-ai/about/#consent)
- [我们如何准备公开数据集](https://institute.anthropic.com/your-thoughts-on-ai/about/#dataset)
- [我们如何开展数据分析](https://institute.anthropic.com/your-thoughts-on-ai/about/#analysis)
- [公开访谈集与全量样本高度吻合](https://institute.anthropic.com/your-thoughts-on-ai/about/#match)
- [2026 年 10 月调研与 2025 年 12 月对比](https://institute.anthropic.com/your-thoughts-on-ai/about/#compared)
- [研究局限性](https://institute.anthropic.com/your-thoughts-on-ai/about/#limits)

**注释**：

1. 截至 2026 年 12 月 10 日。[↩︎](https://institute.anthropic.com/your-thoughts-on-ai/analysis/#ref-1)
2. 这种差异可能源于我们的样本人群特征，也可能因为关于他人的负面消息比正面消息更容易令人印象深刻。详情请参阅本研究的[局限性说明](https://institute.anthropic.com/your-thoughts-on-ai/about/#limits)。[↩︎](https://institute.anthropic.com/your-thoughts-on-ai/analysis/#ref-2)
3. 造成这一现象的可能原因之一是[第三人效果（third-person effect）](https://en.wikipedia.org/wiki/Third-person_effect)——人们倾向于认为媒体或技术对他人的影响大于对自己的影响，尤其是在负面影响方面。[↩︎](https://institute.anthropic.com/your-thoughts-on-ai/analysis/#ref-3)

---

## 第三部分：评论区总结内容

- **原文链接**：https://institute.anthropic.com/your-thoughts-on-ai/ （完整分析页：https://institute.anthropic.com/your-thoughts-on-ai/analysis/）
- **发布机构**：Societal Impacts, The Anthropic Institute（`@AnthropicAI`）
- **采样说明**：本文系 Anthropic Institute 独立专题研究网站发布的长篇定性研究报告，**非 X/Twitter 帖子，因此无 X 平台评论区**。作为替代洞察，本节专门汇总提炼研究语料库中 **490,074 份全球访谈**（含公开可检索的 **187,098 份完整访谈实录** 及报告精选的 **20 条跨国受访者原话**）所折射出的公众核心声音与区域分歧。
- **调研时间跨度（UTC）**：`2026-09-29` → `2026-10-07`（报告发布于 `2026-12-10`）

---

### 一、总体概览与声音结构

**一句话核心结论**：在全球 180 个国家的近 50 万份深度访谈中，公众对 AI 的态度呈现出鲜明的「双重分裂」——**经济收入分层**（高收入国家最关心安全与放慢脚步，低收入国家最关心降价与可用性）与**“自我 vs 他人”认知错位**（76% 认为 AI 改善了自己的经济境况，却有 82% 谈及身边人时认为 AI 造成了伤害；74% 的学生认为 AI 帮到了自己，却只有 14% 的教师认可 AI 帮到了学生）。

```mermaid
flowchart LR
    A["490,074 份全球深度访谈<br/>（180 国 · 187,098 份公开）"] --> B["核心诉求分化"]
    A --> C["经济与学习感受错位"]
    A --> D["底线守护与过度依赖焦虑"]
    B --> B1["高收入国: 要安全 / 降速 (r=0.886)"]
    B --> B2["低收入国: 要降价 / 普惠 (r=-0.894)"]
    C --> C1["谈自己: 76% 受益 / 74% 学生称有益"]
    C --> C2["谈他人: 82% 受损 / 14% 教师称有益"]
    D --> D1["守护: 工作 · 友谊 · 艺术"]
    D --> D2["警示: 21.5 万人自发提及过度依赖"]
```

---

### 二、代表性受访者原声归类

#### 1. 速度之争：「慢一点，别把世界点着」vs「慢下来会夺走本可挽救的生命」
- **呼吁减速（西班牙受访者）**：「值得退后一步、稍微慢一点……我希望我们不要为了把世界照得更亮，反而把世界点着了。」
- **呼吁加速（日本受访者）**：「AI 毁灭人类确实是可能情景，但那是概率问题；如果你把 AI 放慢，科学也会跟着放慢，这意味着本可以挽救的生命无法获救——那不是概率问题，只要慢下来，这就是必然。」
- **重度用户的矛盾（AI 写 98% 代码的创始人）**：「我不敢相信这话会从我嘴里说出来：慢一点吧。」

#### 2. 经济鸿沟：阶层跃迁的杠杆 vs 初级岗位消失与“白嫖焦虑”
- **向上流动（美国受访者 / 阿根廷卡车司机）**：有人靠 Claude 辅导面试与谈薪多拿到近 1 万美元年薪；阿根廷卡车司机在“对计算机一无所知”的情况下用 AI 做起了小微企业库存软件。
- **结构挤压（日本开发者）**：「我的时薪涨了，但我身边的初级工程师都消失了。」
- **创意与自由职业贬值（日本建站开发者）**：「越来越多熟人跟我说：『这种网站用 AI 随便就能做出来吧？别收钱了免费帮我弄吧。』现在收钱越来越难了。」
- **价格门槛（喀麦隆教师 / 德国受访者）**：月订阅费占到喀麦隆教师工资的四分之一；甚至在德国也有人感叹已经沦落到「在买食物还是买 AI 之间二选一」。

#### 3. 人性底线与“过度依赖”的自我警醒
- **情感外包的失落（阿根廷受访者）**：「我把妈妈发来的想法丢给 AI，它给了我一段回复发回给妈妈。如果连回复自己妈妈都要靠 AI，做人还有什么意义？」
- **思考能力退化（日本受访者 / 美国受访者）**：「我已经停止思考了……感觉自己就像小学生动不动就说『去问妈妈吧』」；美国受访者甚至在一个极简单的动手小事上本能地伸手问 AI，等它生成时自己花 5 秒就想明白了，对这种条件反射感到“有点可怕”。
- **艺术的“人味”（韩国受访者）**：「AI 确实降低了门槛，但我觉得 AI 创造的任何东西，都比不上源自人类挣扎的作品那样动人。」

#### 4. 教室里的信任裂缝与公共治理期待
- **学业假象（日本教师 / 伊拉克英语教师）**：编程课上学生用 AI 写作业，结果期末考约 40% 的人拿了零分；「学生以为自己在进步，老师看到更好的作业，人人都开心——直到工具不在的那一天。」
- **无情绪负担的私教（爱尔兰学生）**：面对不懂的概念时自己容易暴躁顶嘴，没法这样对待老师，但对着 AI 发脾气，它总能冷静拆解直到自己彻底弄懂。
- **反腐与去官僚化（德国 / 墨西哥受访者）**：发达国家民众期待 AI 简化政务填表、让真正需要福利的人而不是“最会填表的人”领到补助；拉美与南亚民众则高频呼吁用“无法被贿赂的 AI”治理腐败。

---

### 三、延伸阅读与公开数据入口

- **交互式访谈探索**：https://institute.anthropic.com/your-thoughts-on-ai/explore/
- **公开数据集下载（187,098 份访谈实录）**：https://institute.anthropic.com/your-thoughts-on-ai/download/
- **官方 PDF 报告下载**：https://institute.anthropic.com/your-thoughts-on-ai/analysis/what-half-a-million-people-want-from-ai.pdf
- **方法论与局限性说明**：https://institute.anthropic.com/your-thoughts-on-ai/about/
