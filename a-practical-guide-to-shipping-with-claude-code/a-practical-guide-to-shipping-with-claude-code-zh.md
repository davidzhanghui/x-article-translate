# 使用 Claude Code 高效交付的实战指南（概要总结 · 全文翻译 · 评论洞察）

> **英文原标题**：A practical guide to shipping with Claude Code  
> **作者**：Addy Osmani (`@addyosmani`，Claude Code 团队)  
> **发布时间**：2026-11-25 (`2026-11-25T07:30:08.000Z`)  
> **原文链接**：https://x.com/addyosmani/status/2125492213903978917 （官方博客版：https://claude.dev/blog/the-work-after-you-open-a-pr/）  
> **配套本地文件**：[英文原稿](./a-practical-guide-to-shipping-with-claude-code.md) ｜ [独立评论区报告](./comments-summary.md)

![Cover](./images/cover.jpg)

---

## 第一部分：整篇文章概要总结

### 1.1 一句话定位

这篇实战指南基于 Addy Osmani 在 Claude Code 团队的一线实践，系统阐述了如何利用 **Claude Ship**（包含 **Code Review**、**PR Steward**、**Claude Approvals** 三个 Agent，以及本地命令 `/code-review`、`/ship`、`/steward`），把开发者从「提交 PR 之后」的 CI 失败、评审意见修改、合并冲突等碎片化收尾工作中解放出来，并在保障安全与预算的前提下，从**个人试用**逐步演进到**团队级策略化落地**。

---

### 1.2 核心观点

1. **PR 之后的收尾工作，才是真正破坏心流的隐形黑洞**：提交 PR 后，CI 挂掉、审查返回 6 条意见、主分支合并引发冲突——每件都是小事，但每次都会强行把开发者拉出深度工作状态。把这类跟进交给 Agent，开发者回头看时 PR 往往已经完成了一轮修复。
2. **开发者仍是流程架构师与最终责任人**：AI 负责执行重复的检查与修补，但“做什么、怎么做、达到什么标准才能合入”永远由人定义。Claude Code 团队有一条硬原则：**谁调用了 Agent，谁就对这次变更负全责，视同自己亲手敲的代码**。
3. **三位一体的 Post-PR 分工与权限隔离**：
   - **Code Review（已正式发布）**：多视角深度审查 PR 并进行对抗性验证，发现问题并分类评论。
   - **PR Steward（Beta）**：死盯 PR 让其保持绿色（修 CI、解冲突、改 review 意见），**明确禁止其审批或合并 PR**。
   - **Claude Approvals（Beta）**：像“更聪明的 `CODEOWNERS`”，依据仓库内的 `.claude/approvals.yml` 策略决定 Routine 变更是否可由 Claude 审批、高风险路径是否强制多人/非作者人工把关。
4. **先观察、后强制，以规则文件沉淀组织经验**：不要一上来就开自动审批。先用 `observe`（观察）模式跑 1–2 周，对照真实人工审查结果校准误报与漏报；同时用“**至少在 2 个 PR 中重复出现才沉淀为规则**”的门槛，将重复的评审意见、环境启动步骤和 PR 维护规范版本化地写进仓库。
5. **严守安全边界与防死循环底线**：
   - 单个问题最多自动 push **3 次**，超过即停手并向作者升级上报（3 轮不过通常意味着思路错了）；
   - 绝不自动提交敏感文件或规则文件（`CLAUDE.md`、`REVIEW.md`、`.claude/`、`.github/` 等）；
   - 本地 `watch` 只能在**信任全部可合入主分支成员**的仓库中开启。

---

### 1.3 方法论：三阶段渐进式落地路径

```mermaid
flowchart TD
    subgraph S1["阶段一：个人 PR 试用（无需管理员权限）"]
        A1["1. /code-review<br/>推送前本地预审，摸清能力与误报"] --> A2["2. /ship<br/>一键提交、建 PR、审查修复并启动本地 watch"]
        A2 --> A3["3. /steward<br/>接管已有 PR 的红灯检查、冲突与评论"]
    end

    subgraph S2["阶段二：仓库级知识沉淀（写进 Git 由人审合并）"]
        B1["重复 Review 意见<br/>→ CLAUDE.md / REVIEW.md"]
        B2["重复启动与验证步骤<br/>→ .claude/skills/verify/SKILL.md"]
        B3["重复 PR 维护习惯<br/>→ .claude/skills/steward/SKILL.md"]
    end

    subgraph S3["阶段三：团队级受控推广（与管理员协同）"]
        C1["单仓试点：定预算 + 保护默认分支<br/>+ 开 Code Review + 手动模式 PR Steward"] --> C2["合入 observe 模式 approvals.yml<br/>仅记录决策、不执行审批（监控 1-2 周）"]
        C2 --> C3["先锁高风险路径（无 override）<br/>再移除 observe、重跑检查、设为必需项"]
    end

    S1 --> S2 --> S3
```

