# 验证工程入门：在 Agent 时代打造高速可信的自动化反馈闭环（概要总结 · 全文翻译 · 评论洞察）

> **英文原标题**：intro to verification engineering
> **作者**：Szymon Rybczak（`@SzymonRybczak`）
> **发布时间**：2026-12-10T15:22:33.004Z
> **原文链接**：https://x.com/SzymonRybczak/status/2131046918667030686
> **配套本地文件**：[英文原稿](./intro-to-verification-engineering.md) ｜ [独立评论区报告](./comments-summary.md)

![Cover](./images/cover.png)

---

## 第一部分：整篇文章概要总结

### 1.1 一句话定位
当 AI 编码 Agent 已经能以极高速度写出大量代码时，软件研发的真正瓶颈已从“写代码”转移到“确认代码真的能用”；**验证工程（Verification Engineering）**的本质，就是把人类反复人工点测与纠错的动作沉淀为**可信、本地高速、信号可操作**的自动化反馈闭环，让 Agent 在人类看 diff 之前就能自我验证与修复。

### 1.2 核心观点
1. **不要沦为 Agent 的专职手工 QA**：缺少自动化验证层时，人类只能不断打开预览环境、手动点测、截图、把报错粘回对话让 Agent 修；每多开一个 Agent，这种人工负担就会线性放大。
2. **传统手工脚本 E2E 跟不上 Agent 的迭代速度**：面向缓慢人工研发节奏编写的脆弱选择器脚本，在 Agent 高频改代码、改 UI 的节奏下极易因无关变动误报，最终导致团队陷入无止境修脚本或彻底放弃信任测试套件。
3. **验证不是事后验收，而是 Agent 开发中的反馈闭环**：静态分析（类型 + Lint）捕捉代码级错误，端到端（E2E）测试验证真实用户体验；让 Agent 自己跑验证并读取清晰报错，就能在提交审阅前自主迭代修复。
4. **面向 Agent 的验证必须满足三大铁律**：
   - **可信（Trustworthy）**：不稳定的 flaky 测试比没有测试更糟——面对误报，Agent 会为了消红而擅自改坏原本正常的代码。
   - **快速且可本地运行（Fast and local）**：开发当下就能在本地只跑受影响链路（先类型和 Lint，再聚焦相关用户流程），全量回归留给 CI。
   - **可操作的报错信号（Actionable signal）**：不能只抛出一句模糊的 `Timeout waiting for #submit-btn`，而要给出失败步骤、当前屏幕状态与完整调试 Trace。
5. **用“确定性 + Agentic 混合测试 + 回放缓存”破解矛盾**：作者团队打造的开源工具 `e2e` 在同一条用例里混合使用确定性步骤（如稳定的注册页）、目标驱动的 `agent.act()`（如高频改版的引导流程）和确定性结果断言（`expect`），再通过 Replay Cache 缓存成功动作以消除重复调用模型的耗时和 Token 成本，并通过 Skill / MCP 原生接入 Claude Code、Codex、Cursor。

### 1.3 方法论：验证工程反馈闭环与混合 E2E 架构

```mermaid
flowchart LR
    Code["Agent 编写 / 修改代码"] --> Static["第一层：静态分析<br/>类型检查 + Lint 规则"]
    Static -->|发现代码级错误| Code
    Static -->|通过| E2E["第二层：本地聚焦 E2E 验证"]
    subgraph Hybrid["混合测试结构（e2e）"]
        D1["确定性步骤<br/>稳定核心流程（如注册）"] --> A1["Agentic 步骤 + Replay Cache<br/>高频变动流程（如引导页）"]
        A1 --> D2["确定性断言 expect()<br/>锚定最终业务结果"]
    end
    E2E --> Hybrid
    Hybrid -->|失败：精确步骤 + 屏幕状态 + Trace| Code
    Hybrid -->|全部绿灯| Review["人类专注产品决策与高价值 Diff 评审"]
```

| 验证闭环三要素 | 传统 E2E 常见痛点 | `e2e` 的工程解法 |
| --- | --- | --- |
| **1. 可信度（Trustworthy）** | UI 布局微调导致选择器批量误报，flaky 测试诱使 Agent 乱改正常代码 | 在同一条测试中混合确定性操作、目标驱动的 `agent.act()` 与确定性 `expect()` 断言 |
| **2. 速度与本地性（Fast & Local）** | 全量套件慢、只能扔进远端 CI；纯 AI 测试每步调模型既慢又烧 Token | 测试放仓库本地随改随跑；**Replay Cache** 缓存已验证动作，命中时零模型调用直接回放 |
| **3. 可操作信号（Actionable Signal）** | 仅输出 `Timeout waiting for #submit-btn`，迫使 Agent 盲猜 | 直接返回失败步骤、页面视觉状态与可调试 Trace，并通过 Skill/MCP 暴露给编码 Agent |

