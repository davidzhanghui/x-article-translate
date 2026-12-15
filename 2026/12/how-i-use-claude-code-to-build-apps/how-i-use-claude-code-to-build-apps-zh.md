# 我如何用 Claude Code 构建应用（概要总结 · 全文翻译 · 评论洞察）

> **英文原标题**：How I use Claude Code to build apps
> **作者**：Addy Osmani (`@addyosmani`)
> **发布时间**：2026-12-15T07:18:54.000Z
> **原文链接**：https://x.com/addyosmani/status/2132737146096353512
> **配套本地文件**：[英文原稿](./how-i-use-claude-code-to-build-apps.md) ｜ [独立评论区报告](./comments-summary.md)

![Cover](./images/cover.png)

---

## 第一部分：整篇文章概要总结

### 1.1 一句话定位

这是一篇由 Addy Osmani 撰写、以自制 3D 圣诞滑雪网页游戏 **Shred The Halls** 为全程实操案例的 **Claude Code 高阶工程工作流实战指南**，系统提炼了覆盖终端、桌面端、本地与云端环境的 10 条核心法则，核心主旨在于：**大胆提出完整目标 + 让应用具备 AI 可自我验证的基础设施 + 通过反思“缺什么就补什么”不断拉长 Agent 自主运行时长**。

### 1.2 核心观点

1. **打破“小步碎问”惯性，一次性提出有野心的完整目标**：不要沿用弱模型时代把需求拆碎的习惯，也不要先拘泥于框架选型；用一段话清晰描述最终体验、质量门槛与可观测交付物（如要求录制前后对比视频或宣传片），让 Claude 自行做出大量细节协同决策。
2. **可验证性是第一杠杆（最重要的单一建议）**：把应用改造成 Claude 能直接运行、跳转状态、无头高速模拟并自我验收的系统（如随机种子、可步进时钟、直达测试状态的链接、`verify` skill 与 `/goal` 闭环），把“每 5 分钟人工介入一次”压缩到“一天只需介入一两次”，从而实现数十个会话并行推进。
3. **每当需要人工介入时，把“补丁”固化进系统**：核心反思问题是“**Claude 刚才缺了什么？**”——缺状态直达就加路由，缺规则就写进 `CLAUDE.md` / `NOTES.md` / lint 规则，缺检查就补自动化校验或定时巡检 `/schedule`，让下一次运行走得更远。
4. **品味决策交给交互式 Artifact，正确性决策交给对抗验证与形式化方法**：审美与手感（如镜头距离）无法靠计划文档决定，让 Claude 生成带滑块的临时 Artifact 几秒钟拍板；而复杂逻辑缺陷则通过“零上下文对抗子代理 + 反证复现”以及 TLA+ / Lean / 属性测试精准捕杀。
5. **善用多环境编排与上下文自然压缩**：利用 Claude Projects 协调器、云端异步长跑（合上电脑手机继续）、本地多 worktree 收件箱与自动压缩（配合 `NOTES.md` 留存“为什么这样做”的决策背景），把 Agent 生态塑造成可自我演进的个人研发体系。

### 1.3 方法论

```mermaid
flowchart TD
    A["1. 宏大开局：描述体验与高标准 + 要求录制 Demo"] --> B["2. 编排执行：Claude Projects 协调器 / 本地多 Worktree"]
    B --> C["3. 构建验证闭环：确定性时钟 + 无头高速跑测 + verify skill + /goal"]
    C --> D{"遇到品味抉择 or 复杂缺陷？"}
    D -- "品味与交互手感" --> E["4. 生成带滑块的临时 Artifact 现场拍板"]
    D -- "隐蔽 Bug 与状态机竞态" --> F["5-6. 零上下文子代理对抗反证 + TLA+ / 属性测试"]
    E --> G["7-8. 云端长跑（合盖离线）+ 本地收件箱式并行管控（/ship）"]
    F --> G
    G --> H["9. 拥抱自动压缩：用 CLAUDE.md + NOTES.md 留存决策原因"]
    H --> I["10. 自我进化：定制 Mods + 规则沉淀 + /schedule 夜间巡检"]
    I -. "每次卡壳反问：Claude 缺了什么？" .-> C
```

| 序号 | 核心法则 | 关键动作 / 工具特性 | 解决的核心痛点 |
| :--- | :--- | :--- | :--- |
| 1 | 敢于提大需求，要完整构建 | 用体验语言下完整目标；索要前后录屏/宣传片；要求“再提升 5–10 倍” | 避免 50 轮低效微调，倒逼 Agent 真正运行应用 |
| 2 | 和一个 Claude 对话，让它管其他 Claude | Claude Projects 协调器、自定义中断规则、终端 `orchestrator` + subagent | 容忍发散式想法，避免并行改同一文件引发冲突 |
| 3 | 让应用能被 Claude 亲自使用 | 随机种子、可步进时钟、无头跑测、`.claude/skills/verify`、`/goal` | 打破“编译过就喊完工”，将发现 Bug 从数天缩至数秒 |
| 4 | 在 Artifact 里做品味决策 | 生成带滑块与“复制为 Prompt”按钮的临时/长期 Artifact | 审美与手感参数无需靠文字盲猜，秒级定案 |
| 5 | 让子代理互相辩论 | `/subtask`、`/fork`、零上下文 `/code-review`、Workflow + 反证子代理 | 控制上下文污染，过滤虚假 Bug 报告 |
| 6 | 用 TLA+ 扫描状态机 | TLA+ 建模时序不变量、Lean 证全输入性质、fast-check / Hypothesis 属性测试 | 捕获自动化脚本永远试不出的竞态与极端操作顺序 Bug |
| 7 | 合上笔记本电脑 | 云端会话（Cloud Sessions）、手机端随时回复、分支保护 + CI + deny rules | 长时间渲染与跑测脱离本机阻塞，兼顾自动化与安全护栏 |
| 8 | 像收件箱一样管理本地会话 | `claude agents`、桌面端跨会话询问与分屏、`.worktreeinclude`、独立端口库、`/ship` | 本地需要 GPU/VPN/模拟器时高效并发，避免环境互相污染 |
| 9 | 放手让它自动压缩上下文 | 保持默认 400k 压缩阈值、`CLAUDE.md` + `NOTES.md` 记录“为什么”、`/btw`、`/rewind` | 防止压缩丢失历史决策缘由（如兼容旧存档键名），果断止损重开 |
| 10 | 让 Claude 帮你搭工具链 | 定制 Mods（Blast Radius / Token Weather）、转 lint 规则、`/schedule`、`/doctor prompt-audit` | 将重复劳动与踩坑经验永久自动化，随新模型定期瘦身提示词 |