| 阶段 | 核心动作 | 关键产出物 | 安全护栏 |
| :--- | :--- | :--- | :--- |
| **个人 PR** | `/code-review` → `/ship` → `/steward` | 对 Agent 准确度、Token 消耗的体感认知 | `git status` 先检视；独立 worktree 跑 watch；最多 push 3 次 |
| **仓库沉淀** | 同一模式重复 ≥ 2 个 PR 后提炼规则 | `REVIEW.md`、`verify/SKILL.md`、`steward/SKILL.md` | 规则文件变更必须人工提交与审批，按 CI 变更同等严格审查 |
| **团队推广** | 管理员开启云端 Agent + 策略灰度演进 | `.claude/approvals.yml` + 分支保护规则 | `observe` 模式先灰度；规则文件与 auth/billing/CI 强制人工把关 |

---

### 1.4 关键启示与实操避坑

#### 深层启发

1. **把“隐性工程品味”显性化为代码资产**：AI 时代，团队的核心壁垒不再只是会写代码，而是能把“什么算严重 Bug（Important）”“什么只是风格建议（Nit）”“如何端到端验证一个改动”“哪些目录绝不能放宽审批”写成清晰、可演进、可删减的仓库契约文件（`REVIEW.md` / `SKILL.md` / `approvals.yml`）。
2. **验证必须强制产出“可审计证据”**：`verify` Skill 中最具威力的一句话是 *“汇报你跑的步骤和看到的现象，没有这些不要报告成功”*——这是对抗 Agent 幻觉式“口头通过”的通用设计范式。
3. **“3 次上限”是人机协作的黄金熔断器**：不要放任 Agent 在错误方向上无限燃烧 Token 和污染提交历史，3 轮未解决果断升级给人，把人的注意力留给架构权衡与真正棘手的设计分歧。
4. **安全与审批的本质是“权限分离”**：能改代码的 Agent（PR Steward）绝不能审批合并；能审批的 Agent（Claude Approvals）绝不能修改审批规则本身；规则文件本身永远需要双人把关。

#### 高频踩坑速查

- **`/ship` 等价于 `git add -A`**：运行前务必先跑 `git status`，避免把临时文件误提交（公开仓库则不会代为提交）。
- **`--fix` 与 `/rewind`**：后台审查中 `--fix` 的修改可能无法被 `/rewind` 捕获，先 commit 最稳妥。
- **本地 watch 的供应链/本机命令风险**：watch 会在你本机合并主分支并跑测试，等于把本机执行权限间接暴露给了所有能往主分支合代码的人；且 watch 的提交绕过本地 git hooks，必须依赖 CI 和分支保护兜底。
- **策略文件的隐式计费陷阱**：一旦 `approvals.yml` 里通过 `advisory` 或 `override` 引用了 `claude/code_review`（哪怕仍在 `observe` 模式、甚至仓库关闭了 Code Review），每次 push 都会触发计费审查，上线前务必先与预算负责人对齐。

---

## 第二部分：文章中文全文翻译

# 使用 Claude Code 高效交付的实战指南