### 1.4 关键启示与实操避坑
- **先打地基再谈 Agentic 测试**：文中与评论区均印证了同一条底线——严格类型系统、Lint 规则、干净的 CI 流水线，以及稳定的测试环境与数据隔离（评论区 `@sarunas_urbelis` 特别提醒）是所有自动化验证的前提。
- **杜绝“带病运行”的 flaky 测试**：一旦发现误报率高的用例，宁可隔离修复也不要放任它留在 Agent 的反馈闭环里，否则 Agent 极易出现“为了过测试破坏正常逻辑”的逆向优化。
- **从小切口落地**：无需一次性重写全部测试；从最关键的 1 条核心用户链路（如注册 → 引导 → 进工作台）起步，配合 `npx e2e init` 或同类本地 E2E 工具跑通“改代码 → 自检 → 补回归测试”的同一 diff 闭环。

---

## 第二部分：文章中文全文翻译

# 验证工程入门

大家现在都在谈论“验证（verification）”，都在说我们如今人人都是“验证工程师（verification engineers）”。这到底意味着什么？

现在的模型已经足够强大，写代码不再是瓶颈。Agent 写代码的速度快得惊人，于是真正的难题转移到了别处：**如何确认它们造出来的东西真的能正常工作**。

正因如此，一个清晰、稳固的工程底座比以往任何时候都更加重要：干净的代码库、Lint 规则、类型系统、测试、CI，以及写给 Agent 的高质量行为规范。

> **引用推文 — lauren（`@poteto`），10 月 17 日：**
> 如何让你更放心地信任 Agent 的工作？把这篇帖子或链接复制下来，直接发给你的 `@bot` 或 Agent！
>
> 1. 代码库改进：说白了就是扎实的软件工程——更好的架构、更强的类型与不变量、清晰的边界。Agent 非常喜欢模仿现有代码风格，并且会顺着……

静态分析无需运行应用即可检查代码：类型系统和 Lint 规则就属于这一层。端到端（End-to-end）测试则直接运行并检验真实应用。两者共同构成了验证体系，各自捕获不同类型的错误。

## 别沦为 Agent 的专职手工 QA

如果没有一层真正的自动化验证，人工评审（human review）就会迅速成为瓶颈。你最终会陷入这样的循环：打开预览部署环境、手动把应用点一遍、截张图、再把报错粘贴回聊天框，附上一句“修一下这个”。

而且你每多启用一个 Agent，这种手工活就会随之成倍增长。所谓验证工程，就是把那些反复出现的人工纠错动作，转化为 Agent 自己就能执行的自动化检查，从而把你的时间解放出来，去专注那些真正需要人类判断力的产品决策与代码评审。

## 传统测试跟不上 Agent 的开发速度

绝大多数端到端测试工具，都是为一个节奏更慢的世界设计的。当 Agent 源源不断地交付代码变更时，代码体量和 UI 变动频率都太高了，根本无力维护一套脆弱的、纯手工编写的测试脚本。

只要稍微调一下页面布局，或者改一下交互流程，写死的脚本测试就会因为完全不相干的原因报错。团队要么把所有时间都耗在不停修复选择器（selectors）上，要么干脆彻底不再信任这套测试。

## 验证本身就是反馈闭环

验证的价值，在于当编码 Agent 还在推进改动的过程中，就及时给它提供反馈。

反馈闭环越优秀，Agent 获得的信号就越清晰。类型检查和 Linter 能拦住代码层面的失误；端到端测试则能告诉 Agent，这个应用对真实用户来说到底能不能正常跑通。当 Agent 能够自己运行这些检查并亲眼看到哪里坏了，它就能在人类看到 diff 之前，先完成自我迭代与修复。

要让这个闭环真正运转起来，你的验证检查必须满足三个条件：

- 1️⃣ **可信（Trustworthy）。** 对 Agent 来说，一条时好时坏的 flaky 测试比根本没有测试更糟糕。面对虚假的失败报错，Agent 会毫不犹豫地开始乱改原本正常的代码，只为了把那个刺眼的红叉消掉。
- 2️⃣ **快速且可本地运行（Fast and local）。** 你的 Agent 应当能在做改动的过程中，直接在本地跑起相关检查。先跑类型检查和 Lint，再测受影响的用户流程。端到端测试耗时相对较长，因此本地运行要保持聚焦，把更大范围的覆盖交给 CI。
- 3️⃣ **可操作的信号（Actionable signal）。** 一句光秃秃的 `Timeout waiting for #submit-btn` 只会逼着 Agent 去瞎猜。把具体失败的步骤、当时的屏幕状态以及完整的追踪记录（trace）呈现出来，才能让它拿到定位真实 bug 所需的全部信息。

## 我们如何用 e2e 解决这一问题

