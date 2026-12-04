# 如何把 AI 智能体用到出神入化（Claude、Grok Bot、Gemini 等）（概要总结 · 全文翻译 · 评论洞察）

> **英文原标题**：How to get dangerously good with AI agents (Claude, Grok Bot, Gemini etc)
> **作者**：GREG ISENBERG（[@gregisenberg](https://x.com/gregisenberg)）
> **发布时间**：2026-12-03T17:48:12.000Z
> **原文链接**：https://x.com/gregisenberg/status/2128546860163879229
> **配套本地文件**：[英文原稿](./how-to-get-dangerously-good-with-ai-agents-claude-grok-bot-gemini-etc.md) ｜ [独立评论区报告](./comments-summary.md)

![Cover](./images/cover.jpg)

---

## 第一部分：整篇文章概要总结

### 1.1 一句话定位

真正拉开普通人与顶尖 AI 使用者差距的，从来不是谁用上了更神秘的模型，而是**围绕同一个模型搭建的一套纯文本外围工程体系**——通过「任务简报（Brief）→ 持久记忆（Memory）→ 专项技能（Skills）→ 评测闭环（Evals）→ 品味与主观能动性（Taste & Agency）→ 多 Agent 并行 → 外部工具连接与定时自进化（Routines & Dreaming）」七步法，把人脑里的隐性知识彻底变成机器可读、可复用、可跨模型迁移的复利资产。

### 1.2 核心观点

1. **工具形态不重要，纯文本资产才永恒**：无论是本地文件夹模式（Claude Code、Codex、Hermes Agent、OpenClaw）还是云端常驻模式（Grok Bot），模型和客户端每隔几个月就会更迭，唯有沉淀在本地纯文本目录（`brain/`、`skills/`、`evals/`）中的记忆、技能和评测集能够穿越工具周期。
2. **「好提示词」的本质是「像带新员工一样写任务简报」**：用口述代替打字以提供高密度上下文，固定结构包含目标、背景、完成标准、避坑清单和自检方式，并强制加上一句**「动手前先问我最多 5 个不明确的问题」**——在低成本阶段把思考漏洞补齐；同时主动索要「反对意见」以对抗模型的迎合天性。
3. **记忆系统 = 扁平化纯文本文件夹 + 抗上下文腐烂（Context Rot）机制**：不需要复杂向量库，从 `AGENTS.md`、`me.md`、`voice.md`、`facts.md`、`decisions.md`、`people/`、`projects/` 起步即可。每个文件控制在一页以内，每周清理矛盾，并在单次会话变长出现「上下文腐烂」时及时生成 `handoff.md` 另起新会话。
4. **Skills 不是凭空写出来的，而是「做一遍 → 纠偏 → 固化」出来的**：选最讨厌的周常任务，和 Agent 磨合一次后让它把步骤、校验项与踩过的坑写成一页 `SKILL.md`（写清规则背后的*原因*）。`description` 必须贴近日常口语，因为 Agent 仅凭这一行判断是否触发该 Skill。
5. **Evals 是最被低估的分水岭，也是实现「无人值守自我进化」的前提**：先人工复盘 30 次历史会话找出高频失败模式，再用 20 个真实案例（含 1/3 高难度错题 + 5 个留存防过拟合测试集）配合**跨模型二元判定裁判（PASS / FAIL，拒绝 1–5 分制）**跑分。评测跑通后，可借鉴 Andrej Karpathy 的自动优化循环，锁定案例与裁判、只允许 Agent 修改 `SKILL.md`，一夜之间把通过率推向 95%。
6. **模型同质化时代，品味（Taste）与能动性（Agency）是最后壁垒**：通过不断记录「为什么否决某个方案」沉淀 `taste.md`，交由独立编辑 Agent 把关；通过持续维护「工作痛点清单」和「拒绝第一个『做不到』」锻炼主观能动性，并在 `AGENTS.md` 中明确划分「可自主决定」与「必须先问我」的权限边界。
7. **从单兵到军团与自主运转**：用 `git worktree` 或独立目录让 2–3 个 Agent 并行干活，由 Manager Agent 派单、异构模型审核、每天分两批集中验收；最后用 MCP 逐个接入邮件与日历，先从只起草不发送的「早 7:30 晨报」和「晚 11:00 夜间复盘（Dreaming）」两个定时任务起步。

### 1.3 七步法体系架构与演进闭环

```mermaid
flowchart TD
    Core["核心大模型 (Claude / Grok Bot / Gemini / Codex)"]

    subgraph P1_5["基础能力五件套 (Part 1 - Part 5)"]
        S1["1. 任务简报 Brief<br/>目标/背景/标准/避坑/先问5题"]
        S2["2. 持久记忆 brain/<br/>AGENTS.md · me · voice · facts · handoff"]
        S3["3. 专项技能 skills/<br/>一页 SKILL.md · 纠偏即迭代"]
        S4["4. 评测闭环 evals/<br/>20真实案例 · 跨模型 PASS/FAIL · 自动优化"]
        S5["5. 品味与能动性<br/>taste.md · 编辑把关 · 痛点清单"]
    end

    subgraph P6_7["规模化与自治运行 (Part 6 - Part 7)"]
        S6["6. 多 Agent 并行<br/>Manager 派单 + Worktree 隔离 + 异构模型审核"]
        S7["7. 工具连接与定时自治<br/>MCP 逐个只读接入 · 早晨简报 · 夜间 Dreaming 复盘"]
    end

    S1 --> Core
    S2 --> Core
    S3 --> Core
    S4 --> Core
    S5 --> Core
    Core --> S6
    S6 --> S7
    S7 -. "每晚自动提议更新记忆与技能<br/>次日人工审批合并" .-> S2
    S7 -. "持续沉淀新技能" .-> S3
```

| 阶段 | 核心产出文件 | 解决的核心痛点 | 关键实操动作 |
| :--- | :--- | :--- | :--- |
| **1. 任务简报** | `briefs/` | 提示词单薄、AI 瞎猜、盲目顺从 | 语音口述转结构化模板；强制先问 5 题；改 Brief 而非手改输出 |
| **2. 持久记忆** | `brain/AGENTS.md` 等 | 每次对话从零开始、长会话上下文腐烂 | 25 题采访建档；单文件 ≤ 1 页；每周查冲突；用 `handoff.md` 切会话 |
| **3. 专项技能** | `skills/*/SKILL.md` | 重复劳动、每次都要重新教一遍 | 做一次并纠偏后生成；写清规则原因；用全新空白会话验收 |
| **4. 评测体系** | `evals/*/cases/` & `grader.md` | 靠感觉调提示词、改完不知好坏 | 先人工读 30 次日志；异构模型 PASS/FAIL 打分；锁定测试集跑自动循环 |
| **5. 品味与能动性** | `taste.md` & 痛点清单 | AI 产出千篇一律、拿着好工具不知干嘛 | 五选一记否决理由；独立编辑 Agent 挑刺；每周用 Agent 修一个痛点 |
| **6. 多 Agent 并行** | `git worktree` & `briefs/today/` | 单线程效率受限、频繁切换被打断 | 2–3 个独立任务并行；强模型规划审核、快模型执行；每天分批验收 |
| **7. 工具与定时** | MCP 连接器 & `brain/proposed/` | 必须人工触发、缺乏日复一日自进化 | 从只读邮箱日历起步；所有新定时任务先跑两周草稿模式；开启夜间 Dreaming |

### 1.4 关键启示与实操避坑

- **只做一件事就先建 `brain/` 文件夹**：不必一口气搭完 7 步；只要先跑通记忆目录（甚至直接用文末「8 步一键搭建提示词」让 Agent 采访你来建），后续写 Skill 和 Eval 的难度会断崖式下降。
- **警惕「改结果不改上游」和「同模型自评」两大陷阱**：产出不满意时直接去改 Brief 或 `SKILL.md` 再重跑，而不是手动修完就走；做 Eval 时切忌让写稿的模型给自己打分，必须换另一家实验室的模型，并保留 5 个永不用于调优的留存案例防过拟合。
- **自动化前守住安全底线**：密钥和银行卡绝不进聊天框（放 Vault 或密码管理器）；发邮件、付款、删数据等不可逆操作强制设为「先问我」；新定时任务坚持先跑草稿模式，**连续 10 次完全认同其草稿后再放权自动执行**。
- **别急着狂加订阅套餐**：撞到额度上限时先自查——究竟是 Agent 在等额度，还是 Agent 在等你写清需求？若是后者，加钱买更多席位毫无意义；若是前者，优先增购**第二家实验室的套餐**（用于交叉审核），再扩容主力模型席位。

---

## 第二部分：文章中文全文翻译

# 如何把 AI 智能体用到出神入化（Claude、Grok Bot、Gemini 等）

这是一份使用 AI 智能体（AI agents）并充分榨干其潜力的事实标准指南。如果你正在创业、想要找到好工作，或者想要加薪，这可能是当下最值得掌握的技能。

如果你能坚持读完这篇文章，你使用 AI 的水平很可能会超过 99.9% 的人。

大多数人每天都在用 AI，但只发挥出了它很小一部分的能力。他们打开聊天窗口，敲进一个问题，拿到一个还算过得去的答案，然后就继续忙别的去了。

那些真正借此拉开身位的人，用的其实也是完全相同的模型；不同之处在于，他们**围绕模型搭建了一整套工作配置（setup）**：一套向它下达任务简报的方法、一套可供它随时读取的记忆系统、针对重复性工作写好的书面指令，以及一套用来检验这一切到底有没有起效的测试机制。

我觉得很奇怪的是，这套东西几乎没人讲清楚——你天天听别人说要搭记忆系统、写自己的技能（skills）、跑评测（evals），可就是没人手把手演示到底怎么做！！

所以我写了这份指南，它就是我从零起步时最希望看到的教程。全文共七个部分，每一部分都附带可以直接复制拿来用的提示词和文件模板。

![Figure 1](./images/figure-01.jpg)

每个人的起点都是中间那个完全相同的模型。模型下方的五个方框对应本指南的前五个部分，而最后两部分则教你如何把这套体系规模化地运转起来。

## 首先，选定你的智能体运行在哪里

目前有两类智能体工具（本指南对这两类工具都适用）。

第一类运行在你自己的电脑上，栖身于一个装着各种文件的文件夹里。Claude Code 和 Codex 都是这种模式，你可以自行部署的开源方案如 Hermes Agent 和 OpenClaw 也是如此。你能亲眼看到每一个文件，可以把它们全部放进 git 管理，还可以让不同的模型指向同一个文件夹。本指南里的大多数示例都是按这一类来写的。

第二类运行在云端，就算合上笔记本电脑，它们也会继续工作。Grok Bot 是眼下大家讨论最多的一款（也是我个人的最爱！！）。你可以给每个 bot 分配一个角色，它拥有自己独立的记忆；这些 bot 在云端电脑上运行，你还可以把好几个 bot 拉进同一个群聊里，让它们彼此交接工作。

如果你选择 Grok Bot 路线，本指南的各个部分也能非常顺滑地一一对应过去：我写在 `AGENTS.md` 里的规则，放进 bot 的描述（description）里；记忆文件夹就变成 bot 的记忆——但值得留意的是，每个 bot 各自保留自己的记忆，而技能（skills）是在你所有 bot 之间共享的。这意味着，关于你本人和业务的事实信息，必须分别提供给每一个需要它们的 bot，或者放进一个大家都能读取的共享文件里。定时任务在这里叫做 routine（例程）。而第六部分提到的并行协作架构，在这里就变成了一个群聊：一个 bot 负责分发调度工作，另一个 bot 的唯一职责就是检查验收。

我不建议在这个选择上耗费太久。挑一个你每天都愿意打开的工具就行；如果你是非技术背景，云端 bot 是更容易上手的起点。无论你最终选哪一种，我依然建议把你的记忆、技能和评测集都以纯文本文件的形式保留一份备份，这样等将来出现更好的工具时，你随时可以迁移过去。

## 1. 像带新员工一样给它写任务简报

所谓优秀的提示词工程（prompting），本质上大多是在写一份好简报（brief）。当有人只敲了一行字，拿到一个平庸的回复时，他们通常会怪模型不够聪明，但模型手里其实就只有那一行信息可用。

想想看，你会怎么把一个项目交给第一天入职的聪明新人？你会告诉他你要什么、为什么这件事重要、做完应该长什么样，以及哪些坑千万别踩。智能体需要的是完全一样的信息，而且每次都用固定格式写下来，效果会好得多。

> Goal: [what I want, and why it matters]（目标：[我想要什么，以及为什么这件事重要]）
> Context: [who this is for, what already exists, files to read first]（背景：[给谁看的、目前已有素材、先读哪些文件]）
> Done looks like: [the exact output, the format, the length]（完成标准：[确切的产出物、格式、篇幅长度]）
> Avoid: [mistakes I've seen before, things I don't want]（避坑清单：[我以前见过的错误、我不想要的东西]）
> Check your work: [how to test it before you show me]（自检要求：[拿给我看之前怎么自测]）
> 
> Before you start, ask me up to five questions about anything unclear.（开始之前，针对任何不清楚的地方，最多向我提五个问题。）

这份简报里的最后一行，发挥的作用比前面加起来还大。当智能体在动工前先向你提问时，它能趁着修改成本还很低的时候，把你思路里的漏洞提前揪出来。

下面看看把这份模板套进一个真实任务里是什么样子：

> Goal: Write the November investor update. Two investors are deciding on the bridge round this month, so it needs to be clear and accurate.（目标：撰写 11 月投资人月报。有两位投资人这个月要决定是否参与过桥轮融资，所以内容必须清晰且准确。）
> Context: Read brain/projects/fundraise.md and the last three updates in updates/. The numbers are in metrics/november.csv.（背景：阅读 brain/projects/fundraise.md 以及 updates/ 中最近三份月报。数据在 metrics/november.csv 中。）
> Done looks like: One email under 300 words. Numbers first, then two wins, one problem and one ask.（完成标准：一封 300 词以内的邮件。先列数据，接着是两项进展、一个问题和一项请求。）
> Avoid: Adjectives about growth. Any number that isn't in the CSV. The "exciting month" opening I rejected last time.（避坑清单：不要用形容词吹嘘增长；不要出现 CSV 里没有的任何数字；不要用我上次毙掉的“令人激动的一个月”那种开头。）
> Check your work: Every number matches the CSV. Then read it once as a skeptical investor and tell me what they'd push back on.（自检要求：核对每个数字都与 CSV 一致。然后站在一位持怀疑态度的投资人角度通读一遍，告诉我他们可能会质疑哪些点。）
> 
> Before you start, ask me up to five questions about anything unclear.（开始之前，针对任何不清楚的地方，最多向我提五个问题。）

但凡遇到大一点的任务，我还会要求它先出方案，等我批准后再正式动工。而当你很在意文风和调性时，给它看一个你非常喜欢的范例，再给一个你完全忍受不了的反例——因为范例教得比形容词快得多。

如果你不确定自己写的简报够不够清晰，不妨想象把它递给一位没有任何其他背景知识的聪明实习生。如果光靠这一页纸他们就能把活干完，那智能体也一定能做到。

等这套模板用顺手之后，我还会补充几个进阶习惯：

我会**用口述代替打字**来写简报。大多数人打字时只憋得出一句话，开口说话却能讲上两分钟，而恰恰是那两分钟里，藏着智能体原本缺失的上下文。说出来乱糟糟也没关系，你可以直接让智能体把你说的话整理进简报模板里，再发给你确认。

在「Avoid（避坑清单）」里最值得写的东西，是你**之前试过但没行通的做法**。这能省得智能体又把你上周刚否决掉的点子重新端上来。

此外，智能体默认都倾向于顺着你说，所以我会有意识地**主动要求它唱反调**。等它把方案发给你之后，问问它：如果这个项目归你负责，你会采取什么不同的做法？我漏掉了什么？它的回答往往比原方案本身更精彩。

当产出没达到预期时，人很容易忍不住手动改改结果就完事了。但我的做法是**退回去修改简报，再重跑一遍**。虽然多花了几分钟，但这份进化后的简报留了下来，下次需要时随时可用。

我还会把写过的每一份简报都存进专门的文件夹里。那些你反复拿出来重用的简报，其实就是在向你发信号——它们最适合沉淀成技能（skills），这一点我们会在第三部分详细展开。

## 2. 给它装上一套记忆系统

如果没有记忆，每一次会话都得从零开始，你会惊讶地发现，自己每天有相当大一部分时间都在反复自我介绍。记忆系统听起来好像很复杂，其实就是一个装满纯文本文件的文件夹，你的智能体在干任何活之前都会先去读一遍。

你可以从寥寥几个文件开始搭起：

> brain/
>   AGENTS.md: the rules (read these files first, never overwrite, always add the date)（规则文件：先读这些文件、永不覆盖、新增内容必加日期）
>   me.md: who I am, how I make decisions, what I care about（我是谁、我如何做决策、我在乎什么）
>   voice.md: how I write, with examples I love and examples I hate（我的写作风格，附带我喜欢和讨厌的范例）
>   facts.md: true things about me and the company that agents may say（关于我和公司的真实事实，智能体可以放心引用）
>   decisions.md: what I decided, when, and why（我做过哪些决策、何时做的、为什么这么定）
>   people/: one page per person I work with（每个合作对象单独一页）
>   projects/: one page per project (the goal, the status, what we've tried)（每个项目单独一页：目标、当前状态、已尝试过的方案）

这里面最核心的文件是 `AGENTS.md`，因为它负责告诉智能体该怎么使用其他所有文件。大多数智能体工具在每次新会话启动时，都会自动寻找类似的文件。Claude Code 把它叫做 `CLAUDE.md`，而很多其他工具用 `AGENTS.md`，所以先确认一下你用的工具认哪个文件名。

> Before any task, read me.md, voice.md and facts.md.
> If the task names a person or a project, read their page too.
> Never delete anything in this folder. Add new facts with today's date.
> If two files disagree, tell me and ask which one is right.
> If you're unsure whether something is true, ask me instead of guessing.
>
> （中文参考：开始任何任务前，先阅读 `me.md`、`voice.md` 和 `facts.md`。如果任务中提到了某个人或某个项目，也去读对应的页面。绝对不要删除此文件夹中的任何内容；新增事实时附上今天的日期。如果两个文件之间存在冲突，告诉我并询问哪份为准。如果你不确定某件事是否属实，直接问我，不要瞎猜。）

我会把这个文件夹用 git 管理起来，这样每一次变动都有历史记录可查；如果你习惯像看笔记一样翻阅，也可以用 Obsidian 打开它。

往里面填充内容最快的方法还是「说」。花二十分钟大声回答关于你本人和业务的问题，然后让智能体把你说的话分门别类整理到对应的文件里。

如果你不知道从何说起，干脆让智能体来主导这场对话：

> Interview me so you can fill in me.md, voice.md and facts.md.
> Ask one question at a time and wait for my answer.
> Start with what the business does and who it's for, then how I make decisions, then what I never want said about us.
> Stop after 25 questions and write the files.
>
> （中文参考：采访我，以便你填充 `me.md`、`voice.md` 和 `facts.md`。每次只问一个问题，等我回答后再问下一个。先从公司做什么业务、服务谁开始，再问我如何做决策，然后问我绝对不想别人怎么评价我们。问满 25 个问题后停止，并把内容写入相应文件。）

你手头其实还积攒着好几年现成的资料，它们早就把你描述得清清楚楚。我会把智能体指向我的「已发送邮件」，让它据此写出 `voice.md`，并直接摘录真实句子作为范例。通话逐字稿、旧商业提案和发过的帖子，全都可以照此办理。

建好之后，这个文件夹必须不断生长，否则很快就会过时。因此我会在每次任务收尾时都附带同一句指令：

> Before you finish, update the brain. What did you learn about me, this project or this person that you'd want to know next time? Add it to the right file with today's date. If something in there is now wrong, fix it and say what changed.
>
> （中文参考：结束前，更新一下 `brain`。这次任务中，你学到了哪些关于我、这个项目或这个人的新信息，是你下次希望记住的？请附带今天的日期写进对应文件。如果里面有哪条信息现在已经不对了，修正它并告诉我改了什么。）

当你发现自己不再需要一遍遍重复解释同一件事时，你就知道它开始起作用了。如果哪天你不得不把同一件事对智能体讲上两遍，那就说明你的文件夹里漏记了点东西。

有两个习惯能让这套记忆文件夹长期保持健康。第一是**把每个文件的篇幅控制在一页左右**。智能体每次干活都要读这些文件，文件越长，里面的内容就越容易被漏看。一旦某个文件超过一页，我就会把它拆成两个。

第二个习惯是**每周清理一次**，因为事实总会过时，不同文件之间也难免开始自相矛盾：

> Read every file in brain/. List anything that looks out of date, anything two files disagree about, and anything that's written down twice.
> Ask me about each one before you change it.
>
> （中文参考：通读 `brain/` 下的所有文件。列出所有看起来已经过时的信息、两个文件彼此矛盾的地方，以及重复记录的内容。修改前逐一向我确认。）

我还会多建一个叫 `inbox.md` 的文件，专门用来随手记下白天冒出来的零碎念头。想到什么就对着它说进去，等到一天结束，再让智能体把新增的条目归类整理到各自对应的文件里。

除了跨会话记忆，**单次会话内部的记忆管理同样关键**。一个会话拖得越久，里面堆积的旧指令、走不通的死胡同和冗长工具输出就越多，回答质量就会越来越差。人们把这种现象称为**上下文腐烂（context rot）**。解决办法就是比你直觉上更频繁地另起新会话——而这只有在「新会话能无缝接上上次进度」的前提下才行得通：

> We're going to continue this in a new session. Write handoff.md with:
> - what we decided, and why
> - what's finished and what's left
> - the files that matter
> - what we tried that didn't work
> Keep it under one page.
>
> （中文参考：我们要在新会话里继续推进这件事。请写一份 `handoff.md`，包含：我们决定了什么及原因、已完成什么和还剩什么、涉及的关键文件、我们试过但没走通的方法。篇幅控制在一页以内。）

我的习惯是一个任务单开一个会话；一旦发现智能体开始车轱辘话来回说，或者忘掉你前面交代过的事，就立刻开新会话。如果任务中途需要查阅大量资料，我会让智能体派一个**子智能体（subagent）**去阅读调研，然后只带回一份简短报告。这样它读过的海量原文全被挡在主会话之外，流回来的只有精炼摘要。

## 3. 编写你自己的技能（Skills）

所谓技能（skill），其实就是一份用大白话写成的、针对某一项具体工作的一页纸操作说明书。只要你能把一项活给同事讲明白，你就能写出一个 skill。

不过，我不建议对着空白页面硬写。轻松得多的做法是：先和你的智能体一起把这件活干一遍，不断纠正它直到产出令你满意，然后让它把刚学到的经验自己写下来。

> Turn what we just did into a skill. Include:
> - when to use it
> - the steps, in order
> - the checks to run before calling it finished
> - every mistake I corrected you on today
> Keep it to one page and save it as skills/[name]/SKILL.md.
>
> （中文参考：把我们刚才做的事整理成一个 skill。包含：何时使用它、按顺序列出执行步骤、宣告完成前必须跑的检查项、我今天纠正过你的每一处错误。控制在一页以内，保存为 `skills/[name]/SKILL.md`。）

以写每周团队周报为例，它回传给你的东西大概会长这样：

> ---
> name: weekly-update
> description: Write the weekly team update. Use when I ask for "the weekly update" or "Friday's update".
> ---
> 1. Read projects/ for anything that changed this week.
> 2. Pull the numbers from metrics/this-week.csv. Never estimate a number, because people forward this email.
> 3. Write it in this order: numbers, wins, problems, what I need.
> 4. Keep it under 250 words and follow voice.md.
> 
> Before you finish:
> - Every number matches the CSV.
> - No sentence starts with "Excited to share".
> 
> Mistakes to avoid:
> - Nov 14: listed a deal as closed when it was only verbal. Count signed deals only.
> - Nov 21: used last week's CSV. Check the date on the file first.
>
> （中文参考：
> - 名称：`weekly-update`
> - 描述：撰写每周团队周报。当我要求写「周报」或「周五更新」时调用。
> 1. 阅读 `projects/` 查看本周变动。
> 2. 从 `metrics/this-week.csv` 提取数据。绝对不要估算任何数字，因为这封邮件会被转发。
> 3. 按以下顺序撰写：数据、进展、问题、我的需求。
> 4. 字数控制在 250 词以内，遵循 `voice.md`。
> - 结束前自检：每个数字都与 CSV 一致；不要出现以「很高兴分享（Excited to share）」开头的句子。
> - 避坑记录：11 月 14 日把仅口头确认的交易算成了成交（只统计已签约交易）；11 月 21 日用错了上周的 CSV（先检查文件日期）。）

最顶部那行 `description`（描述）最值得花心思打磨。智能体全凭这一行来判断要不要调用该技能，所以我会把平时开口安排这项工作时说的大白话原样写进去。

第一版肯定会出岔子，这完全正常。每次它做错，你纠正一次，那条纠偏就会变成文件里的新一行。跑过五六轮之后，它干起这活来就会越来越像你本人亲自动手。

最适合拿来练手的第一个 skill，就是你每周**最讨厌干的那件活**，因为你立刻就能感受到解放感。接下来，可以陆续加上你每天都要做的事，以及那些原本只有你一个人懂怎么干的活。

最好坚持让**每个 skill 只干一件事**——一个既要写周报又要发账单的 skill，往往两件事都干不好。同时，最好在每个 skill 里写明「做到什么样算完成」，好让智能体知道该在什么时候收手。

一个 skill 也可以是一个文件夹，而真正让它好用的，往往是里面附带的额外文件。三份你非常满意的成品范例，教给智能体的东西比再多写一段规则还多；模板或小脚本也可以一并塞在里面。

我还会把**规则背后的原因**一并写进步骤里。「绝对不要估算数字」是一条智能体能照着执行的死规则；而「绝对不要估算数字，因为这封邮件会被大家转发」，则能让它在遇到你没提前想到的意外情况时，依然做出靠谱的判断。

怎么检验一个 skill 算不算真正写好了？**开一个没有任何历史聊天记录的全新会话**，直接让它去干那件事。如果光靠这份 skill 文件它就能把结果做对，那就过关了；如果你发现自己还得在聊天框里补背景信息，说明那些信息本来就该写进文件里。

平时也值得多读读别人公开发布的 skills。我不建议直接照抄内容——毕竟他们的工作和你的不一样——但你可以从别人的组织和编排方式中学到非常多东西。

## 4. 用评测（Evals）检验你的智能体

这是整篇文章里最关键的一部分，也是大家最常跳过的一部分——光听「evals」这个词，就显得太技术化了。

其实，eval 就是给你的智能体出的一套考卷。你交给它一件你早已知道「优秀答案长什么样」的活，然后给它的回答打分。接着你只改动配置里的**一个变量**，重新考一次，只有分数真的涨了，你才保留这次改动。

我们大多数人都跳过了这一步，全凭感觉评价智能体。随手跑一条提示词，看着结果还行，就翻篇了。这种做法平时看似没毛病，可一旦你改动了配置，你就彻底说不清到底是改好了还是改坏了。

你完全可以在一个下午内搭出自己的第一套 eval，而且我建议围绕**单个 skill** 来建。

在写下任何一条测试用例之前，先去读读你的智能体平时到底都在干嘛。翻出它最近三十次执行这项工作的完整会话记录，包括它中间走的每一步。给每一次记上「通过（pass）」或「失败（fail）」，外加一行字说明错在哪儿了。

这是最不光鲜亮丽的一步，但所有最擅长做 eval 的高手都会告诉你，这是**最重要的一步**。看满三十次会话后，你会发现反复出现的来来去去就是那四五种错法，而这些高频错法，正是你的测试集必须盯死的目标。

先从你已经完成过的真实工作里收集大约二十个案例——比如你回过的邮件、修过的 bug，或者表现很好的帖子。每个案例都保存两样东西：原始输入，以及最终堪称优秀的成品。

每个案例可以是一个小文件夹：

> evals/weekly-update/cases/2026-10-17/
>   input.md: what I asked for, plus the files it needed（我提的要求，以及它需要的输入文件）
>   great.md: the version I ended up sending（我最终实际发出去的版本）
>   notes.md: why this one was good（为什么这一版写得好）

我会确保里面至少有三分之一是**硬骨头案例**，包括好几个智能体过去曾经搞砸过的例子。如果每个考题都很简单，次次全通过，那你什么也学不到。

接下来，你需要一套给结果打分的办法。有些检查足够简单，直接写脚本就行——比如字数、必填事实，或者代码有没有跑过单元测试。至于其他所有主观一点的维度，你可以派**第二个模型来当裁判（judge）**。

> You are grading [type of work].
> Here is the input, the output, and an example of a great answer.
> 
> Answer each question with PASS or FAIL and one sentence of reasoning:
> 1. Is every fact and number correct?
> 2. Does it follow voice.md?
> 3. Does it avoid [the failure I see most often]?
> 4. Would I send this without editing it?
> 
> Be strict. If you're unsure, it's a FAIL.
>
> （中文参考：你正在为 [某类工作] 评分。以下是输入、待评产出以及一份优秀答案范例。请对以下每个问题回答 PASS 或 FAIL，并附上一句话理由：1. 所有事实和数字都准确无误吗？2. 是否符合 `voice.md`？3. 是否避开了 [我最常看到的错误]？4. 我会不经修改直接发送这份内容吗？请严格评判，只要拿不准，一律判 FAIL。）

我会坚持用 **PASS / FAIL（通过/不通过）**，直接弃用 1 到 5 分制。一个 3 分根本告诉不了你到底该改哪儿，而且两位裁判对「什么叫 3 分」几乎不可能达成一致。三到六个是非题效果最好，而且每一题都应该直接源自你翻看历史会话时发现的真实失败模式。单次运行的得分，就是通过检查项的百分比。

我还会刻意选用一个**与干活的模型不同的模型来当裁判**，因为模型往往对自己的产出格外宽容。

在放心信任这位裁判之前，先拿你自己的判断给它校准一遍。你手动给十份结果打分，然后和裁判的打分逐项对比。凡是你们俩意见不一致的地方，就去改写评分细则（rubric），直到你们俩的结论大致吻合为止。

还有第二种打分方式，特别适合写作和设计类任务：把旧版产出和新版产出同时交给裁判，但**不告诉它哪份是新哪份是旧**，只问它哪份更好、为什么。无论是对模型还是对人来说，二选一都比给单个作品打分容易得多。

案例和裁判就位后，一条提示词就能把整套评测跑起来：

> Run the [name] skill on every case in evals/[name]/cases.
> Grade each result with evals/[name]/grader.md, using a different model.
> Write a table of scores to evals/[name]/results/[today].md.
> List the three worst cases and explain why each one failed.
> Then suggest one change to the skill that would fix the most failures.
>
> （中文参考：对 `evals/[name]/cases` 中的每一个案例运行 `[name]` 技能。换一个不同的模型，按照 `evals/[name]/grader.md` 给每个结果打分。把得分表写入 `evals/[name]/results/[today].md`。列出表现最差的三个案例并解释各自失败的原因。最后针对该技能提出一项能修复最多失败案例的改动建议。）

从这里开始，迭代节奏就变得极其简单：在 skill 里只改一处，重跑评测，分数涨了就保留。今后在真实工作中每当智能体又犯了新错，你就把那个真实案例加进案例库，保证下次能抓出来。等整套流程跑顺了，你甚至可以把它设为每晚定时自动运行。

还有几个细节，能让你的评测分数更可信。由于智能体每次给出的答案并不完全相同，我会把**每个案例连跑三次**，观察结果的波动区间（spread）。如果一个 skill 这一次过了、下一次挂了，光看平均分会把这种不稳定性彻底掩盖掉。

我还会把**成本和耗时**记在每次分数的旁边。一项只让分数微涨一点、账单却翻倍的改动，很可能不值得留。

另外，我会单独留出**五个案例**，调优期间绝不去偷看它们。每隔几周拿出来跑一次，用来验证你的 skill 是真的把这项工作做得更好了，而不是只学会了死背那二十道例题。

这套测试同样非常擅长告诉你**该删掉什么**。配置用久了总会越堆越臃肿，比如几个月前某人顺手加的第二轮复查步骤，或者一份越写越长的规则文件。只要把那个步骤开着跑一次 eval、关掉再跑一次，你很快就能看出来它到底配不配留在这里。

等到有新模型发布时，你也可以把这套测试重跑一遍，亲眼看看它在你自己的真实业务上到底是不是更强。

一旦你完全信任这套评测，就可以把**整个迭代循环都直接交给智能体自己去跑**。正是这一步彻底改变了工作的体感——就算你不在电脑前，你的 skill 也在持续变得更强。这种模式在 Andrej Karpathy 用它让智能体自动改进模型训练代码之后火遍全网，而拿它来优化一份 skill 文件同样好使。

这套设计是刻意收窄边界的：智能体只允许修改一个文件（也就是这份 skill）；它只盯着一个数字去优化（也就是通过率）。它每次只做一个小改动，跑一次评测，分数涨了就提交保留，没涨就立刻回滚撤销。

![Figure 2](./images/figure-02.jpg)

智能体不需要你在旁守着，自己沿着这个闭环一轮轮打转，而它唯一被允许修改的东西就是这份 skill。

> Your job is to improve skills/weekly-update/SKILL.md.
> That is the only file you may edit. Never touch the cases or the grader.
> 
> Repeat this up to 20 times:
> 1. Run the eval and record the pass rate.
> 2. Read the failures and pick the most common one.
> 3. Make one small change to the skill that should fix it.
> 4. Run the eval again. If the pass rate went up, commit the change. If it didn't, undo it.
> 5. Add a line to evals/weekly-update/log.md saying what you tried and what happened.
> 
> Stop early if the pass rate reaches 95 percent. Then run the five held-back cases once and report the result.
>
> （中文参考：你的任务是改进 `skills/weekly-update/SKILL.md`。这是你唯一允许编辑的文件，绝对不要触碰测试案例或裁判细则。最多重复以下流程 20 次：1. 运行评测并记录通过率；2. 阅读失败记录，挑出最常见的一种失败；3. 对 skill 做一个小改动来修复它；4. 重新运行评测，如果通过率上升就提交改动，否则撤销回滚；5. 在 `evals/weekly-update/log.md` 追加一行，记录你试了什么以及结果如何。如果通过率达到 95% 就提前停止，然后把留存的 5 个隐藏案例跑一遍并汇报结果。）

我通常在下班离开前启动这个循环，第二天早上来读日志。提示词里的两条铁律保证了它不会作弊：如果允许智能体改案例或改裁判，它可能会去把考题改简单而不是把技能改强，所以这两块必须锁死；而末尾那 5 个留存案例，则会老老实实告诉你，skill 究竟是真变强了，还是只背会了你的例题。

## 5. 打磨你的品味（Taste）与主观能动性（Agency）

当每个人都能用上同一批顶尖模型时，大量产出开始变得千篇一律。真正还能把人区分开来的，归根结底就两件事：你能不能分辨出什么是杰作、什么是平庸之作（品味），以及你决定去攻克哪些问题（主观能动性）。

其中「品味」更容易刻意训练，因为它是可以白纸黑字写下来的。

> taste.md
>   Work I love: five examples, with one line each on why（我喜欢的作品：五个例子，每个用一句话写清原因）
>   Work I hate: five examples, with one line each on why（我讨厌的作品：五个例子，每个用一句话写清原因）
>   Always: [things I want in everything]（永远要有：[我希望每件作品都具备的特质]）
>   Never: [things I cut every time]（绝不允许：[我每次必删的东西]）
>   The bar: I'd put my name on this and send it to someone I respect（及格线：我愿意署上自己的名字，把它发给我尊敬的人）

这份文件是在一次次「说不」的过程中长大的。每当你毙掉一个方案，就顺手写一句话记下为什么，添进这个文件。一个月后，里面就会沉淀出几十条你最真实的审美判断，而你的智能体在动工前会把它们全部读一遍。

凭空抽象地描述自己的品味其实很难，所以我喜欢用**对比法**来逼出答案。让智能体针对同一件事一口气出五个版本，挑出你愿意发出去的那一版，再用一句话说清另外四个为什么落选。把这些句子统统写进文件里。

我还会单独建一个文件夹，收集那些别人做出来、让你感叹「真希望这是我做的」的作品。一张截图外加一句点评说明它好在哪里就足够了，智能体开始干活前可以把整个文件夹都读一遍。

等这份文件攒下一定历史记录后，你可以反过来问智能体，它在你身上看到了什么规律：

> Read taste.md and the last 20 things I approved or rejected.
> Tell me what my rules seem to be, including any I haven't written down.
> Show me the evidence for each one.
>
> （中文参考：阅读 `taste.md` 以及我最近批准或否决的 20 份产出。告诉我你总结出的我的审美规则是什么，包括那些我自己还没明写出来的隐性规则，并为每一条附上依据。）

你通常会惊讶地发现，里面藏着一两条连你自己都没意识到的潜规则。

我还会把这份文件交给一个专门负责审稿的**编辑智能体（reviewer agent）**，这样就不必事事全靠你一个人来守住底线：

> You are my editor. Read taste.md first.
> Review this work against it and give me a verdict: ship, fix, or start over.
> For each thing that misses the bar, quote the line and name the rule it breaks.
> Do not rewrite anything. Just tell me what's wrong.
>
> （中文参考：你是我的编辑，先阅读 `taste.md`。对照标准审阅这份作品，并给出裁决：直接发布（ship）、修改（fix），还是推倒重来（start over）。针对每一处未达标的地方，引用原句并指出它违反了哪条规则。不要帮我改写任何内容，只告诉我哪里有问题。）

相比之下，「主观能动性（Agency）」没那么容易塞进一个文件里，但完全可以通过日常习惯来练。我最推崇的第一个习惯，是持续维护一份**「工作烦心事清单」**。每当工作中遇到什么又慢、又得手动来、或者动不动就出错的环节，就随手记一行。然后每周挑出最浪费你时间的那一件，当天下午就让智能体帮你做出一个修复方案。

这份清单的分量比听起来重得多。太多人手里握着最顶级的工具，却突然不知道该拿它们干点什么；而手里攥着四十条真实痛点的人，永远不会有这种烦恼。

第二个习惯是**绝不轻易接受第一个「不行」**。当智能体告诉你某件事做不到时，在认命之前，先逼它给出另外三种绕路实现的方案。

这里还有一件事非常管用：**提前定好智能体不需要请示就能直接做的决定**。我会在 `AGENTS.md` 里列一张简短的清单，写明哪些事它可以自己拍板（比如任何容易撤销的操作），以及哪些事必须先来找我确认（比如任何花钱的、或者要对外发给客户的操作）。没有这份授权清单的智能体，往往芝麻绿豆大的事都要停下来问你，这比模型本身的局限更拖慢你的节奏。

## 6. 同时运行不止一个智能体

走到这一步，你的体系已经了解你的业务、能按你的方式干活，还能用数据证明自己正在变强。顺理成章的下一步，就是**同时跑不止一个智能体**。

第一次尝试时，我会为三件彼此不依赖的任务写好三份简报。每个智能体分得自己独立的工作空间——如果是写代码，就是各自独立的 `git worktree`；如果是其他工作，就是独立的文件夹。等到干完活，由**另一家实验室模型**驱动的审核智能体先对照你的品味文件和评测集逐一验收，最后才送到你面前。你的工作，就只是阅读那份汇总摘要，决定哪些放行、哪些打回、哪些取消。

![Figure 3](./images/figure-03.jpg)

管理者智能体分发任务，由另一家模型负责检查验收，最终送到你眼前的只有一份精炼汇总。

如果你之前没用过 `worktree`，可以把它理解成同一份代码仓库在不同分支上的独立工作副本，这样三个智能体就能同时改代码而互不踩脚：

> git worktree add ../myapp-pricing-page -b pricing-page
> git worktree add ../myapp-onboarding -b onboarding
> git worktree add ../myapp-bug-412 -b bug-412

最适合并行去跑的任务，是那些**终点清晰、背后有 eval 兜底**的活。至于那些边界模糊、极度依赖临场判断的任务，我还是会留给此刻你亲自坐镇的那个主会话。

你甚至可以把「管理其他智能体」这件事也交给一个智能体去做：

> Read brain/AGENTS.md and the three briefs in briefs/today/.
> Start one agent per brief, each in its own worktree.
> When an agent finishes, run the matching eval and the taste review.
> Send me one summary: what shipped, what failed, and what needs my decision.
> Do not ask me anything until all three are finished or stuck.
>
> （中文参考：阅读 `brain/AGENTS.md` 以及 `briefs/today/` 里的三份简报。按每份简报启动一个智能体，各自放在独立的 worktree 里。每当一个智能体完工，自动跑对应的 eval 和品味审核。最终发给我一份总摘要：哪些已通过、哪些失败、哪些需要我拍板。在全部三个任务完成或卡住之前，不要来打扰我。）

建议先从两三个智能体起步。一旦它们同时跑起来，最先捉襟见肘的其实是**你自己用来验收成果的时间**；你只能一个一个往上加，才能摸清自己的真实承载极限。

**按批次集中验收**帮了我大忙。如果每完工一个你就切过去看一眼，你一整天都别想静下心思考了。所以我让每个智能体把进度写进日志文件，自己每天只挑两个固定时段统一验收。

同时维护一个**待办简报池（backlog）**也非常有用。智能体完工的时间总是不规律，有了简报池，管理者就能无缝把下一项活派出去，不用干等着你。往池子里填料最好的时机，就是每天快下班的时候——趁着脑子里对工作还热乎着，直接语音口述一批简报存进去。

另外，你也不必每件活都动用最贵最强的模型。我的策略是：**最强的模型拿来做规划和审核，中间大量铺开执行的活交给更快、更便宜的模型。**

迟早有一天，你会发现还没到午饭时间就把用量额度打光了，然后开始纠结要不要花钱加套餐。这时候我会先问自己一个问题：**你的智能体究竟是在等额度，还是在等你？** 如果它们其实是在等你给指令，那再多买一个订阅也改变不了任何事，真正该做的是把简报写得更清楚。

如果它们真的卡在额度上了，我会先**增购第二家实验室的套餐**，这样你的审核者就能天然和干活的构建者用上不同模型。在那之后，再给承担主力工作量最多的那一家加席位。顶级套餐动辄每个月几百美元，堆上十几个账号是一笔实打实的账单，只有当你手里真有那么多写得清清楚楚、随时可派发的活时，这笔钱才花得值。

无论你最终决定给哪家付费，记住始终把你的记忆、技能和评测集以纯文本文件保存在你自己的文件夹里。最强的模型一直在轮流坐庄，唯有纯文本文件能让你随时把最新最强的那个模型，直接指向你此前积累的一切资产。

## 7. 连接你的工具，并让它定时运转

走到这里为止，你的智能体还是「你喊它才动」，而且它只知道文件夹里的那点事。最后一步，就是让它**触达你日常工作真正发生的地方，并且能够自己准点开工**。

连接外部工具时，我会**一次只接一个**，先从邮件和日历的**只读权限**开始。大多数智能体工具都已经内置了一张插件或连接器列表，其中很多基于一种叫 MCP 的标准协议，所以你几乎不需要自己写代码。每接通一个工具，先给智能体布置一个小测试任务，确认结果没问题之后再接下一个。

接着，挑一件本就该在你不在场时自动发生的活。一份「晨间简报」就是绝佳的第一个定时任务：

> Every weekday at 7:30, read my inbox and my calendar.
> Send me a briefing with:
> - the three emails that need a reply from me, with a draft for each
> - today's meetings, with one line of prep for each
> - anything from yesterday that's still open
> Draft only. Do not send anything.
>
> （中文参考：每个工作日早上 7:30，读取我的收件箱和日历。发给我一份简报，包含：最需要我回复的三封邮件并为每封写好回复草稿；今天的日程会议并为每场附上一行会前准备要点；昨天遗留至今尚未闭环的事项。仅起草，绝对不要发送任何内容。）

最稳妥的套路是：**先手工干一遍 → 存成一个 skill → 再把这个 skill 挂上定时计划**。Grok Bot 把这类定时任务叫做 routines（例程）。它甚至能看着你在浏览器里操作一遍任务，然后照着它看到的步骤自动帮你起草一份 skill——如果你不爱手写操作说明，这简直是个极好的捷径。

我要搭的第二个定时任务是**夜间复盘（nightly review）**，正是它让整套体系能够随着时间推移自动变得越来越强。每天结束时，一个智能体会通读你当天的全部会话记录，专门去翻你纠正过它的地方、你不得不吩咐两遍的事，以及你反复手工做过、完全可以沉淀成 skill 的工作。然后，它会提出修改你记忆文件和技能文件的具体方案：

> Every night at 11, read today's sessions.
> List every correction I made, anything I had to ask for twice, and any job I did more than once.
> For each one, propose an exact change to a memory file or a skill.
> Put the proposals in brain/proposed/[date].md. Do not change the real files. I'll approve them in the morning.
>
> （中文参考：每晚 11 点，通读今天的所有会话记录。列出我做过的每一处纠正、所有我不得不要求两遍的事情，以及任何我做了不止一次的重复任务。针对每一项，给出修改某个记忆文件或某个技能的具体方案。把提案放进 `brain/proposed/[date].md`，不要直接改动正式文件，我明天早上来审批。）

有人管这个机制叫做**「做梦（dreaming）」**。早上只需花几分钟浏览一下这些提案，你就再也不用靠自己的脑子记着去手动更新那堆文件了。

![Figure 4](./images/figure-04.jpg)

这个闭环每天自动运转一圈，而你在其中要做的，只是花几分钟批准或否决它提出的修改建议。

一旦智能体开始能够自主行动，有两条安全底线变得比以往任何时候都重要：**密码和银行卡号必须存放在工具的保险库（vault）或密码管理器里，绝不能发进聊天框**；此外，凡是**不可逆的操作**——比如对外发送、付款或删除——都必须在智能体指令里写死一条「先问过我再动手」的铁律。

每新上线一个定时例程，头一两周我都会让它保持在**草稿模式（draft mode）**——它把活干完备好，最后那一下发送由你亲手来按。等它连续十次交出来的草稿你都完全赞同，再放手让它独自运行。

## 捷径：直接让你的智能体帮你把这套系统搭起来

上面所有东西你都可以亲手一步步建起来，亲自动手也确实会让你理解得更透彻。但起步最快的方法，是让智能体陪着你一起把整套架子搭起来。把下面这段提示词直接粘贴进你选好的任意工具里：

> I want to set up a working system for my agents. Do it with me one step at a time, and wait for my answer before you move on.
> 
> 1. Create a folder called brain/ with AGENTS.md, me.md, voice.md, facts.md, decisions.md, taste.md and inbox.md, plus the folders people/, projects/, skills/, evals/ and briefs/.
> 2. Write AGENTS.md with these rules: read me.md, voice.md and facts.md before any task. Never delete anything. Date every new fact. Ask me before doing anything that can't be undone.
> 3. Interview me to fill in me.md, voice.md and facts.md. Ask one question at a time, 25 at most.
> 4. Ask me which weekly task I like least. Do it with me once, then save it as a skill in skills/.
> 5. Ask me for ten past examples of that task. Build an eval for it in evals/, with a folder per case and a grader made of pass or fail questions.
> 6. Run the eval once and show me the pass rate.
> 7. Ask me for five things I love and five I can't stand, and write taste.md from my answers.
> 8. If this tool can schedule work, set up a morning briefing that only drafts, and a nightly review that writes its proposals to brain/proposed/.
> 
> After each step, tell me what you made and where it is. If you can't do a step in this tool, say so and tell me how to do it by hand.
>
> （中文参考：我想为我的智能体搭建一套工作系统。请陪我一步步来做，每一步都等我回复后再进入下一步。
> 1. 创建一个名为 `brain/` 的文件夹，内含 `AGENTS.md`、`me.md`、`voice.md`、`facts.md`、`decisions.md`、`taste.md` 和 `inbox.md`，同时创建 `people/`、`projects/`、`skills/`、`evals/` 和 `briefs/` 目录。
> 2. 在 `AGENTS.md` 中写入以下规则：任何任务前先读 `me.md`、`voice.md` 和 `facts.md`；永不删除任何内容；每条新事实都加日期；做任何不可逆操作前必须先问我。
> 3. 采访我以填好 `me.md`、`voice.md` 和 `facts.md`，每次只问一个问题，最多 25 题。
> 4. 问我每周最讨厌干哪件活，和我一起做一遍，然后保存为 `skills/` 下的一个技能。
> 5. 向我要十个该任务的过往范例，在 `evals/` 里为它建一套评测，每个案例一个文件夹，并配上由通过/不通过是非题组成的裁判细则。
> 6. 跑一遍评测，把通过率展示给我看。
> 7. 向我要五件我喜欢的东西和五件我受不了的东西，根据我的回答写出 `taste.md`。
> 8. 如果当前工具支持定时任务，帮我配一个只写草稿的晨间简报，和一个把提案写进 `brain/proposed/` 的夜间复盘。
> 每完成一步，告诉我你创建了什么、放在哪儿。如果某一步在当前工具里做不到，直接说明并告诉我如何手动完成。）

最好把整篇指南贴在这条提示词前面一起发给它，这样智能体就能理解每一步背后的底层逻辑，当你追问「为什么要这么做」时，它也能给你讲得头头是道。

## 临别寄语

如果你一口气把上面所有内容全读完了，大概会觉得信息量有点大（我懂你的感受）。但落到实际操作里，它不过就是寥寥几个纯文本文件加上几个好习惯，你根本不需要按部就班，也不用一口气全搭完。

最让我触动的一点在于，整篇指南的每一个部分，本质上做的都是**同一个动作**：把过去只存在你脑子里的东西——你想要什么、你知道什么、你怎么把一件事干好、你眼里什么是好作品——白纸黑字写下来，放到智能体读得到的地方。

而且越往后走会越轻松。第一个 skill 可能要折腾一阵子，等到写第十个时就会快如闪电，因为到那时候，你的记忆文件夹和品味文件已经替你把大半背景解释完了。

更重要的是，**文件比工具活得更久**。再过几个月肯定会出现更强的模型，也很可能会冒出更好用的运行客户端，而你今天写下来的这一切，拿到那里一样照常运转。

文章开头我说过，大多数人每天都在用 AI，却只榨出了它很小一部分能力。我觉得这道鸿沟之所以存在，很大程度上是因为「怎么从一个聊天框走到一套真正能干活的系统」，一直没人指路，全靠大家自己摸黑试错。那些占尽先机的人，用的跟大家是同一批模型——而现在，你也知道了他们在模型周围到底搭了些什么。

如果读完这篇指南你只打算做一件事，那就**今天动手建起那个记忆文件夹**吧——一旦它立起来，后面的一切都会变得轻而易举。

我为你加油。

Greg Isenberg

播客主理人 [@startupideaspod](https://x.com/@startupideaspod)

作者 [gregisenberg.com](https://gregisenberg.com/)

与我们合作：[LateCheckout.Agency](https://latecheckout.agency/)（打造 AI 原生产品、组织、工作流与软件）、[Ideabrowser.com](https://ideabrowser.com/)（完全免费获取创业点子）、[BoringMarketing.com](https://boringmarketing.com/)（前沿嵌入式营销服务）

---

## 第三部分：评论区总结内容

- **原帖链接**：https://x.com/gregisenberg/status/2128546860163879229
- **原帖作者**：GREG ISENBERG（`@gregisenberg`）
- **原帖发布时间**：2026-12-03T17:48:12.000Z
- **采样视图与去重规模**：`Relevance`（55 条）+ `Recency`（37 条），合并去重后共 **56 条**有效公开评论（未触达 100 条采样上限）
- **评论时间跨度（UTC）**：`2026-12-03T17:57:19.000Z` ～ `2026-12-04T05:44:00.000Z`（发帖后约 12 小时内）

---

### 一、总体概览与情绪分布

#### 1.1 精确分类统计

| 分类维度 | 条数 | 占比 | 说明 |
| :--- | ---: | ---: | :--- |
| 实质人类讨论 | 29 | 51.8% | 含架构共鸣、工具选型追问、团队落地疑问、配图反馈及 6 条带明确工作流要求的进阶 Bot 委派指令 |
| AI Bot / 工具召唤指令 | 21 | 37.5% | 其中 `@bot` 16 条、`@grok` 5 条（用于翻译、总结、存入知识库、直接转发给个人 Agent 消化） |
| 简短互动 / 赞叹打卡 | 5 | 8.9% | 如 "Thanks"、"Brilliant"、"SAUCE"、"Just talk to it" |
| 原作者回复 | 1 | 1.8% | 作者本人仅留下一条表情回复 |
| 疑似引流广告（已剔除） | 0 | 0.0% | 经规则预分类与人工复核，本次采样窗口内未发现卖号/币圈/代理类引流垃圾评论 |
| **合计（去重后）** | **56** | **100.0%** | 整体反馈高度正向，实践派读者反响热烈 |

```mermaid
flowchart LR
    Total["有效去重评论 56 条"] --> Human["实质人类讨论 29 条 (51.8%)"]
    Total --> Bot["AI Bot 召唤指令 21 条 (37.5%)"]
    Total --> Short["简短赞叹互动 5 条 (8.9%)"]
    Total --> Author["原作者回复 1 条 (1.8%)"]
    Total --> Spam["疑似引流广告 0 条 (0.0%)"]

    Bot --> BotAt["@bot 16 条"]
    Bot --> GrokAt["@grok 5 条"]

    Human --> H1["高度认可与方法论共鸣"]
    Human --> H2["进阶 Agent 委派与对比落地"]
    Human --> H3["团队协作与工具选型追问"]
    Human --> H4["配图吐槽与唱反调观点"]
```

#### 1.2 一句话核心结论

> 评论区对这套「纯文本外挂体系（Brief + Memory + Skills + Evals + Taste）」给予极高认可，甚至出现极具戏剧性的「用 Agent 读 Agent 指南」奇观——**近半数评论（21 条纯 Bot 召唤 + 6 条进阶指令委派，合计 27 条）都在直接召唤 `@bot`（Grok Bot）或 `@grok` 替自己总结、对照现有工作流并直接落地文章中的方法**；而深度人类讨论则精准聚焦在「单人到 10 人团队如何共享 `brain/` 与权限隔离」以及「ChatGPT / 桌面端 vs Claude Code / Grok Bot 的工具边界」两大现实痛点。

---

### 二、原作者官方补充

在采样时间窗口内，作者 GREG ISENBERG（`@gregisenberg`）仅发布 1 条简短互动回复，暂未对评论区的架构追问作出文字展开：

- **[@gregisenberg](https://x.com/gregisenberg/status/2128552255297106282)**（`2026-12-03 18:09 UTC`，♥12，👁8,522）：`🚀`

---

### 三、核心讨论主题归类

#### 3.1 「用 Agent 读 Agent 指南」：Grok Bot 与多 Agent 实战派的即时应用

文章在开篇力推云端 Grok Bot，而评论区立刻成了该趋势的活体展示窗口——大量读者不再自己通读 5,800 字长文，而是直接把帖子喂给自己的 Bot 进行差异审计和任务落地：

- **直接交给团队 Bot 落地实施**：[@mtilmann](https://x.com/mtilmann/status/2128629665011298673)（♥3，👁930）直接下令「`@bot` 通读这篇内容，并在合理的地方为我们团队落地 Greg 的技巧」；[@varunbhalla](https://x.com/varunbhalla/status/2128650112276865415) 与 [@builtbycraig](https://x.com/builtbycraig/status/2128605263917650329) 均指挥 `@bot`「把这篇发给 Atlas，让他分析并指出我们哪里可以改进」。
- **要求生成交互式差异对比页**：波兰读者 [@jakkub123](https://x.com/jakkub123/status/2128608689913278481) 让 `@bot`「明早把这篇指南做成一个交互式网页，包含我目前正在做的做法 vs 根据本文应当落地的做法的对比」。
- **收藏给自己的 Agent 读 / 提炼行动清单**：[@DoctorYev](https://x.com/DoctorYev/status/2128552051248615464)（♥11，👁1,982）调侃「好长一篇！先替我的 Agent 收藏了 :)」；[@Blitzfyre08](https://x.com/Blitzfyre08/status/2128664600325632010) 召唤 `@grok` 先做 TL;DR 并列出可改进的要点；另有 21 条精简指令集中于翻译（如 `@linanbeix`）、拷贝全文喂给本地 Agent（如 `@hushnow0410`）、评估相关性（如 `@CalebYang172135`）以及存入 Vault 定时提醒（如 `@AlistairGraham`）。

#### 3.2 实战派共鸣：框架精准击中「入职交底 + 单一职责 + 动手试错」

多位已有实战经验的读者证实，文章总结的纯文本外围体系正是他们在反复踩坑后摸索出来的规律：

- **过来人高度印证**：[@dustinbottawa](https://x.com/dustinbottawa/status/2128554337655804306)（♥12，👁2,751）直言「经过大量试错，我 100% 确定这篇文章说到了点子上」；[@huzzymad](https://x.com/huzzymad/status/2128549155547349064)（♥14，👁8,935）称其为新手速通 Agent 世界的必读指南；[@bouncebackvaiv](https://x.com/bouncebackvaiv/status/2128721626669969848) 认为该框架在最恰当的时机为自己补齐了系统结构。
- **「像带新员工一样写 Brief」与口述交底引发共鸣**：[@voiskey](https://x.com/voiskey/status/2128590882903593401) 指出「没人会只发一句话给新员工做入职交底，大家都是口头把背景讲透，对待 Agent 也一样」；[@chokebtc](https://x.com/chokebtc/status/2128578053768900630) 也呼应「Just talk to it（直接对着它说）」。
- **垂直场景拆解（单 Agent 单职责）**：[@Camdenconverts](https://x.com/Camdenconverts/status/2128569866932347095) 结合线上教练/知识付费业务举出实例：与其让一个 Agent 样样通样样松，不如拆分专职——一个专门给新线索发短信、一个专门在通话前提醒客户等。
- **中文读者提炼「动态状态协同」**：[@ABCD1234HXFZ](https://x.com/ABCD1234HXFZ/status/2128620385675702529) 将全文核心进一步抽象为「在知识库基础上建设智能体动态实时状态（此刻谁在干什么、卡在哪一步、等谁审核、刚跑完什么测试），实现智能体的高效协同」。
- **行动主义建议**：[@CReillyFinance](https://x.com/CReillyFinance/status/2128586951649567174) 强调第一步一定要先动手折腾、犯错、清理，在做中学（learn by doing）。

#### 3.3 组织落地与权限追问：从「一人公司」走向「10 人团队」的断层

文章主要围绕个人工作流展开，评论区有读者敏锐指出了向小团队扩展时尚未覆盖的架构盲区：

- **共享知识库与敏感目录权限**：[@mehdidjabri](https://x.com/mehdidjabri/status/2128564002183872921)（♥2，👁658）连续抛出三个关键工程与治理问题：「如果是一个 10 人团队而不是单人，这套体系怎么运转？是每人维护自己的 `brain/`，还是共用一个仓库？`people/` 文件夹（记录同事/客户信息）究竟谁有权限访问？」

#### 3.4 工具生态与交互演进追问：ChatGPT 够用吗？CLI 与桌面端谁是主流？

面对文章主打的本地文件夹型工具（Claude Code / Codex）与云端 Bot（Grok Bot），普通用户对工具选型和门槛演化高度关切：

- **ChatGPT 替代可行性**：[@StatsMan](https://x.com/StatsMan/status/2128580250959499690)（♥3，👁723）询问「这些流程用 ChatGPT 能全部实现吗，还是文里推荐的工具确实明显强出一大截？」
- **未来大众入口预测**：[@JamesGoodmanUK](https://x.com/JamesGoodmanUK/status/2128597182496624766)（👁869）探讨趋势：「你觉得未来是更多人会去熟悉 Cursor 里的 Claude Code 或 Grok Bot，还是 `claude.ai` / 桌面端会把这些『复杂』步骤包装得足够傻瓜化？」

#### 3.5 争议、吐槽与轻松插曲

- **行业「唱反调」质疑**：[@deepakmca05](https://x.com/deepakmca05/status/2128682960711012514) 抛出挑衅式评论「按 `@AnthropicAI` 的说法，Agents 已经死了（Agents are DEAD）」，反映出社区中对「Agent 概念是否过度炒作 / 应回归简单工作流」的长期争论。
- **配图观感两极分化**：文章封面与信息图引发截然不同的体感——[@jillneimark](https://x.com/jillneimark/status/2128578009619640527)（♥8，👁2,150）吐槽「那张配图让我浑身起鸡皮疙瘩（gives me the heebie-jeebies）」；而 [@adryenn](https://x.com/adryenn/status/2128641125657571821)（👁531）却大加赞赏，称其完美呈现了自己心目中「ADHD 大脑绕过过载、直连外部知识库」的理想图景。
- **收藏吃灰自嘲与文末彩蛋**：[@anistotle_](https://x.com/anistotle_/status/2128707978761265546) 自嘲「我会先收藏打算以后看，然后 X 改版我就再也不会瞄它一眼」；[@ox_ban01](https://x.com/ox_ban01/status/2128598982410506624) 感叹篇幅太长明天再读；知名账号 [@BoredElonMusk](https://x.com/BoredElonMusk/status/2128704747037401422) 则被作者文末签名的 `BoringMarketing.com` 域名逗乐，点赞了这个域名创意。

---

### 四、实操建议与共识提炼

1. **先做「差距审计」，再动手搭体系**：借鉴评论区进阶用户的做法，不妨把本文直接喂给现有 Agent，对照自己当前的工作流输出一份「已做到 vs 缺失项」清单，优先补齐收益最高的一两环（例如先建 `brain/` 文件夹或把最讨厌的周报写成第一个 Skill），避免被 5,800 字长文劝退导致「收藏吃灰」。
2. **团队落地务必做目录分层与权限隔离**：针对 [@mehdidjabri](https://x.com/mehdidjabri/status/2128564002183872921) 提出的 10 人团队难题，实践上应将 `brain/` 拆分为 **团队共享层**（公司事实 `facts.md`、项目状态 `projects/`、通用 `skills/` 与 `evals/`，走 Git PR 协同）与 **个人私有层**（个人风格 `voice.md`、个人决策 `me.md` 以及含敏感人际笔记的 `people/`），防止隐私越权和风格污染。
3. **坚持单一职责 + 动手试错**：呼应 [@Camdenconverts](https://x.com/Camdenconverts/status/2128569866932347095) 与 [@CReillyFinance](https://x.com/CReillyFinance/status/2128586951649567174) 的共识，切忌试图用一个全能提示词包办所有业务；把重复流程拆成边界清晰的单一 Skill，先跑通、在真实报错中迭代，并用纯文本文件沉淀下来——这样无论未来入口转向 Claude Code、Grok Bot 还是更易用的桌面端，你的核心资产都能无缝迁移。