我们刚刚发布了 [Claude Ship](https://claude.com/resources/articles/introducing-claude-ship)，它可以帮你审查 Pull Request（PR）、动手修复问题，并按团队策略自动审批符合条件的 PR。你可能已经为这些步骤编写过自定义的 Skill 或工作流，但我们希望提供一种开箱即用的替代方案。这篇指南将结合我在 Claude Code 团队的一线经验，带你完整走一遍这套流程。

当你提交一个 Pull Request 后，通常还会冒出一堆跟进工作要做：

- CI 检查失败
- 代码审查返回了六条修改意见
- 主分支（`main`）合入新代码导致了合并冲突

这些全都是细碎的小任务，但每一件都会把你从专注的工作中强行拽出来。

在我们团队，这类收尾跟进通常都由 Agent 来做。比如，它可以主动接手审查者提出的问题进行修改，等作者回来查看时，PR 就已经先更新好一轮了。

就我的体验而言，这是一种更高效、也更令人愉悦的写代码方式。它最大限度地减少了上下文切换，让我能够一直保持在心流状态中。

我们之前在[这篇文章](https://claude.dev/blog/solving-code-review-at-anthropic/)里聊过 Claude Code 团队做代码审查的流程，也在[另一篇文章](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)中介绍过其底层的验证机制。

![Figure 1](./images/figure-01.png)

Claude Ship 面向的是在 GitHub 上协作、但本身没有仓库管理员权限的开发者或技术负责人（Tech Lead）。你现在就可以独自上手，只靠几条命令在自己的 PR 上试用，并把总结出来的经验沉淀成仓库里的文件，交由团队评审。只有当团队决定让 Agent 自动接管整个团队的 PR 时，才需要管理员介入。

你依然是整个流程的架构师——由你来定义要构建什么、如何构建，以及合入代码的标准门槛是什么。

![Figure 2](./images/figure-02.jpg)

## PR 之后的流程（The post-PR process）

在打开一个 PR 之后，你需要做三件事：发现问题、解决问题，以及最终决定这个变更能否合入。

**Claude Ship 由三个协同处理这些工作的 Agent 组成：Code Review、PR Steward（Beta）和 Claude Approvals（Beta）。**

**Code Review** 会从多个维度对照整个代码库，对 Pull Request 进行深度审查。它会收集发现的问题、对其进行对抗性验证、划分严重级别，然后将结果评论到 PR 上。

![Figure 3](./images/figure-03.png)

**PR Steward** 致力于让 PR 保持绿灯通过状态，但在设计上明确禁止审批或合并 Pull Request。一旦遇到 CI 检查失败、合并冲突，或是来自 Code Review、其他审查工具及团队成员的评审意见，它就会介入处理。每次推送（push）之后，它都会留言说明自己改了什么，以及如何撤销这次改动。

![Figure 4](./images/figure-04.jpg)

在此基础上，**Claude Approvals** 会执行团队写在仓库文件里的审批策略。只要策略允许，Claude 可以独立审批常规变更；遇到特定敏感场景，则可以要求更深入的人工签字确认。它用起来就像一个更聪明的 `CODEOWNERS` 文件。团队还可以让 Claude Approvals 在决策时综合多种信号，包括 Code Review 的审查结论，或者团队自己编写的分类器（classifier）。

![Figure 5](./images/figure-05.jpg)

目前 Code Review 已经正式发布（GA），另外两个处于 Beta 阶段。`/ship` 是你可以自己在 Claude Code 中运行的命令，用于在你自己的 PR 上体验 Claude Ship。最新版本的 Claude Code 已内置该命令，哪怕管理员还没有启用任何云端 Agent，你也能直接运行它。

你今天就可以将前两步部分自动化。而最后一步的决策权，则取决于你在分支保护规则中的设置，以及（如果团队采纳了的话）你编写的策略文件。以下是整个流程在 Claude Ship 三个 Agent 之间的分工拆解：

![Figure 6](./images/figure-06.jpg)

![Figure 7](./images/figure-07.jpg)

## 在你自己的 PR 上使用

**今天先从 `/code-review` 开始**

如果你读完这篇文章只打算做一件事，那就是：**在推送代码之前先审查你的分支**。此时抓出来的任何 Bug，都不太可能留到后面变成评审意见或 CI 报错，从而打断你的下一个任务。在 Claude Code 提示符下输入：

```bash
/code-review
```

它会检查你当前分支上的提交以及尚未提交的改动，专门寻找正确性方面的 Bug。以下几种常用变体值得记住：

```bash
/code-review high 1234       # 以 high 投入度审查 PR 1234
/code-review --fix           # 直接将审查发现的修复应用到工作区
/code-review --comment 1234  # 将审查结果评论到 PR 上
/code-review ultra           # 在云端运行更深度的审查
```

投入度（effort）范围从 `low` 到 `max`：`low` 只返回审查最有把握的问题，而更高的级别会给出更广泛的发现（其中也会包含一些把握没那么大的提示）。该命令会记住你上次使用的投入度级别，所以当变更的风险等级不同时，记得重新指定。

几点注意事项：

- 使用 `ultra` 模式时要格外留心：它在云端运行，需要登录 [claude.ai](https://claude.ai/)，并且可能会在你的套餐之外单独计费。试用前请先阅读 [ultrareview 文档](https://code.claude.com/docs/en/ultrareview)。
- 后台审查期间通过 `--fix` 做的编辑，可能无法被 `/rewind` 捕获。如果你想要轻松回退，请先做一次 commit。
- 本地的 `/code-review` 会读取你的 `CLAUDE.md` 文件，但**不会**读取 `REVIEW.md`。这一点在后面很重要。

你最先该做的事情，就是先跑几次 `/code-review`，摸清楚它擅长抓什么问题、又会在哪些地方出错。这些经验后面都会派上用场。

**在你的下一个 PR 上运行 `/ship`**

准备好之后，输入：

```bash
/ship
```

如果你的分支还没有对应的 PR，`/ship` 会按顺序执行以下操作：

1. 提交你尚未提交的更改。它的行为类似于运行 `git add -A`，因此会遵循你的 `.gitignore` 规则。如有需要，它会自动创建分支，并利用你的当前会话撰写提交信息。在真正提交前它会提醒你，按 `Esc` 即可中止。
2. 推送代码并以你的身份创建 PR。
3. 使用 `/code-review` 执行代码审查（除非该提交已经被 Code Review 审查过）。如果审查发现了问题，它会自动帮你修复那些它判定为有效的问题。
4. 持续盯守（watch）该 PR 最长 7 天。期间它会自动处理失败的检查、合并冲突和评审评论，一旦 PR 被合并或关闭就会自动退出。

第一步中 `/ship` 按 `git add -A` 提交待处理改动有时会让人措手不及，因此在执行 `/ship` 之前，务必先跑一下 `git status`。

该命令不会提交文件名看起来像密钥（secrets）的文件，也不会提交用于设定规则的文件，例如 `CLAUDE.md`、`REVIEW.md`，或者 `.claude/`、`.github/` 目录下的任何文件。这些文件需要你事先手动提交。

另外，如果你在**公开仓库（public repository）**中工作，该命令不会替你自动提交任何改动。你需要先手动提交所有待处理的变更才能继续；如果 PR 已经存在，它也不会自动把你工作区里未提交的改动包含进去。

**可选参数：指定投入度级别、PR 编号或 Bot**

```bash
/ship high            # 以 high 投入度运行
/ship 41              # 处理 41 号 Pull Request
/ship +my-lint-bot    # 同时读取 my-lint-bot 的评论
/ship stop            # 停止 watch 盯守
```

默认情况下，该命令只会读取你本人、拥有仓库写权限的成员，以及 Claude GitHub App 的评论。你可以用 `+名称` 的形式指定额外的机器人账号。一旦该机器人发表评论，Claude 会将其视作需要对照代码去核查的断言。

![Figure 8](./images/figure-08.jpg)

**让 Claude 替你盯守（watch）PR**

Claude 是**以你的身份、在你自己的机器上**盯守 PR 的，并且消耗你自己的额度。合上笔记本电脑就会让它中止，所以要保持会话开启并让机器处于唤醒状态。你还需要先登录 GitHub CLI（先运行 `gh auth login`），而且它只会盯守由你本人打开的 PR。

除了 [auto 模式](https://code.claude.com/docs/en/permission-modes) 之外，在任何其他权限模式下，[watch 盯守](https://code.claude.com/docs/en/ship-command#what-claude-does-during-a-watch)都会在每次需要确认时停下来等你响应。它在 `bypass-permissions` 模式下也不会运行 watch。另请注意：在 Windows 上，`/ship` 会创建 PR 并完成审查，但不会启动 watch。

请确保 watch 拥有独立的检出目录（checkout）。你需要让当前分支保持检出状态；如果你打算紧接着投入下一项任务，务必为其中一项使用单独的 `git worktree`。

如果 watch 启动失败，Claude 会解释原因，但仍然会完成 PR 审查。例如，如果你仓库的 `.claude/settings.json` 中对 `Bash` 配置了 `PreToolUse` 或 `PermissionRequest` hook，就无法运行 watch。

此外，watch 在你离开期间会持续消耗模型轮次（turns），因此会计入你的套餐用量或 API 账单。第一次使用时，最好待在电脑旁边观察一下，确认消耗符合预期。

**只在你完全信任的仓库上运行 watch**

watch 在必要时会将基线分支（base branch）合并进你的分支，然后运行诸如测试之类的命令。换句话说，任何有权限往基线分支合入代码的人，实际上都有能力在 watch 期间往你的电脑上执行命令。**请务必只在你信任所有能向基线分支合入代码之人的仓库中，才在本地开启 watch。**

我们明确指令 Claude 永远不要合并 PR，Claude Code 也会在无人值守的轮次中限制它能执行的 `gh` 和 `git` 命令，防止直接合并或强制推送（force-push）。watch 自己生成的提交也会排除各类规则文件：`.github/`、`CODEOWNERS`、`CLAUDE.md`、`.claude/`、git hooks 等。

但这并不能防住所有攻击向量。比如，测试脚本依然是在你的凭据下运行的；而且如果你在某个轮次中发了一条消息，该轮次的限制就会被解除。此外，如果仓库开启了 auto-merge，watch 推送的一个修复可能恰好让 PR 满足条件并触发 GitHub 自动合并。

更进一步说，Claude 在 watch 期间进行的提交和推送不会受仓库中本地 git hooks 的影响，因此请确保所有必须强制执行的校验都配置在 CI 和分支保护规则里。

首次使用前，请在产品内运行 `/ship terms` 阅读完整的 watch 使用条款。

**用 `/steward` 接管已有的 PR**

很多 PR 并不需要再做一次完整代码审查，只是需要有人帮它一路护送到合并。如果你手头有这样的 PR，切到对应分支并运行：

```bash
/steward 41
```

它只会启动 `/ship` 中的 watch 盯守组件：持续关注你打开的 PR，自动处理失败检查、冲突和评审意见，但不会先跑一遍代码审查。

如果你不指定 PR 编号，它会自动盯守当前分支对应的 PR。它同样支持 `+名称` 参数来监听指定 bot，且前述所有注意事项都同样适用。

不过，如果某个 PR 已经被打上了 `Steward` 标签，本地 watch 将不会启动；如果当前环境无法运行 watch，`/steward` 也不会执行任何操作。

想停止 watch 时，运行 `/steward stop` 或 `/ship stop` 都可以。由于单个会话同一时间只能运行一个 watch，启动新的 watch 会自动终止前一个。

注意别把 `/steward` 命令和 **PR Steward** 搞混了：后者是管理员启用后以 `claude[bot]` 身份运行的团队级服务，而 `/steward` 是在你的本地会话中以你本人的身份运行的。

带有红灯检查的 PR 非常适合用来试试水，陷入冲突死循环的 PR 也是绝佳场景。反过来，如果一个 PR 正处在设计方案的激烈争论中，那就别交给它——那种分歧本就该由你亲自拍板。

**遇到重大决策，Claude 会升级交给你**

在 watch 过程中，Claude 被要求自己动手做小改动，把大的决策升级交回给你。例如：

- 要求重新设计某项方案的评审意见（比如设计新 API 或扩大需求范围）
- 它自身无法妥善解决的安全问题

此外，针对同一个问题，它**最多只会推送 3 次**，之后便会停下来向你汇报它已经尝试过的方案。

这与我们在[验证机制博客文章](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)中的核心主张大体一致：如果我们反复跑同一个检查、连跑三轮还是挂，那多半说明当前思路本身就错了。

到了这个节点，它会果断把问题升级交回给代码作者。

![Figure 9](./images/figure-09.jpg)

## 沉淀到你的仓库中

跑过几个 PR 之后，你很快就会发现一些反复出现的模式。比如：

- 同一个审查者反复提同一条意见
- 每次都得让 Claude 重新摸索一遍的环境启动说明
- 某个时不时抽风的（flaky）测试检查

这时，你可以开始把这些经验写下来供全团队共享——具体放进哪个文件，取决于哪个工具需要读取它：

![Figure 10](./images/figure-10.jpg)

![Figure 11](./images/figure-11.jpg)

**反复出现的评论 → 沉淀为审查规则**

假设同事已经两次提醒你，新写的数据库查询必须加上租户隔离校验（tenant check）。如果你用的是本地审查，可以把它写进 `CLAUDE.md`，因为 `/ship` 调用的正是 `/code-review`。而如果你的仓库启用了云端 Code Review，纯审查相关的规则可以放进根目录的 `REVIEW.md`：

```markdown
# Review instructions

## What Important means here

Wrong results, leaked data or anything that blocks a rollback.
Style and naming are Nit at most.

## Always check
- Database queries are scoped to the caller's tenant.
- New API routes have an integration test.

## Keep it quiet
- Report at most five Nits.
- Skip generated files and lockfiles.
- Behavior claims need a file and line.
```

Code Review 不会读取当前待审 PR 分支里的 `REVIEW.md`。此外，部分指令（例如排除特定路径、限制 Nit 数量）只有在**默认分支受到保护**时才会生效。

并不是每一条评论都值得上升为规则。我们团队有一条准则：**同一个模式必须至少在 2 个 PR 中重复出现，才考虑写成规则**，并且新增规则的 PR 必须由人工审批合并。这是一个很不错的门槛。同时，你也应该按需及时清理过时的规则。

**反复解释的环境启动步骤 → 沉淀为 Verify Skill**

如果你发现自己总在一遍遍告诉 Claude 如何启动应用、如何导航到特定页面，干脆直接写下来。创建 `.claude/skills/verify/SKILL.md`（可以放在仓库根目录，也可以放在具体代码子目录下）：

```markdown
---
name: verify
description: Run the web app and exercise a change end to end. Use before committing.
---
```

1. 使用 `npm run dev:stack` 启动整个技术栈。

2. 等待 3000 端口的 `/healthz` 返回 200。

3. 使用预设的测试账号登录。

4. 在浏览器中完整走一遍受改动影响的流程并截图。

5. 汇报你实际执行了哪些步骤以及看到了什么。没有这些证据，不要报告成功。

记得把其中的命令替换成你自己项目的实际命令。

让 Claude 试跑几次，修掉里面所有不稳定的环节。如果大家不信任这套验证流程，最终就会直接无视它。

**反复出现的 PR 维护琐事 → 沉淀为 Steward 规则**

这一点很容易被忽略：本地 watch 会从你的工作目录读取 `.claude/skills/steward/SKILL.md`，而运行在 Anthropic 云端的 PR Steward 则会从**默认分支**读取它。下面是一个示例：

```markdown
---
name: steward
description: House rules for looking after PRs in this repository
user-invocable: false
disable-model-invocation: true
---
```

- 用 `npm install` 重新生成 lockfile；不要手动编辑它。

- `e2e-nightly` 偶尔不稳定。在排查根因之前先重跑一次。

- 推送修复之前先运行 `npm test` 和 `npm run lint`。

- 涉及 API 设计的评审意见留给作者处理。

在这个示例里，顶部的两项配置让它不会出现在 `/` 菜单中，也不会被 Claude 自行挑选触发。

Steward 规则文件无法突破 watch 本身的安全限制。不过，任何能往仓库合并代码的人都可以修改这个文件，因此审查它的改动时，应该像审查 CI 配置变更一样谨慎。

如果你们团队日后启用了云端 PR Steward，只要这些规范合入了默认分支，它们就会自动在 Anthropic 云端生效。

## 推广到团队的 PR 中

**将 Post-PR 流程标准化**

在自己的几个 PR 上跑过 `/ship` 之后，你对 Claude Ship 能为团队带来什么就已经心里有数了。本文接下来的部分，正是为你与管理员沟通准备的——涵盖你该向管理员申请什么，以及如何安全地灰度推广。

要[开始团队试点](https://code.claude.com/docs/en/claude-ship#who-can-use-claude-ship)，你需要向管理员申请：**一个试点仓库、几位志愿者、以及一段有限的试用周期**，先在你们自己的 PR 上测试 Claude Ship。

1. **提前就预算上限达成一致。**
2. **保护仓库的默认分支。** 仓库管理员可以配置保护规则，确保任何更新都必须通过 PR 且在最新一次推送上有有效审批，同时确保 Claude GitHub App 不在绕过列表（bypass list）中。
3. **为该仓库启用 Code Review。** 你 Claude 组织中的管理员角色（Owner）可以开启 Code Review。
4. **以手动模式（Manual mode）启用 PR Steward。** 同样由 Owner 开启，设为当具备写权限的用户评论 `@claude steward` 时触发，或者由作者主动选择开启自动触发。评论 `@claude stop` 即可停止 Steward。
5. **创建一个观察模式（observe mode）的审批策略文件。** 它和仓库里其他普通文件一样，你可以在自己的 PR 中创建；但因为合并该文件就会为仓库开启 Approvals 功能，请务必先与 Owner 沟通确认。

PR Steward 在设计上不会审批或合并 PR，因此请务必配合分支保护规则，明确合并前所需的审批数量。

PR Steward 会阅读审查者的评论并据此执行操作。和所有文本解析型 Agent 一样，它可能会被评论里的措辞诱导（提示词注入风险）。请确保只在成员全部可信的仓库中使用它，并仔细复核 PR Steward 响应非信任用户评论后所做的改动。

**配置你的第一份审批策略**

对于审批策略，Claude Approvals 会读取默认分支上的 `.claude/approvals.yml` 文件。一份简洁的初始策略可以这样写：

```yaml
# .claude/approvals.yml

version: 1
mode: observe

rules:
- purpose: "A change takes two people."
  paths: ["**"]
  verdict: { claude: comments, seats: 2 }
  advisory: [claude/code_review]

- purpose: "A change to the review rules takes two people."
  paths: ["**/.claude/**", "**/REVIEW.md", "**/CLAUDE.md", "**/CODEOWNERS", ".github/**"]
  nested: inherit

  verdict: { claude: comments, seats: 2 }
```

`seats` 表示必须批准的人数，PR 作者本人可以占其中一个席位。

这里有一个细节陷阱：当 watch 把基线分支合并进来后，最新的一次提交会是一个 merge commit，而 merge commit 上不会自动给作者分配席位。此时 PR 作者需要评论 `@claude approve`。

当某条规则的 `verdict` 为 `claude: comments` 时，Claude 不会执行审批。如果一个 PR 同时命中了多条规则，最严格的那条胜出。在 `observe` 模式下，检查项只会打印出“如果启用会做出什么判定”，而不会真的批准。

**务必保留 `advisory` 这一行。** 一旦策略文件合入默认分支，Code Review 只会在命中了包含其名称的规则的 PR 上自动运行，如果删掉了这一行，自动代码审查就会停止。Advisory 审查不会影响最终裁决，按你现有的设置运行。请注意：**只要策略中点名引用了 Code Review，即便仓库原本关闭了 Code Review，也会触发计费审查。**

如果你想观察“当 Claude 审查通过时，哪些路径可以降低人工审批门槛”，可以把 `advisory` 换成 `override`，并相应更新该规则的 `purpose`（例如：“当 Claude 审查通过时，1 人确认且 Claude 批准即可”）：

```yaml
    override:
      - { if: "claude/code_review = pass", verdict: { claude: approves, seats: 1 } }
```

因为 `override` 里同样点名了 Code Review，所以这些 PR 仍会自动触发审查。一旦审查通过，`override` 就会接管规则的判定结果，将其替换为“1 个席位 + Claude 审批”。由于作者本人可以填补这 1 个席位，此时检查项就会报告“Claude 本会批准此 PR”。但需要警惕：PR 中的文本内容有可能影响 Claude 的审查判断，一旦发生这种情况，这条 `override` 就会放低该 PR 的准入门槛。

如果某些路径无论如何都必须经过人工把关，请把它们放进一条不带 `override` 的规则中（见下一节第 1 步）。在合并此配置前务必先告知预算负责人，因为**这样配置的策略哪怕处于 `observe` 模式，每次推送也都会触发计费的 Code Review**，无论你原本的 Code Review 开关是怎么设的。

你也可以自己构建自定义分类器（classifier），用来判断类似“这个 PR 是否涉及数据库迁移？”这样的问题。[自定义分类器](https://code.claude.com/docs/en/approvals-classifiers#add-a-custom-classifier)存放在默认分支的 `.claude/classifiers/<name>/def.yml` 中，且每次运行都会计费（即便在 observe 模式下也是如此）。起步阶段建议先聚焦于路径匹配和 Code Review 结果即可。

**监控观察并过渡到强制执行**

我们团队内部自己的提交门禁也采用和 `observe` 模式相同的渐进流程：先在观察模式下记录它原本会做出的决策，让我们能先分析误报情况，再决定将其设为强制项。你可以在 Claude Approvals 的检查项及对应评论中看到每一次判定记录。

切记，只有你真的去复盘监控，`observe` 模式才有价值。运行一两周后，回头翻看那些已经合并的 PR，把 Claude 的判定和团队真实审查者的行为做一番比对。

前两行适用于你已经加上了 `override` 的情况：

![Figure 12](./images/figure-12.jpg)

![Figure 13](./images/figure-13.jpg)

挑几个典型 PR 过一遍：如果是你，你会怎么批？是哪条规则触发了这个决定？你会调整什么？请重点关注第二行（漏报/本不该放行的情况），先把这些问题修好，再考虑放宽任何规则。

切入强制执行前有一点必须清楚：**Claude 的审批在 GitHub 上算作真实的 Approval。** 如果你的分支规则集只要求 1 个 Approval，Claude 自己的审批就足以让它过关。因此务必把策略文件和分支保护规则放在一起通盘审视。

如果你同时启用了 auto-merge，且配置了只需作者自己就能满足的策略（例如上面的 `override`），就可能出现无人介入便自动合并的 PR。请明确决定每条路径是否允许这种情况，并白纸黑字写进策略里。

随后，按以下顺序逐步收紧落地：

1. 对始终需要“第二双眼睛”复核的路径，使用一条不带 `if` 或 `override` 的规则。任何分类器结果都无法覆盖它，而 `nested: inherit` 会将其继承到拥有独立策略的子目录中。

   ```yaml
   - purpose: "Auth, billing and CI take a person who isn't an author."
     paths: ["src/auth/**", "src/billing/**", ".github/**"]
     nested: inherit
     verdict:
       claude: comments
       seats: [{ count: 1, from: [humans, "!pr/authors"] }]
   ```

2. 删除 `mode: observe` 并合并。现在，凡是规则允许的地方，Claude 都可以正式执行审批了。
3. 大约五分钟后，在所有处于打开状态的 PR 上评论 `@claude approvals rerun`，清理掉过时的旧结果。注意，重新运行可能会再次对分类器计费。
4. 请仓库管理员将 Claude Approvals 检查设为必需（required），并指定来源为 Claude App。在此之前，无论检查结果如何，PR 依然可能被直接合并。

Claude Ship 及其本地命令底层都依赖 AI，它们仍可能漏掉 Bug、安全漏洞或其他问题，因此务必保留你现有的全部测试、扫描工具和人工审查机制。

## 本周就可以动手试的事

我想明确重申一点：在 Claude Code 团队中，**谁调用了 Agent，谁就对这次变更负责——视同他自己亲手敲出来的代码。**

你的团队仍然应当牢牢掌握 PR 的范围界定、方案设计、验证证据以及合入准绳。秉持这些原则，你可以从这里起步：

1. **今天：** 在当前分支上跑一次 `/code-review`。顺手记下它抓错的地方，以及它漏掉的地方。
2. **下一个 PR：** 找一个你信任所有合入者的仓库，试试 `/ship`，并且在旁边盯着看看效果。也可以另开一个终端和独立的 `git worktree`，在已有的 PR 上试试 `/steward`。
3. **本周五之前：** 把你重复强调过最多次的一条规范做成小 PR，写进 `CLAUDE.md`、`REVIEW.md` 或一个 Skill 中（记得自己手动提交，因为 `/ship` 不会帮你提交规则文件）。把这个 PR 和一份观察模式的策略示例分享给团队一起讨论。

如果你真的试了，我很想知道哪份规则文件对你们帮助最大，以及哪些环节你们最终决定还是自己亲手来做。

![Figure 14](./images/figure-14.png)

---

## 第三部分：评论区总结内容

- **采样方式与规模**：通过 `browse` MCP 合并采集 X 评论区「最近（Recency）」与「相关（Relevance）」视图，去重后共覆盖页面展示的全部 **50 条**未折叠公开评论（未超过 100 条上限；原帖总回复数标注为 125，其余为嵌套子回复、已删除/私密回复及页面底部被 X 折叠的「可能的垃圾信息」）。
- **评论时间范围**：`2026-11-25 07:31 UTC` 至 `2026-12-01 05:57 UTC`。

### 3.1 总体构成与情绪判断

```mermaid
flowchart LR
    Total["50 条公开评论"] --> Dev["实质性技术讨论与反馈<br/>36 条 (72%)"]
    Total --> Bot["召唤 AI Bot 翻译/总结/转任务<br/>11 条 (22%)"]
    Total --> Author["作者 Addy Osmani 亲自回复<br/>2 条 (4%)"]
    Total --> Spam["第三方引流广告（已剔除）<br/>1 条 (2%)"]
```

**整体共识**：社区普遍认可「PR 合并前的 Review、CI 修复与冲突解决才是真正的效率瓶颈」，但对「AI 参与审批与本地无人值守执行」偏谨慎——主流态度是**渐进式放权**（先自动化 Review 与合并冲突，Approval 留给人工），并集中关注 **单 PR 成本透明度、安全合规、GitLab/WSL 兼容性**。

### 3.2 作者 Addy Osmani 的官方补充

1. **站外正式博客链接**：回复 `@XyzPilot1`，给出非 X 平台完整版链接 `https://claude.dev/blog/the-work-after-you-open-a-pr/`（[原评](https://x.com/addyosmani/status/2125657988736426306)）。
2. **面向非程序员的指南正在路上**：回复 `@dnameischandra`，确认团队刚讨论过，将会推出面向非编程人群的同类实战文章（[原评](https://x.com/addyosmani/status/2125658115492475306)）。

### 3.3 六大核心讨论亮点

1. **痛点共鸣与保守起步**：
   - `@RUTURAJ_ROCks` 直言 *“Review was always the real queue”*；`@vasantharb` 认为 Claude 正在打通完整 ADLC 闭环。
   - `@somi_ai` 称*“合并冲突是我第一个想交出去的，没有人的心流能扛得住一次 rebase”*；`@ProxyCheap` 表态先用自动 Review、保留人工 Approval。
   - 也有读者幽默调侃命名（`@wandoliver`：“Claude ship？泰坦尼克号吗？”）与“好歹把 merge 留给我”（`@esmazes`）。
2. **硬核实测与衍生工作流**：
   - **5 Bug 盲测实录**：`@maximbilan` 在故意埋入 5 个 Agent Bug 的 PR 上实测，抓出 4 个预设 Bug + 1 个意外崩溃隐患，但对虚假 npm 包只是直接删除、未能识别它是假包（[原评](https://x.com/maximbilan/status/2125517320097317037)）。
   - **多模型交叉审查**：`@wkusnierczyk` 分享团队用 Codex 先审并修、复审后再由 Claude 独立审查的双模型闭环（[原评](https://x.com/wkusnierczyk/status/2126586839494500455)）。
   - **并发 PR 之后的队列需求**：`@digocahp` 在单仓并行跑 5–10 个 Claude Code 会话，补充开源了 **Merge Queue + Test Queue** Skill（[原评](https://x.com/digocahp/status/2126679958944952535)）。
   - **开源替代方案**：`@cepg1980` 指出非 Team/Enterprise 用户在开源 IDE 中同样可搭完整发布流水线，但合入 `main` 仍由人敲 `yes` 确认。
3. **安全、合规与“策略编写才是真难题”**：
   - `@Pitabas106` 一针见血：**“按策略自动审批”其实是把难点转移到了写策略上；大多数团队从未明确列出哪些改动必须由资深工程师审查，这份清单才是真正最难的部分，而不是 Agent**（[原评](https://x.com/Pitabas106/status/2125889642876870924)）。
   - 医疗数据行业开发者 `@MentosLfc` 担忧 Agent 权限边界；`@ohyeahx1` 追问“出事故谁背锅”；`@kevin_meitj` 和 `@alphaw0ng` 重点重申了 `git add -A`、本地 watch 信任边界与 `--fix` 无法 `/rewind` 三大实操坑点。
4. **机制细节追问**：
   - 3 次 push 熔断是否同样适用于云端 `claude[bot]` 运行的 PR Steward？（`@waitingforASI_`、`@mrzhi944`）
   - Code Review 是否会读取关联 Issue，还是仅看 diff 与规则文件？（`@spietrza`）
   - `verify` Skill 中要求“无证据不报成功”的约束，是否真能杜绝 Agent 未跑验证却虚报通过？（`@maruthiprithivi`）
5. **定价争议与成本可视化诉求**：
   - `@grundstrata` 与 `@PhillipOerfal` 批评额外打包计费模式与透明度，认为直接用 Claude Code 自定义更划算。
   - `@HUYHK2810` 提出极有价值的建议：希望 `/ship` 直接输出**单 PR 的 watch Token 成本**，方便在 `observe` 模式第一周拿数据去和管理员谈预算（[原评](https://x.com/HUYHK2810/status/2126001019255738775)）。
   - `@sudheersingh12` 借机抱怨付费 \$100 后被锁号且 20 天未获有效客服处理。
6. **平台兼容呼声**：高频诉求集中在 **GitLab 支持**（`@yslpn`）、**WSL 是否支持 watch**（`@m_alrokhayes`）、**iOS/桌面端底层是否一致**（`@BonsaiTree92`）以及全球开放进度（`@vinceservidad`）。

### 3.4 副现象观察：22% 评论直接召唤 AI Bot 消化长文

50 条评论中有 **11 条（22%）** 是用户直接 `@grok` 或 `@bot` 要求翻译成中文、制作信息图卡、提炼 TL;DR，甚至直接把文章**转成 `Claude Skill` 文件**（`@Inc0rr3c7`）或**直接往团队 Monorepo 提 Issue 评估落地**（`@dodothebird`），侧面体现出这篇实战长文极高的工程复用价值。