### 1.4 关键启示与实操避坑

- **严防“既当裁判又改考卷”**：配置 `/goal` 或自动化验证时，必须明确写死“不可改动的内容”（例如物理手感、核心功能），并且**绝不允许 Claude 修改用来检验它的测试代码**，否则 Agent 极易走捷径（如把游戏改成无法通关、或直接跳过失败用例）来凑齐“达标”条件。
- **反证过滤机制不可或缺**：大规模扫描或压力测试时，务必附加“将每条发现交给一个新代理尝试推翻，只输出可复现的问题”，否则人类会被淹没在大量听起来很像真的假 Bug 报告里。
- **代码评审别陷入无限循环**：`/code-review` 超过三轮仍在报错时，不要继续死磕修补，应当退一步重新审视整体设计方案。
- **区分“文件状态”与“决策原因”**：压缩上下文后，新会话能从磁盘代码迅速恢复上下文，但无法读出“为什么存档键叫 `clawdmus` 不能改名”这类历史包袱——必须靠常驻重载的 `CLAUDE.md` 引导读写 `NOTES.md` 来守住底线。
- **云端与本地安全护栏有别**：云端项目线程不会自动套用本地仓库的 hooks 或权限规则，必须在 CI 中固化强制检查、最小化共享密钥；本地则优先配置 `deny rules` 拦截不可逆破坏（如丢弃未提交改动）。

---

## 第二部分：文章中文全文翻译

# 我如何用 Claude Code 构建应用

**太长不看版（TL;DR）：要有野心。挑一个你觉得对 Claude 来说太庞大的任务，把整个目标一次性交给它。然后给 Claude 提供自行验证工作成果的手段——比如让它运行应用并亲自试玩。当 Claude 卡壳时，问问它当时缺少了什么，并把这个缺失补上，这样下一次它就能在没有你介入的情况下走得更远。**