我们正是围绕上述三项核心要求构建了 `e2e`。

**1️⃣ 可信：在同一条测试里同时融合确定性与 Agent 能力**

在 [@e2e](https://x.com/e2e) 为 Agent 打造工具的过程中，我们学到了一件关键的事：有些测试环节需要完全确定性，而有些环节则需要具备 Agent 自主适应能力（agentic）。

我最喜欢的例子是“注册（sign-up）”与“新手引导（onboarding）”的对比。注册流程很少变动，用确定性测试堪称完美；而新手引导为了不断优化转化率几乎天天在变，这种地方你就需要一个能自主适应变化的 Agent。

借助 `e2e`，两者可以共存于同一条测试中：

```ts
import { test, expect } from "e2e";

test("new user signs up and finishes onboarding", async ({ app, screen, agent }) => {
  await app.open("/signup");

  // 确定性步骤：注册流程很少变动
  await screen.getByLabel("Email").fill("ada@example.com");
  await screen.getByLabel("Password").fill("correct-horse-battery");
  await screen.getByRole("button", "Sign up").tap();

  // Agentic 步骤：新手引导流程经常变动
  await agent.act("complete onboarding for a small engineering team");

  // 确定性断言：牢牢锚定最终预期结果
  await expect(screen.getByRole("heading", "Dashboard")).toBeVisible();
});
```

因为 `agent.act()` 是沿着目标前进，而不是死盯硬编码的选择器，所以每次新手引导改版时你都不会再撞上一堆误报。同时，由于最后的 `expect()` 依然是严格确定性的，一次绿灯通过就能实打实地证明用户确实成功到达了控制台（Dashboard）。

2️⃣ **快速且本地运行：紧邻代码的缓存回放机制**

这些测试就放在你的代码仓库里，无论是在本地开发机还是在 CI 中，都用同一条命令运行。开发过程中，你和你的编码 Agent 只需针对当前正在改动的流程跑对应的那一条测试即可。

只要后续检查确认结果无误，[回放缓存（replay cache）](https://e2e.com/docs/cache)就会把通过的 `agent.act()` 步骤所执行的操作序列保存下来。下次命中缓存时，该步骤会直接回放这些动作而无需调用大模型，大幅降低重复运行的耗时与 Token 成本。整个应用流程依然会被真实执行；一旦出现缓存未命中或回放失败，Agent 会自动重新接管。此外，基于 Agent 的断言（Agentic assertions）每次也都会实时执行。

**3️⃣ 可操作的信号：专为编码 Agent 而生**

当测试失败时，`e2e` 会为你和你的 Agent 提供精确的失败步骤、屏幕状态以及[用于排查故障的完整追踪记录（trace）](https://e2e.com/docs/debugging)。通过 `e2e` 提供的 [Skill 与 MCP 服务器](https://e2e.com/docs/coding-agents)，Claude Code、Codex 或 Cursor 等工具都能自己运行测试套件，在改完代码后直接打开应用检查（或在提交 PR 前执行 `e2e explore` 探索排查），并在同一个 diff 里顺手补上回归测试。

而要让这些基础设施被广泛采用，它们必须做到简单易用且开源，这样大家才能在其之上继续搭建，并顺畅接入各自的 Agent、软件工厂（software factories）与工作流。

## 从哪里开始

先从你早已熟悉的基本功做起：严格的类型系统、Lint 规则，以及干净利落的 CI 流水线。接着在你的应用里挑出一条最核心的用户流程，用下面这条命令开始，或者直接把[快速上手文档（quickstart page）](https://e2e.com/docs/quickstart)丢给你的 Agent：

```bash
npx e2e init
```

*原文首发于* [*e2e.com/blog/intro-to-verification-engineering*](https://e2e.com/blog/intro-to-verification-engineering)

---

## 第三部分：评论区总结内容

- **原帖链接**：https://x.com/SzymonRybczak/status/2131046918667030686
- **原作者**：Szymon Rybczak（`@SzymonRybczak`）
- **采样视图与数量**：抓取「相关（Relevance）」视图原始条目 8 条；因本帖真实回复不足 20 条，自动跳过「最近（Recency）」视图。经核查剔除 X 底部「发现更多（Discover more）」推荐流混入的 4 条非本帖推文后，**本帖真实有效公开评论共 4 条**（未触达 100 条窗口上限）。
- **有效评论时间跨度（UTC）**：`2026-12-10T15:24:30Z` → `2026-12-10T18:05:34Z`

---

### 一、总体概览与情绪分布

**一句话核心结论**：评论区整体讨论理性克制，读者既认可“验证工程（Verification Engineering）”作为 Agent 时代新方向与潜在新岗位的趋势，也有一线工程师尖锐指出：现代 Web 端到端测试不稳定的真正元凶往往不是“选择器频繁失效”，而是**测试环境搭建、基础设施与可测试性**本身。

#### 精确分类统计（本帖真实回复共 4 条）

| 分类 | 条数 | 占比 | 说明 |
| --- | ---: | ---: | --- |
| 实质人类讨论 | 2 | 50.0% | 包含 1 条工程痛点反方质疑、1 条行业岗位趋势追问 |
| 原作者回复 | 1 | 25.0% | 作者对读者称赞礼貌致谢 |
| 简短赞叹 / 打卡 | 1 | 25.0% | 简短好评反馈 |
| AI Bot 召唤指令 | 0 | 0.0% | — |
| 疑似引流 / 广告（已剔除） | 0 | 0.0% | — |

> **采样降噪说明**：原始页面滚动至评论底部时，X 自动追加渲染了 4 条「发现更多（Discover more）」推荐流帖子（分别来自 `@thdxr`、`@anomalyco`、`@rauchg`、`@diegohaz`，部分发布时间早于主帖或主题为 CSS 技巧），均已从本帖回复统计中剔除，避免污染讨论分析。

```mermaid
flowchart LR
    Total["本帖真实评论：4 条"] --> Substantive["实质人类讨论：2 条 (50%)"]
    Total --> Author["原作者回复：1 条 (25%)"]
    Total --> Short["简短赞叹：1 条 (25%)"]
    Total --> Bot["AI Bot 召唤：0 条"]
    Total --> Spam["疑似广告：0 条"]
```

---

### 二、原作者官方补充

- **Szymon Rybczak（`@SzymonRybczak`）**（[原评链接](https://x.com/SzymonRybczak/status/2131047666822038009)）在回复读者好评时简短致谢：*“thx!!”*。截至采集时，作者尚未就工程稳定性的质疑评论发表进一步技术回复。

---

### 三、核心讨论主题归类

#### 1. 核心技术质疑：E2E 脆弱性的根源是“选择器”，还是“环境与可测试性”？
- **Sarunas Urbelis（`@sarunas_urbelis`）**（[原评链接](https://x.com/sarunas_urbelis/status/2131077563879485874)）肯定文章整体质量，但直接对文中“传统脚本测试因 UI 变更导致天天修选择器”的痛点假设提出质疑：*“Good stuff. I am still not sure if ‘fixing the selectors all the time’ is a real problem in modern web. Env setup, infra and testability is a much wider issue which destroys stability imho”*（好文章。但我仍不确定“不停修选择器”在现代 Web 开发中是否真是最核心的问题。在我看来，环境搭建、基础设施以及应用本身的可测试性才是破坏测试稳定性、波及面更广的问题。）
- **解读**：这条反馈切中了现实工程痛点。现代测试框架（如 Playwright 的语义定位器）已经很大程度缓解了脆弱选择器问题；真正导致 E2E 测试成为 flaky 噩梦的，往往是测试数据隔离、外部依赖 Mock、异步状态竞态以及本地与 CI 环境不一致。这也意味着“Agentic 操作”只是解题的一半，底层环境确定性依然不可或缺。

#### 2. 行业趋势追问：「验证工程师」会成为新的专门岗位吗？
- **Aditya Deshlahre（`@adityadeshlahre`）**（[原评链接](https://x.com/adityadeshlahre/status/2131087944534700383)）敏锐追问：*“Interesting! New role in Tech?”*（很有意思！这是科技行业的新岗位吗？）
- **解读**：呼应了文章开篇“we're all verification engineers now”的观察——随着 AI 接管大量编码实现，传统研发与 QA 之间的界限正在重塑，建设高速、可信、面向 Agent 的自动化验证闭环，正成为软件工程师的新核心职责甚至细分专业方向。

#### 3. 读者正向认可
- **@ceefryingpan**（[原评链接](https://x.com/ceefryingpan/status/2131047411183186116)）在文章发布仅 2 分钟后即留言称赞 *“great article!”*，获得作者本人致谢。

---

### 四、实操建议与共识提炼

1. **不要把 Agentic E2E 当成环境治理的银弹**：引入类似 `e2e` 的混合确定性 + Agentic 测试框架前，必须先夯实测试环境隔离、种子数据复位、接口依赖可控与可测试性设计，否则 Agent 同样会被环境抖动拖入误修正常代码的死循环。
2. **用“确定性锚点 + 目标驱动步骤”平衡维护成本与可信度**：高频改动的业务流程（如引导页、转化漏斗）适合用目标驱动步骤降低维护成本，但关键验收断言（如核心数据落库、页面状态达标）必须保留严格的确定性校验。
3. **尽早把验证闭环本地化**：无论是传统测试还是新工具链，让编码 Agent 能在本地以低延迟运行聚焦验证并获取清晰 trace，比把所有问题推到 CI 阶段或人工点点点收益高得多。