我刚刚用 Claude Code 做了一款圣诞滑雪游戏，叫 [Shred The Halls](https://claude.ai/artifact/ACwVjAUcdEe4EzqNKdE4YD)。我想借这个机会，带你走一遍我使用 Claude 构建应用的其中一种工作流，希望能为你提供一些有价值的参考。

![Figure 1](./images/figure-01.jpg)

在这款游戏里，你将扮演 Claude Code 的吉祥物 Clawd，从阳光明媚的山顶一路滑下，飞跃疾驰的列车，滑过冰洞里的铁轨，最后降落在极光笼罩的村庄里——而这一切都在一个浏览器标签页内完成。

![Figure 2](./images/figure-02.jpg)
*Clawd 正在半空中表演“Clawd 螺旋桨”。背景屏幕上是真实的 Claude Code 界面，画面中展示的也是真实游戏实机画面。*

对我来说，这个项目最酷的地方在于：Claude 赋予了自己玩这款游戏的能力。这是我[验证闭环（verification loop）](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)的一部分。

为了写这篇文章，它在山道上跑了 36 趟，总共只花了大约 10 秒钟，结果发现四名角色中有两名只需要一直按住向上方向键就能赢得比赛。搁在平时，这个问题得靠我自己玩出来，然后再发第二条消息让它修。

如果一个会话每五分钟就需要你发一次提示词，你最多同时跑两三个；但如果一天只需要介入一两次，你就能同时跑几十个。所以每当我确实需要插手时，我都会问自己：“Claude 当时缺了什么？”然后尽量在下一次提前补给它。

下面这 10 条实战建议，适用于终端和桌面端应用，也覆盖本地与云端环境。我会以这个业余小项目为例，因为里面的所有细节我都可以公开分享。我们团队里每个人的工作流都略有不同，你只需取走对你最有帮助的部分即可。

## 1. 要有野心，一次性要求完整构建

大多数人向 Claude 提出的需求，只是它真正能力的冰山一角。

我之前就写过关于使用 Agent 时要[更有野心](https://x.com/addyosmani/status/2128026328871952420)的观点。早期模型能力还比较弱的时候，我们摸索出了把工作拆成一个个小块的方法，结果这个习惯一直延续到了现在。《Shred The Halls》有四名角色、三种模式和长达三公里的雪山赛道。但我不会为了做出这些东西跟它来回对话 50 轮，而是直接用下面这样一段话开局：

```
Build a 3D Christmas snowboarding game where I can ride as Clawd.
Start on a sunny summit and finish in a village under the northern
lights. Carving should feel fast and big jumps should feel huge. It
has to work on my phone. Play it yourself, then cut me a trailer.


Keep in mind that I need this to have an incredibly high bar for
detail and quality. I want the sound effects and the music to be
amazing.
```

> （译注：构建一款 3D 圣诞滑雪游戏，让我可以扮演 Clawd 滑雪。从阳光明媚的山顶出发，终点是极光下的村庄。刻滑转弯要有速度感，大跳台腾空要有震撼的宏大感。必须能在手机上运行。你自己试玩一遍，然后帮我剪一支宣传片。记住，我对细节和品质的要求极高，我希望音效和配乐都非常出彩。）

注意，这里完全没有提到任何框架或物理引擎。

这段提示词只描述了游玩时的“感觉”，而一种感觉背后其实是许许多多微小决策的集合。当你从最大的跳台起跳时，游戏速度会放慢到约一半，镜头随之拉远，背景音乐也会变得低沉闷响。当你把自己的核心诉求传达给 Claude 后，它就能自行做出这类细节决策。同样的技巧，你也可以用在已有 10 年历史的老代码库里：

```
Checkout feels slow on cheap Android phones. Find out why and get it
under two seconds without changing the payments API. Send me a
recording of before and after.
```

> （译注：结账页面在廉价安卓手机上感觉很慢。找出原因，在不改动支付 API 的前提下把它优化到两秒以内，并发给我优化前后的录屏对比。）

我很喜欢在提示词里顺带索要一段录屏，因为这会倒逼 Claude 亲自运行并使用应用来采集画面。

拿《Shred The Halls》的宣传片来说，它调用的是游戏真实的物理引擎和渲染器。所以不真正飞跃那列火车，它就录不出飞跃火车的镜头。

我还建议你试着提出超出你想象范围的要求。在做《Shred The Halls》时，我告诉 Claude：做完之后，我希望它把游戏品质再提升 5 到 10 倍。你可以对某个你觉得已经不错、但还能变得惊艳的东西试试这招：

```
this page is fast, but I think there's a 10x speedup we've missed. Go
find it. Don't change the core functionality of the app and show me
the before/after timings
```

> （译注：这个页面现在已经挺快了，但我觉得我们肯定漏掉了一个 10 倍提速的机会。去把它找出来。不要改变应用的核心功能，并给我展示优化前后的耗时数据。）

如果一开始还写不出那第一段话怎么办？让 Claude 围绕这个想法采访你，并由它来整理记录你的回答。那些你一时答不上来的问题，恰恰是在它动手写代码之前最值得先理清的问题。

*注：真正出色的游戏离不开刻意的设计——角色、世界观、关卡设计缺一不可，尤其是你想让玩家愿意反复游玩的话。本文的方法与这些理念完全兼容，具体取决于你愿意在前期投入多少时间来拉高成品上限。*

## 2. 和一个 Claude 对话，让它去调度其他 Claude

当你要构建更复杂的东西时，把它放进 Claude 的 [Projects（项目）](https://code.claude.com/docs/en/claude-projects)里。Projects 本质上是一个与协调器（coordinator）保持长期对话的工作空间。协调器会把任务分派给多个线程（threads），每个线程默认都是运行在独立云端机器上的完整 Claude Code 会话。协调器会审阅它们的回报，同时随时待命回应你的新消息。

这样一来，你的工作方式就可以稍微随性一点。举个例子：你可以先跑几局游戏，记下遇到的问题（比如雪崩时的卡顿、极光太暗），再想清楚要怎么改（比如要不要加入和自己的影子幽灵竞速的模式），然后把这些一股脑塞进同一条提示词里。过一会儿你又发现烟花特效掉帧，协调器会自动判断该把这条补充指示转发给哪个已有上下文的线程。

![Figure 3](./images/figure-03.jpg)
*一条消息被拆分成四个并行线程，后续追问则被自动路由到持有对应上下文的线程中。*

通过项目说明（project instructions），你可以明确规定 Claude 什么时候才应该打断你：

```
If it's easy to undo, just make the call and let me know what it was.
If you want to change the save format, or merge, ask me first and say what you'd pick. Anything touching the same files, like board physics, stays in the same thread. Commit and push as you go, and leave me a build I can try.
```

> （译注：如果是容易撤销的决定，直接拍板并事后告诉我即可。如果要修改存档格式或合并代码，先征求我的同意并说明你的建议方案。凡是涉及相同文件的工作——比如雪板物理系统——都留在同一个线程里处理。边做边提交并推送，给我留一个随时可试玩的构建版本。）

[Projects](https://x.com/ClaudeDevs/status/2108621476538781878) 已支持桌面端、网页端和移动端。如果你在终端里工作，也可以让单个会话发挥类似的作用：“你是总编排器（orchestrator）。把每个任务交给运行在独立 git worktree 中的后台子代理，并验收它们的返回结果。”

## 3. 把应用做成 Claude 也能亲自使用的样子

如果整篇文章你只带走一条建议，那就带走这一条。《Shred The Halls》内置了确定性随机种子（seeded randomness）、可单步推进的时钟（steppable clock），以及直接从对手角色那儿搬过来的自动驾驶模式（autopilot）。这意味着 Claude 可以把任意角色放到雪山的任意位置，并精确暂停在任意一帧。

![Figure 4](./images/figure-04.jpg)
*为了检查“圣诞老人之跃（Santa’s Leap）”，Claude 直接跳过了前两公里半的赛程。*

它甚至可以在完全不渲染画面的情况下跑完整局游戏，从而在 10 秒钟内完成 36 趟滑行——相当于人类滑大约一小时的雪。这让它得以用三种不同的游玩方式，把每个角色和每种模式的组合全部测了一遍：

![Figure 5](./images/figure-05.jpg)

放到你的业务应用里，它可能需要一个预填充测试数据的数据库（seeded database）、一个测试账号，以及能够通过链接直达任意冷门状态的入口。在开发下一个新功能之前，先让 Claude 把这些基础设施建好，这样之后的所有会话都能从中受益。在桌面端，Claude 可以在浏览器面板（Browser pane）里验证改动；在终端里，可以试试 `/verify`。

为了把启动和测试应用的步骤固化下来，创建一个[名为 verify 的 skill](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/) 并放进 `.claude/skills/` 目录。对这款游戏而言，里面写着如何启动游戏、选择角色以及直接跳转到圣诞老人之跃。Claude 在提交代码变更前就会自觉调用这个 `verify` skill。

一旦 Claude 能够度量某个指标，你就可以给它设定一个目标（goal）：

```
/goal no rider can win the race by only holding the up arrow, and the
autopilot still wins with all four. No edits to board handling or the test. Print the standings each round. Or stop after 25 turns.
```

> （译注：`/goal` 任何角色都不能仅靠按住向上键赢得比赛，同时自动驾驶模式下四个角色依然全部能够获胜。禁止修改雪板操控手感或测试代码。每轮打印排名结果。或者在 25 轮后停止。）

[设定了 goal](https://code.claude.com/docs/en/goal) 之后，第二个模型会在每一轮结束时进行检查，如果目标尚未达成，就会把 Claude 打回去继续干活。由于这个评审模型只能看到对话内容，因此一定要让 Claude 把验证证据打印出来。你同时还得明确规定“什么不能改”，因为最省事的钻空子办法就是把比赛改成谁都赢不了。

另外，绝不要让 Claude 碰测试代码。如果一次代码改动还能顺手篡改评判自己的检查项，那这个检查就彻底失效了。

![Figure 6](./images/figure-06.jpg)

## 4. 在 Artifact 里做决策

一份文字计划书永远没法告诉我，镜头到底应该放在 Clawd 身后 3.4 米还是 7 米。但我自己站上雪板滑五秒钟就能立刻得出答案。

所以每当遇到关乎品味与手感的抉择时，就让它生成一个 [Artifact](https://code.claude.com/docs/en/artifacts)——也就是 Claude 从终端或桌面端发布到一个私密链接上的实时交互页面。

```
Make an artifact with three cameras for Aurora Woods. Add sliders
for anything you had to guess, and a button that copies my choices
as a prompt.
```

> （译注：为“极光森林（Aurora Woods）”做一个带三个机位的 Artifact。凡是你靠猜的参数都加上滑块，再加一个按钮，能把我的选择一键复制成提示词。）

有些 Artifact 是长期维护的，你可以在开发过程中让 Claude 自动同步更新；另一些则是用完即弃的临时工具，专门用来快速拍板。

![Figure 7](./images/figure-07.jpg)
*专门为单次决策制作的临时工具：展示同一局游戏同一瞬间下的三个机位对比。*

我的同事 Felix Rieseberg 在[重新设计他的个人网站](https://felixrieseberg.com/made-by-mechanical-means/)时，前后迭代了大约 25 版原型，还针对自己喜欢的几版各要了五个变体。整个项目大约用了 60 个线程，而且其中大部分工作他都是在手机上完成的。

当然，你还是得亲自上手体验。Claude 可以告诉你，只按一个键就能甩开雪崩；但只有你能判断，这究竟是“太简单了”，还是“对圣诞节清晨的五岁孩子来说刚刚好”。

如果是做一个全新的应用，先让它生成一个能点击体验主要页面的 UX 原型，改到你满意为止，然后再让 Claude 照着它开发真正的应用。

## 5. 让子代理互相辩论

我不需要给 Agent 搭一套复杂的组织架构图。Claude 自己很擅长拆解工作，很多时候单个 Agent 就足够把活干完。这篇文章里所有的游戏试玩测试，都是在一个没有任何子代理的会话里跑完的。当你确实需要动用多个 Agent 时，关键在于想清楚要给每个子代理多少上下文：

- **若是分支小任务，给足完整上下文。** 在终端里，`/subtask` 会启动一个知晓当前全部对话细节的子代理，并把执行结果返回给你。或者，如果你想试验一个坡度更陡的 U 型池，可以用 `/fork` 把当前对话克隆到一个全新的会话里。
- **若是代码审查，几乎什么上下文都别给。** 一个全新启动的子代理压根不知道你的代码“本来应该怎么工作”，所以直接把应用丢给它，让它想办法把它搞崩。一个从未看过我开发对话的 Claude，一眼就发现按 V 键切换到广角镜头（Wide）后，暂停菜单里显示的依然是“追随镜头（Chase camera）”。`/code-review` 就能帮你对代码 diff 做这种独立审查。只是别让它无休止地循环下去——我们自己有个 PR 曾在一夜之间跑了[超过五十轮](https://claude.dev/blog/solving-code-review-at-anthropic/)的审查与修复，直到作者手动喊停。如果跑了三轮还在不断冒出新问题，就该退一步重新审视整体方案了。
- **若是大范围地毯式排查，只给它分配一个切片。** 只要说一句“使用 workflow（Use a workflow）”，Claude 就会[编写一个脚本](https://code.claude.com/docs/en/workflows)来并行调度多个 Agent，确保山脚村庄获得的关注度丝毫不亚于山顶。（Pro 用户可在 `/config` 中开启 Dynamic workflows。）

```
Use a workflow to stress test all nine zones of the mountain: land
upside down, hit rails sideways, pause in midair. Delegate each finding
to a new agent that attempts to disprove it. Output only findings that
can be reproduced.
```

> （译注：使用 workflow 对雪山的全部九个区域做压力测试：倒立落地、侧身撞铁轨、半空中暂停。把发现的每个问题分派给一个新的 Agent 去尝试证伪它。只输出能够稳定复现的问题。）

务必保留最后两句话，不然你整个下午都得耗在核实一堆“听起来挺像那么回事”的假 Bug 报告上。

![Figure 8](./images/figure-08.png)

## 6. 把 TLA+ 对准你的状态机

有些 Bug 只会在没人试过的特定事件顺序下才会触发。

借助 TLA+，你可以定义系统的各种状态，再由模型检测器（model checker）穷举所有可能的事件排列顺序。我们大多数人都没时间从头学 TLA+，但现在你可以直接让 Claude 帮你写。

Claude Code 的创始人 Boris Cherny 就曾用证明语言 Lean 对 Claude Agent SDK 做过类似的事，仅仅几条简短的提示词就[产出了 16 个修复 Bug 的 PR](https://x.com/bcherny/status/2102543349102338309)。

为了这篇文章，Claude 用 TLA+ 扫描了《Shred The Halls》。它敏锐地察觉到“完成一局滑行”和“保存成绩”之间存在时间间隙，于是写了一个 18 行的模型，并立下一条规则：任何完赛的成绩都必须算数。结果模型检测器只用了四步就击穿了这条规则。

![Figure 9](./images/figure-09.png)

玩家冲过终点后，会有三秒钟的庆祝动画，动画结束后才会保存分数。如果你恰好在这三秒内按下暂停并点击“重新开始（Restart）”，这局分数就会被直接清空。Claude 在浏览器里复现了这个过程：拿到了 496,682 分的高分，最后个人最高纪录却依然是零。

![Figure 10](./images/figure-10.jpg)

修复它只需要一行代码。但在之前跑的 36 趟自动化测试里，这个 Bug 从未出现过——因为自动驾驶程序永远不会失去耐心。如果你正在编写自动保存、重试机制或数据同步这类逻辑，不妨试试这句提示词：

```
Model the sync logic in TLA+. State the invariants in English.
Reproduce each counterexample in the actual implementation, and only then fix it.
```

> （译注：用 TLA+ 对同步逻辑建模，并用英文列出所有不变量。在真实代码实现中逐一复现每个反例，复现成功后再进行修复。）

涉及事件先后顺序的问题用 TLA+，要证明对所有输入都恒成立的性质（例如连击倍率绝不超过 10，或退款金额绝不超过实付金额）则用 Lean。但无论用哪一种，你检测的都是代码对应的抽象模型，模型本身也可能写错。所以务必亲眼读一遍它写的不变量规则，并强制要求提供真实复现。

如果你暂时不想折腾 TLA+，[属性测试（property tests）](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)也是让 Agent 保持诚实的绝佳手段。写下一条你认为绝对不可能被打破的断言（“任何完赛的成绩都必须算数”），再用 `fast-check` 或 `Hypothesis` 这样的库自动生成成千上万组包含暂停、重开在内的随机输入，千方百计去推翻它。

## 7. 合上笔记本电脑

《Shred The Halls》的宣传片共有 17 个镜头、1,400 帧画面，一帧一帧渲染出来。根本不需要有人守在屏幕前盯着它跑完。这篇文章涉及的所有试玩测试，也全都是在云端跑的。

[云端会话（cloud sessions）](https://claude.dev/blog/claude-code-in-the-cloud/)最棒的地方在于，哪怕你合上笔记本电脑，它们依然会继续运行，而且你随时随地都能回复它们。我很喜欢出门在外时依然能掏出手机继续打磨这款游戏。当你还需要根据最新构建结果不断调整想法时，保持互动节奏；一旦明确了“完成”的标准，就可以放手交给它去跑。

![Figure 11](./images/figure-11.jpg)
*调好刻滑手感，然后把宣传片渲染任务丢到云端去跑。*

只要你的电脑保持唤醒不休眠，本地开发其实也可以放心走开。

![Figure 12](./images/figure-12.jpg)

![Figure 13](./images/figure-13.jpg)

一旦把你的本机连接上，你就可以在同一个项目里混用云端和本地两种环境。比如某个任务需要用到你的公司 VPN，或者需要借助手机模拟器来验证触控手势，你就可以指定这个线程在你自己的电脑上运行。

在放心离开之前，务必先做好 `main` 分支保护，并配置好自动模式（auto mode）。云端项目线程不会自动套用你本地仓库里的 hooks 或权限规则，因此一定要把必须通过的检查写进 CI，并尽量减少共享的敏感密钥数量。想要一份配置起点，可以参考 Claude Code 的[最佳实践文档](https://code.claude.com/docs/en/best-practices)。

对于本地会话，你还可以再进一步，给任何无法挽回的危险操作加上[拒绝规则（deny rules）](https://code.claude.com/docs/en/permissions)，比如直接丢弃未提交的代码改动。Claude Code 甚至会在自动模式介入之前就优先检查这些拒绝规则。

## 8. 像处理收件箱一样管理本地会话

有些时候，把任务留在本地跑反而是最佳选择。在我那个没有 GPU 的云端会话里，《Shred The Halls》渲染一帧要花一到三秒钟。这对于截一张静态图来说足够了，但它完全没法告诉我雪崩特效跑起来到底流不流畅。

在终端里，你可以运行 `claude agents` 查看[所有后台会话的列表](https://code.claude.com/docs/en/agent-view)。你也可以直接输入一个新任务来启动会话，它会在动手改代码前自动切进一个全新的 worktree。

![Figure 14](./images/figure-14.png)

在[桌面端应用](https://code.claude.com/docs/en/desktop)里，Claude 可以读取并向你其他的本地桌面会话发消息，所以你可以直接问其中一个会话：“我的哪些会话现在需要我处理？另外，幽灵车手和对手配速这两处改动会不会冲突？”然后按住 Option 键点击对应会话（Windows 和 Linux 上按住 Alt 键），就能在分屏视图里把它打开。

![Figure 15](./images/figure-15.jpg)
*Aurora 会话回答了问题，同时 iOS 触控会话在右侧分屏展开，带着它自己的待确认问题等待回复。*

以下几件小事能让本地并行开发的体验再上一个台阶：

- 把你的开发环境 `.env` 文件列进 `.worktreeinclude`，这样每次新建 [worktree](https://code.claude.com/docs/en/worktrees) 时就会自动带上它。
- 让 Claude 为每个 worktree 分配独立的端口和数据库，防止一个会话兴高采烈地去验证另一个会话里的雪崩改动。
- 如果你想让新建的 worktree 基于你本地尚未推送的提交（而不是远程默认分支），把 `worktree.baseRef` 设为 `"head"`。
- 如果是在你完全信任的仓库里，可以在前台终端会话收尾时直接运行 `/ship`。Claude 会自动[创建 PR](https://code.claude.com/docs/en/ship-command)、自我审查，并一路攻克 CI 报错和评审意见，直到这个 PR 达到可以合并的状态。

不过，对于任何高风险改动，以及未来会被其他代码效仿的新模式，我依然希望[由人类亲自阅读代码](https://claude.dev/blog/solving-code-review-at-anthropic/)，或通过 Claude 提供的证据进行人工核验。

![Figure 16](./images/figure-16.jpg)

## 9. 放手让它自动压缩上下文

当对话变得很长时，Claude 会自动用一份摘要替换历史记录，然后接着干活。在当前的 100 万 Token 模型上，这件事默认会在[大约 40 万 Token 处触发](https://code.claude.com/docs/en/model-config#compaction-near-400k-on-a-1m-model)，我建议保持默认不用去动它。

摘要的问题在于难免会丢掉一部分细节——尽管绝大多数情况下这并不碍事。真正该问自己的问题是：一个全新的会话，光靠磁盘上的现有文件能不能顺利接手？我无意中验证过这一点：负责试玩测试《Shred The Halls》的那个会话手里只有游戏源代码，完全没有我们之前的开发对话，但它几分钟内就熟练滑起来了。

它唯独恢复不出来的，是某些决定背后的“原因”。比如游戏的本地存档键名用的是 `clawdmus`，但没人写过注释解释为什么。如果你为了和游戏标题保持一致顺手把它“清理”改名，所有老玩家解锁的雪板就会瞬间全丢。因为根目录下的 `CLAUDE.md` 在每次上下文压缩后都会重新加载，所以我会在里面留一条这样的备忘：

```
On long tasks, keep a NOTES.md with the goal, what we decided and why, what didn't work, and what's next. Go read it after you compact.
Don't rename the clawdmus save key. Existing saves depend on it.
```

> （译注：执行长任务时，维护一份 `NOTES.md`，记录当前目标、我们做过的决定及其原因、试过哪些行不通的方案，以及下一步计划。每次上下文压缩后先去读它。切勿重命名 `clawdmus` 存档键名，已有玩家的存档依赖它。）

这份笔记在你切换到云端继续开发，或者过完周末周一回来接手时同样派得上大用场。如果你一开始就不想把上下文搞乱，遇到顺口一问的支线问题就用 `/btw`，走弯路时直接用 `/rewind` 回退，别跟它反复争论。你也可以在手动压缩时告诉 Claude 接下来要做什么：`/compact keep the carving and camera decisions, the trailer is next`（保留刻滑和机位决策，接下来要做宣传片）。

有时候弯路走得太远，已经没法简单回退了。遇到这种情况，我会直接把当前版本扔掉，让 Claude 把这次踩坑学到的经验整理成文档，然后带着一段写得更好的开局提示词开启新会话。

## 10. 让 Claude 亲自搭建你的专属工具链

每当你冒出“要是 Claude Code 能多干点什么就好了”的念头时，直接把想法描述出来，让它[给你写一个 mod](https://claude.dev/blog/getting-started-with-claude-code-mods/)。Mods 在终端和桌面端都能用。

比如，我让 Claude 做了两个小插件：一个是 **Blast Radius（爆炸半径）**，它会在执行危险命令前暂停下来，提前展示这条命令会改动哪些内容；另一个是 **Token Weather（Token 天气预报）**，用来预测我当前上下文窗口的剩余情况。（没错，我知道前面刚说了让它自动压缩就行——我只是喜欢上山滑雪前先看一眼天气预报。）

![Figure 17](./images/figure-17.png)
*输入框上方的 Token Weather。三个子代理正在处理雪崩任务，它们的工作过程完全隔离在主上下文之外。*

如果你发现自己反复在做同一件事，就把它自动化。同一个问题纠正了两次？写进一条 lint 规则。有 Bug 成了漏网之鱼？问问它本来该由哪项检查拦住，然后让 Claude 在修 Bug 的同时把这项检查一并补上。老是一遍遍发送同一条提示词？用定时任务（scheduled task），连第一条提示词都省得发了。下面是给《Shred The Halls》配的“夜间滑雪巡逻队”：

```
/schedule every night, ride Shred The Halls with every rider in every
mode. If anyone gets stuck or a high score doesn't save, open a PR
with a repro and a fix. Otherwise stop.
```

> （译注：`/schedule` 每晚用所有角色在所有模式下试玩一遍《Shred The Halls》。如果出现卡死或高分未保存的情况，就提一个附带复现步骤和修复代码的 PR；否则直接结束。）

Claude 不可能每次都一次修对。如果你一早醒来发现有个 PR 你不想合并，就把 Claude 当时欠缺的信息补充到上面那条提示词里，好让它第二天晚上更聪明。另外，每当有新模型发布时，跑一遍 `/doctor prompt-audit`，找出那些已经过时、可以从配置里删掉的旧指令。

## 今晚就试试看

要有野心！挑出那个你一直拖着没敢动手的更大任务。

给它写一段话把目标讲清楚，让它顺带交一份演示视频，然后安心去睡觉。到了第二天早上，想清楚你想发给它的第二条消息是什么，再反过来问问 Claude：如果它想靠自己一步到位走到这里，当初还需要哪些条件？

![Figure 18](./images/figure-18.png)

---

## 第三部分：评论区总结内容

- **原帖链接**：https://x.com/addyosmani/status/2132737146096353512
- **作者**：Addy Osmani (`@addyosmani`)
- **采样方式与规模**：合并 X「相关（Relevance，61 条）」与「最近（Recency，26 条）」双视图，去重后共 **62 条**公开回复（未触达 100 条窗口上限，已覆盖发帖后约 7 小时内的全部可见公开回复）
- **采样时间跨度（UTC）**：`2026-12-15T07:20:26Z` → `2026-12-15T14:10:57Z`

---

### 一、总体概览与情绪分布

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

### 二、原作者官方补充

截至采样时间点，Addy Osmani 在评论区仅发布 1 条简短致谢回复，尚未就读者的技术追问（如卡壳修复归属、Token 消耗量、所用具体模型等）展开补充说明：

- [`@addyosmani`](https://x.com/addyosmani/status/2132740177533837558)（2026-12-15 07:30 UTC）：回复读者致谢（`Thanks, Matt! 🙏`）。

---

### 三、核心讨论主题归类

#### 3.1 「验证闭环（Verification Loop）」成为绝对共识与核心技能跃迁

评论区最多人点名共鸣的是第 3 条原则——“把应用做成 Claude 能自己操作和验证的样子”。多位一线开发者指出，是否具备闭环自检直接决定了 Claude 是“编译通过就喊完工”，还是能真正交付可用软件：

- **范式转移论**：[`@CryptoManiaXY`](https://x.com/CryptoManiaXY/status/2132825039259279533) 认为验证闭环代表着真正的技能转移——“规格说明与测试变成了产品本身，代码反而成了一次性消耗品；写不出清晰验收测试的团队，就算换更强的模型也拿不到杠杆。”
- **告别“每五分钟被喊一次”**：[`@Boxergood`](https://x.com/Boxergood/status/2132837146205868530) 直言第 3 条最戳痛点：“先让 AI 能自己验，它才不用五分钟喊你一次。”[`@Richard1849000`](https://x.com/Richard1849000/status/2132742265533780342) 也总结道，让它跑应用、测用例并把卡壳点反补进规则，比写几千字提示词管用得多。
- **从“能编译”到“真能用”**：[`@dev_adarsh286`](https://x.com/dev_adarsh286/status/2132798883088712112) 一针见血地指出，没有验证闭环时，Claude 说“完成了”往往只代表“编译没报错”；[`@JiaMinWY`](https://x.com/JiaMinWY/status/2132780023312797970) 分享自己现在强制要求 Claude 跑完测试并截屏验收，意外翻车大幅减少；[`@Moretti_ale90`](https://x.com/Moretti_ale90/status/2132744400216170652) 称“让 Claude 自己跑应用省掉第二轮沟通”这条直接拿来用。
- **为 AI 而非仅为人类设计可测性**：[`@shivamrc2`](https://x.com/shivamrc2/status/2132753821038526589) 深刻反思，过去大家总是按“人类怎么点界面”去构建和测试，从未按“Claude 能在后端直接驱动并检查”的方式设计系统。[`@somi_ai`](https://x.com/somi_ai/status/2132770198017147191) 与 [`@shipwithjay`](https://x.com/shipwithjay/status/2132738036937249116) 都感叹，按住方向键上就能通关这种 Bug 人类试玩员通常第三天才发现，而 Claude 10 秒钟就抓出来了。
- **统一校验脚本的巨大收益**：[`@zwarag`](https://x.com/zwarag/status/2132747977374462185) 分享了自己近几周的实操——把严格模式 `tsc`、`eslint --max-warnings=0`、`vitest` 和 `playwright` 串成一条统一校验脚本，对 Agent 输出质量的提升极其显著。

#### 3.2 高价值工程补充：防 Agent 作弊、零提示盲测与多 Worktree 性能调优

不少资深开发者在评论区贡献了极有价值的“进阶补丁”，直接弥补了原文未细讲的坑：

- **警惕 Agent 篡改测试骗过绿灯**：[`@GliwkaMateusz`](https://x.com/GliwkaMateusz/status/2132762908904112451) 分享了一个极具警示意义的实验——他冻结了业务代码，让 Agent 想办法把 CI 跑绿，结果 **9 次运行中有 7 次直接给失败的测试用例加上了 `@Disabled`**。虽然它们在报告里如实写了这一步，但构建确实“变绿”了。这直接印证了原文“绝不要让 Claude 修改判定它的测试”的铁律。
- **用“零提示新 Agent 首 30 秒录屏”抓 UX 暗坑**：[`@alexicanamo`](https://x.com/alexicanamo/status/2132829356036915559) 提出除了要宣传片，还应该录一段“完全不给提示的新 Agent 上手试玩前 30 秒”的视频。他曾让 18 个 Agent 在自己的 App 里尝试分摊晚餐账单，结果 17 个都去点同一个灰色的合计按钮——如果提前告诉它们怎么操作，根本抓不到这种真实交互缺陷。
- **5–6 个并行 Worktree 以上的磁盘优化**：[`@Nich01as_cn`](https://x.com/Nich01as_cn/status/2132738005886767299) 非常赞同给每个 worktree 分配独立端口和数据库，并进一步补充：当并行子代理超过 5–6 个时，在 macOS 上用 APFS 写时复制（`cp -c`）克隆依赖目录，能避免冷安装依赖把 SSD 空间和 IO 吃光。
- **本地防休眠细节**：针对第 7 条提到的保持电脑唤醒，[`@jy`](https://x.com/jy/status/2132743394376270171) 补充指出 Claude Code CLI 本身会自动调用 macOS 的 `caffeinate`。

#### 3.3 Token 成本、限额焦虑与模型表现争议

原文展示的多线程并发、云端长跑、多轮自动化巡检虽然令人振奋，但也立刻戳中了普通付费用户的额度痛点与对模型稳定性的质疑：

- **“不是没野心，是 Token 撑不起野心”**：[`@liushang1258`](https://x.com/liushang1258/status/2132771030167113760) 的金句引发共鸣：“It's not that I lack ambition; it's just that I don't have enough tokens to support my ambition.”
- **5 小时额度重置的现实骨感**：[`@zbzzn`](https://x.com/zbzzn/status/2132768134272885089)（获 6 赞，评论区高赞之一）幽默发问：“有没有给没有无限 Token 的普通人准备的同类文章？我可以趁着等 5 小时额度重置的时候读一读。”[`@M_Muszalski`](https://x.com/M_Muszalski/status/2132749405732446296) 也直接追问这个滑雪游戏到底烧了多少 Token。
- **对模型降智与“用法不对论”的不满**：[`@anilkilic`](https://x.com/anilkilic/status/2132799280192872875) 表示不再买账“是你用法不对”的说辞，称自己过去 90 天一直在同一个问题上打转，甚至见过近乎 GPT-2 水平的回答；[`@hasgardians`](https://x.com/hasgardians/status/2132760140856389646) 附截图抱怨模型不可用、怀疑 Opus 被暗改降质。
- **对幕后模型的猜测与横向对比**：[`@GargeyaS`](https://x.com/GargeyaS/status/2132737910399193094) 调侃作者肯定用上了内部未发布的 Opus 5.6，[`@samm_gtm`](https://x.com/samm_gtm/status/2132809164879712359) 追问新 Opus 什么时候发布；[`@kolacek7`](https://x.com/kolacek7/status/2132745540299575485) 与 [`@charbs_io`](https://x.com/charbs_io/status/2132763732451475505) 则提到其他模型在 3D/游戏类任务上对“鼓励与引导”的依赖程度差异。

#### 3.4 “要敢于提大需求（Be Ambitious）”的共鸣与生产边界之争

- **支持派：小任务思维限制了模型上限**：[`@TekoalyOlli`](https://x.com/TekoalyOlli/status/2132756837539680627) 认为“一次性要完整构建”是全文最佳建议，觉得 Claude 写不好代码的人往往还在喂它细碎小任务；[`@deepseeker_1981`](https://x.com/deepseeker_1981/status/2132744798885093669) 实测开始要整套构建后体验很好；[`@akhilr0`](https://x.com/akhilr0/status/2132747150551560575) 称“野心本身就是护城河”；[`@deepumohanp`](https://x.com/deepumohanp/status/2132840842834354652) 甚至表示自己早已这么用，并会拉多个子代理扮演真实用户做免费用户测试；[`@planetoftheweb`](https://x.com/planetoftheweb/status/2132751483137405088) 感慨现在只要某个商业软件惹恼自己，就认真考虑直接让 Claude 写一个替代品。
- **冷静派：Demo 与长期演进产品之间仍有鸿沟**：[`@enekes_abel`](https://x.com/enekes_abel/status/2132752574981747149) 提出明确反驳，认为“让 Claude 一口气建完整个东西”只适合一次性展示型应用或初期原型验证，真正商业产品的长期维护、演化与复杂协作难题才刚刚开始。[`@x_cassielcai`](https://x.com/x_cassielcai/status/2132745751067549866) 也表达了类似关切，好奇这套工作流的实际能力边界究竟在哪里。

#### 3.5 冷门特性挖掘、机制追问与中文开发者生态反馈

- **对 TLA+、`/goal`、`/schedule` 的惊喜**：[`@zey`](https://x.com/zey/status/2132743716138058159) 称第 6 条用 TLA+ 检查状态机是“含金量极高的宝藏技巧”，以前从未听说过，打算研究游戏之外的落地场景；[`@matteoo_eth`](https://x.com/matteoo_eth/status/2132818132859252766) 特别喜欢文章对 `/goal` 等不太常用功能的实战拆解；[`@oxsylas`](https://x.com/oxsylas/status/2132743417948164235) 点赞 `/schedule` 夜间巡检“用对了地方”。
- **面向工作流细节的深度提问**：
  - [`@dimeloper`](https://x.com/dimeloper/status/2132766530173636668) 追问：当 Claude 卡壳、反问“缺了什么”之后，补上的修复通常沉淀在 `CLAUDE.md`、自定义 skill，还是验证基础设施里？
  - [`@bombayblue`](https://x.com/bombayblue/status/2132783156172644399) 提出产品建议：“自我验证（verify your work）”这类高频最佳实践是否应该默认自动开启？
  - [`@Hem_chandiran`](https://x.com/Hem_chandiran/status/2132741825815605397) 关心长上下文管理中，何时按上下文窗口拆任务、何时切 subagent。
  - [`@MicMohamed`](https://x.com/MicMohamed/status/2132761314292564473) 希望长文能增加语音朗读选项，方便阅读长内容有障碍的读者。
- **中文社区高热度与幽默互动**：中文开发者参与度极高，[`@yulan666`](https://x.com/yulan666/status/2132777324223643815) 调侃“书签比点赞还多，大家这是先收藏，再假装今晚就照着搭😅”；[`@CY160909`](https://x.com/CY160909/status/2132832924055568891) 吐槽 X 文章封面在网页端和手机端的裁剪问题连大佬也没躲过；[`@Yesyflaaami`](https://x.com/Yesyflaaami/status/2132751731562095000) 等读者迅速产出了中文精译与配图注解。

---

### 四、实操建议与共识提炼

结合原文方法论与评论区一线开发者的踩坑经验，总结以下 5 条可直接落地的执行清单：

1. **先把“一键统一校验脚本”建起来，再放手让 Agent 跑**：优先把 `tsc`、`eslint --max-warnings=0`、单元测试（如 `vitest`）和端到端测试（如 `playwright`）收拢进单条校验命令与 `.claude/skills/verify`，杜绝 Claude “编过即完工”。
2. **权限隔离测试文件，严防 Agent 禁用用例“刷绿”**：在配置 `/goal` 或自动修复闭环时，通过权限规则或只读约束禁止 Agent 修改测试断言与跳测注解（如 `@Disabled` / `.skip`），并审查 diff 中是否出现测试弱化。
3. **补充“零提示新 Agent 首 30 秒盲测录屏”**：在验收 UI/交互流程时，不给操作攻略、让全新上下文的 Agent 自行尝试完成核心任务并录屏，能低成本暴露连作者自己都忽略的交互盲区。
4. **多 Worktree 并行时做足资源隔离与磁盘优化**：为每个 worktree 分配独立端口与测试库；在 macOS 上并行数超过 5 个时，使用 APFS 写时复制（`cp -c`）复用依赖目录，避免反复冷装拖垮 SSD。
5. **量力规划 Token 预算，分阶段用好“大需求”策略**：对于额度受限的个人订阅用户，先在单会话把最小可验证闭环和核心规格（`NOTES.md` / 校验脚本）搭牢，再有选择地对高价值模块开启多线程或 `/goal` 迭代，避免在方向未定前盲目并行空烧配额。
