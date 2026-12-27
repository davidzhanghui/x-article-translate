# 如何把更大的工作交给 Claude Code（概要总结 · 全文翻译 · 评论洞察）

> **英文原标题**：How to hand Claude Code bigger work
> **作者**：Addy Osmani（`@addyosmani`）
> **发布时间**：2026-12-26T07:18:29.000Z
> **原文链接**：https://x.com/addyosmani/status/2136723307953262903
> **配套本地文件**：[英文原稿](./how-to-hand-claude-code-bigger-work.md) ｜ [独立评论区报告](./comments-summary.md)

![Cover](./images/cover.jpg)

---

## 第一部分：整篇文章概要总结

### 1.1 一句话定位

本文在 Claude Code 基础用法之上再进一步，围绕“**让 Agent 具备自验证能力**”与“**放手交付大任务的同时保持人类可控**”两大主线，给出 12 条面向桌面端、云端与终端的实战技巧及可直接复制的 Prompt/配置片段。

### 1.2 核心观点

- **测试通过 ≠ 应用能跑**：真正把 Claude 从“改下一个 Bug 的工具”升级为“解决问题者”的关键，是先教会它如何启动、运行并亲自验证你的应用。
- **给目标与度量数字，别死规定执行步骤**：对大任务描述期望结果、约束条件和量化验收指标（如把 CSV 导出从 3.2s 压到 `<100ms`），Claude 往往能找到比人工指定流程更高效的解法。
- **把人类时间从“全程盯梢”转移到“前置对齐 + 关键审查”**：开工前让 Claude 反向采访澄清模糊决策；完成后只优先审查最难回滚的改动（认证、计费、删数据、迁移），其余交给自验证与对抗审查。
- **把重复纠正与日常杂务沉淀为持久资产**：纠正两次就写入精简版 `CLAUDE.md`（≤200 行）或 Skill；重复杂务交给云端定时任务，合上电脑也能持续产 Draft PR。

### 1.3 方法论

这 12 条技巧可以按大任务生命周期组织为四阶段闭环：

```mermaid
flowchart LR
    P1["阶段一：前置对齐与授权<br/>Tip 2 放大目标 / Tip 3 目标导向<br/>Tip 4 反向采访 / Tip 8 Auto 模式规则"] --> P2["阶段二：云端并发与自动化<br/>Tip 9 云端会话与 Projects<br/>Tip 10 定时杂务 / Tip 11 /ship 与 Auto-fix"]
    P2 --> P3["阶段三：验证与护栏<br/>Tip 1 启动技能与 /verify<br/>Tip 5 双 Agent 对抗反驳<br/>Tip 6 Stop Hook 跑测试"]
    P3 --> P4["阶段四：精准审查与沉淀<br/>Tip 12 先问最难回滚改动<br/>Tip 7 两次纠正变规则"]
    P4 -.-> P1
```

| 阶段 | 核心技巧 | 关键命令 / 配置 | 适用端 |
| --- | --- | --- | --- |
| 自验证基石 | Tip 1 教 Claude 启动与验证应用 | `/run-skill-generator`、`/verify` | 桌面 / 云端 / 终端 |
| 委托与边界 | Tip 2 放大问题范围、Tip 3 目标导向、Tip 4 反向采访、Tip 8 明文约束 Auto 模式 | `/goal`、`autoMode.soft_deny` + `permissions deny`、`/auto-mode-setup` | 桌面 / 云端 / 终端 |
| 护栏与复盘 | Tip 5 独立子智能体反驳、Tip 6 Stop Hook、Tip 7 沉淀规则、Tip 12 先定审查范围 | `.claude/settings.json` Hooks、`/doctor prompt-audit`、`/btw`、`/diff` | 桌面 / 终端 / 部分云端 |
| 规模化运行 | Tip 9 迁往云端、Tip 10 定时杂务、Tip 11 收尾 PR | `claude --cloud`、`/rc`、`/schedule`、`/ship`、Auto-fix | 云端优先 |

### 1.4 关键启示与实操避坑

1. **先落盘 `启动+验活` Skill，且提交前人工通读**：团队与云端会话都会复用这份 Skill，务必确认命令与边界准确无误。
2. **Stop Hook 须防范与 Prompt 冲突引发死循环**：例如要求“只改一个文件”但修复必须改第二个文件，连续拦截 8 次后会被系统强制跳过。
3. **Auto 模式防误删要“软硬双保险”**：`soft_deny` 覆盖 `rm` 等 shell 命令，`permissions deny`（如 `Edit(data/tide-archive/**)`）才真正拦住项目内文件编辑，且别忘了保留 `"$defaults"`。
4. **使用 `/ship` 前先跑 `git status`**：`/ship` 可能暂存全部未提交文件，且仅检查文件名而非文件内容里的密钥；建议关闭 auto-merge 并开启分支保护。
5. **保留“失败任务清单”，模型升级后重测**：不要因为默认觉得 Claude 做不到就主动缩减任务范围，把完整目标交出去，一起探清边界。

---

## 第二部分：文章中文全文翻译

# 如何把更大的工作交给 Claude Code

我之前写过[我如何使用 Claude Code](https://x.com/addyosmani/status/2132737146096353512)，聊到了验证、Projects 以及尽可能在云端工作的威力；也写过关于智能体[测试](https://x.com/addyosmani/status/2133821323004760171)的内容。

下面我们再往前推一步，补充更多实战技巧！你的目标应该是让 Claude 具备自己[验证](https://x.com/addyosmani/status/2111604705340326393)工作的能力。当你赋予它启动应用、运行测试并验证自身断言的能力时，它就从“只是修下一个 Bug 的工具”，变成了一个强大得多的问题解决者。

![Figure 1](./images/figure-01.jpg)

这里再分享 12 条技巧：第 1 条聚焦于让 Claude 具备自验证能力，其余则聚焦于如何在保持掌控的前提下，把更大的任务交给它。这些内容优先围绕桌面端应用与云端编写，若有差异的地方也会标注终端命令。每条都附带了方便复制粘贴的片段。建议你今天就至少试一条——我最推荐先从第 1 条开始！

**1. 教 Claude 如何运行和测试你的应用（有助于自验证）**

测试通过，并不意味着你的应用真的能启动起来。也要给 Claude 一种验证“能否启动”的方式，但前提是它得先学会怎么把你的应用跑起来。如果你的项目更复杂（比如需要 Token、需要拉起数据库，或启动命令非标），这可能需要来回试几轮。而且新开会话往往又得重新摸索一遍。不如专程给它一次“学习会话”，让它把方法写成一份 Skill。

![Figure 2](./images/figure-02.jpg)

在一个微型演示服务器上，Claude 大约只用了半分钟就写出了一份简短的 Skill，记录了启动命令、Token 和一个基础测试。在反复试错的过程中，它甚至顺手发现：传入未知端口会导致整个服务直接崩掉——而压根没人专门提醒过它去查这件事。

```shell
/run-skill-generator
```

**实用提示**：在把 Claude 写的 Skill 提交进仓库之前，务必先自己通读一遍。你和团队以后都会用它，你的各个 Claude（包括云端会话）也都会执行它。一旦把启动方式文档化，你就可以用 [**/verify**](https://code.claude.com/docs/en/skills#run-and-verify-your-app) 来确保改动不仅在测试里跑通，在运行中的应用里也真的生效。在桌面端应用中，Claude 还能在 Browser 面板打开你的应用并点击交互，你可以全程亲眼看着它操作。

文档：[运行并验证你的应用](https://code.claude.com/docs/en/skills#run-and-verify-your-app)、[预览你的应用](https://code.claude.com/docs/en/desktop#preview-your-app)。

![Figure 3](./images/figure-03.jpg)
*演示项目中一次真实 Claude Code 会话的示意图（已截断）。*

验证本身是一个大课题，也是我建议团队重点投入的地方。E2E 测试、功能地图（feature maps）、属性测试、TLA+、Lean 以及多智能体对抗审查都会在这一环派上用场。它们都能让你尽早发现错误，在问题失控前修好。给你的智能体一种验证自身工作的方式，可以大幅提升产出质量。

**2. 把问题完整、更有野心的版本交给 Claude**

如果你对 Claude 说“修掉这个崩溃”，你只会得到“一个被修掉的崩溃”。但你真正想要的，是一个不崩溃的应用。

你完全可以直接提这个要求。唯一的前提是，你得确保 Claude 看到的东西跟你看到的一样——因此要把精力放在给它接入崩溃报告、每个版本对应的 commit 以及复现步骤上。

![Figure 4](./images/figure-04.jpg)

在一个包含 12 份崩溃报告的演示项目里，它把其中 11 份追溯到了两个根因，逐一复现并修复，还为两种情况都补了测试。同时它坦白最后一份崩溃报告暂时无法定位，并列出了“如果以后每周都由我自动来做这件事，我还缺哪些权限”。

*看看 `crash-reports/` 里的崩溃报告，找出绝大多数崩溃背后的原因。逐一复现、修复，并向我证明它们不再发生。然后告诉我你还缺哪些访问权限，好让你以后每周都能在不需要我的情况下独立完成这件事。*

不知道从哪入手？看看你上一次让它干的那件小事，把它往上拔高一个层级。比如从“修掉这个测试”，升级成“修掉所有不稳定的 flaky 测试并保持它们稳定”；从“修这个 Bug”，升级成“过一遍反馈队列，修复并验证每一个 Bug”。

**实用提示**：先挑一个单一模块，认真细读最前面的那几个修复。重点看它对提示词最后一句话的回答——那基本上就是你下一步该接入什么工具/数据源的清单。（在桌面端应用中，点击输入框旁的 `+`，查看 Connectors。）

![Figure 5](./images/figure-05.jpg)
*一次真实 Claude Code 对话的示意图（已截断）。*

**3. 只描述结果，把步骤留给 Claude**

人们很容易忍不住把全流程写死给 Claude：先做这个、把那个存成文件、再启动另一个子智能体……最后把结果给我。通常情况下，就算存在更高效的路线，Claude 也会老老实实照着你指定的流程走。对于大任务，不如只描述期望结果、约束条件以及如何判断达成目标，把其余空间留白。

![Figure 6](./images/figure-06.png)

在我们的示例项目里，下面这个 CSV 导出原本耗时约 3.2 秒。Claude 自行分析后发现了三个瓶颈，将其优化到了约 40 毫秒，同时验证了输出结果完全一致。（注意提示词里根本没提瓶颈在哪。）

*`src/export.js` 里的 CSV 导出太慢了。请把导出 20,000 条读数的时间压到 100 毫秒以内，输出必须和现在完全一致，且所有测试继续通过。怎么做由你决定。把优化前后的耗时展示给我。*

**实用提示**：这里的量化数字帮了大忙（因为 Claude 可以不断测量并迭代直到达标），所以完全可以大胆定一个听起来颇具野心的目标。对于耗时更长的运行，可以使用 [**/goal**](https://code.claude.com/docs/en/goal)，让另一个模型来帮你判断目标是否真正达成。如果你手头没有可量化的数字，也可以用其他参照物替代（比如某个失败的测试、一张截图或上一版本的表现）。记得明确写出约束条件（比如“不要动这些文件”）。只有当步骤本身确实攸关结果时（例如发版流程），才把步骤写死。

文档：[给 Claude 一个可运行的检查](https://code.claude.com/docs/en/best-practices#give-claude-a-check-to-run)。更多类似提示词见 [充分发挥 Opus 5.6 的潜力](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/)。

![Figure 7](./images/figure-07.jpg)
*示意图，耗时数据来自真实运行。*

**4. 在大任务开工前，让 Claude 反过来采访你**

大任务里总会有很多你忘了交代的决策，等到发现时，Claude 往往已经替你做了决定——说白了就是在猜。小任务无所谓，但如果是跑好几个小时的大活，你肯定不想等最后才发现第一个猜测就全错了。所以，提前让它问你。

*我想让客户在这个项目里把自己的潮汐历史记录下载为 CSV。在你规划或写任何代码之前，先看一遍代码，然后就还不清楚的地方采访我。每次只问一个问题，先问那些我的回答会改变架构设计的问题，每个问题都附上你最好的猜测。当剩下的细节无关紧要时就停下来，并总结我们做出的决定。*

![Figure 8](./images/figure-08.jpg)

在上一条的示例项目里，Claude 读完代码后提的第一个问题是：这个项目是只负责生成文件，还是也要处理客户身份鉴权和下载流程？而且它已经附带了自己的最佳猜测，回答起来非常省事。

**实用提示**：这一步趁你还在电脑前时完成，然后把总结交给云端会话去跑。如果这段代码对你而言也是陌生的，可以先要一轮 Thariq Shihipar 所说的“盲区扫描（blind spot pass）”：让 Claude 告诉你那些“你不知道自己不知道的事”。

另外，有些问题只有在干活过程中才会浮现。你可以在提示词里加上这句话：

*边做边维护一份 `implementation-notes.md`。如果不得不偏离我们之前约定的方案，就选更安全的做法，记下你做了什么、为什么这么做，然后继续推进。* 等你回来时先读这个文件。

![Figure 9](./images/figure-09.jpg)
*一次真实 Claude Code 会话的示意图，停在第一个问题之后。示例中的回答为编造。*

**5. 用第二个独立的 Claude 去挑战结论**

当你让同一个 Claude 验证自己的分析时，本质上是在让它去验证自己的假设。更好的做法是把结论扔给一个全新的、隔离的子智能体，让它想办法推翻这些结论。我们在第 1 条的示例服务器上试过：第二个子智能体把应用拉起来，直接发了一堆异常请求，最后给出了一份附带实跑命令的结论清单，纠正了第一个子智能体的几处断言，还挖出了两种能直接把服务器打崩的方法。

*让一个子智能体列出 `server.js` 里的所有问题。然后让第二个全新的子智能体通过实际运行代码，尝试证明每条发现都是错的。最后只把经受住反驳的结论展示给我，并附上你运行的命令。*

![Figure 10](./images/figure-10.png)

**实用提示**：开两个子智能体成本比一个高，所以留给关键代码再用。这套办法也能用来审写作：让第二个子智能体专门挑出缺乏支撑的论断。在桌面端应用中，Background tasks 面板会展示每个子智能体正在做什么。

如果遇到竞态条件类 Bug（比如两个 worker 争抢同一个任务），还可以再进一步，让 Claude 用 TLA+ 做模拟，找出触发竞态的事件序列，先在真实代码里复现再动手修。详见我的文章[面向编码智能体的测试](https://addyo.substack.com/p/testing-for-coding-agents)。

文档：[最佳实践](https://code.claude.com/docs/en/best-practices)。

![Figure 11](./images/figure-11.jpg)
*演示项目中一次真实 Claude Code 对话的示意图（已截断）。*

**6. 用 Stop Hook 自动触发测试**

配置一个 Stop Hook，在 Claude 准备收尾时自动跑测试。只要有任何测试失败，它就会退回去修问题，避免你回来看到一句欢快的“已完成”和一个挂掉的构建。

不过要记住：务必确保你的 Stop Hook 不会和你的提示词互相打架，而且初始状态下的测试必须是全绿的。

![Figure 12](./images/figure-12.jpg)

比如在一个简单的示例项目里，我们要求 Claude 只能修改一个文件，但真正的修复其实需要改第二个文件。结果 Claude 一边死守提示词、一边被 Stop Hook 反复拦截，陷入死循环，直到 Claude Code 介入打破循环。

```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          { "type": "command", "command": "npm test >&2 || { echo 'Tests failed'; exit 2; }" }
        ]
      }
    ]
  }
}
```

**实用提示**：把它写进 `.claude/settings.json` 并提交到仓库，这样桌面端和跑在同一个仓库上的云端会话都会生效。（Project 里的线程不会触发它，那里得靠 CI。）连续拦截 8 次后，Claude Code 会跳过下一次拦截并结束本轮对话，这就是图里出现 9 的原因。注意每次 Claude 调用工具都会重置这个计数器。如果你的测试套件很慢，Stop Hook 里只挂一部分快速子集就好。也要记住：测试只能覆盖你想到过的情况，所以请和第 1 条结合使用。

文档：[Stop hooks](https://code.claude.com/docs/en/hooks#stop)。

![Figure 13](./images/figure-13.jpg)
*一次真实 Claude Code 会话的示意图（为篇幅裁剪）。该例展示了一种可能发生的反模式。*

**7. 如果你不得不纠正 Claude 两次，就把它变成一条规则**

在聊天里临时纠正当下是管用的，但谁知道下周开新会话会怎样？难道要再敲一遍吗？所以，只要同一个问题你纠正了两次，就把它写死成规则。

![Figure 14](./images/figure-14.jpg)

在一个简单的示例项目里，曾经存在一个旧的日期工具函数。Claude 是这么回应的：它用一行写出了新日期工具函数的名字和路径，同时还找出了仍在调用旧函数的那个文件（并指出它很可能就是误导源头）。

*你又用了旧的日期工具函数。在 `CLAUDE.md` 里加一条简短规则避免下次再犯，写明新工具函数在哪，保存前先把这一行给我看。*

有些情况下，光加规则没用，因为 Claude 只是缺少你手头掌握的信息。你也可以这样问它：

*当时你需要看到什么，才能第一次就做对？*

也许是一份日志、一张工单，或者一份 Claude 访问不到的设计文档。只要把这个资源接进去一次，项目里后续的所有任务都能受益。

**实用提示**：尽量把 `CLAUDE.md` 控制在约 200 行以内（过长的 `CLAUDE.md` 效果会下降）。涉及完整流程时，改为让它写成 Skill。两者都会进你的仓库，云端会话同样能吃到。记得定期清理 `CLAUDE.md`，至少在切换新模型时清一次。运行 [**/doctor prompt-audit**](https://code.claude.com/docs/en/memory#audit-your-instruction-files) 命令，就能看到哪些行建议删除或重写以及原因；在你批准前不会改动任何内容。

了解更多：[往 CLAUDE.md 里添加内容](https://code.claude.com/docs/en/memory#when-to-add-to-claude-md)。

![Figure 15](./images/figure-15.jpg)
*一次真实 Claude Code 会话的示意图，来自一个简单示例项目。*

**8. 用大白话告诉 Auto 模式能做什么、不能做什么**

如果你在用 Auto 模式（自动决定执行哪些操作，在输入框下方的模式选择器里开启），应当像带新同事一样，用平实的语言告诉它什么能做、什么不能做。比如它不会天生知道“项目的某个目录绝不能被替换”。

![Figure 16](./images/figure-16.jpg)

你可以用 `soft_deny` 告知 Auto 模式不该做什么，用 `allow` 放行它经常卡住的常规操作。软规则（`soft_deny`）在用户明确针对该操作发出指令时可以被覆写；硬规则（`hard_deny`）则不可覆写。

```json
{
  "autoMode": {
    "soft_deny": [
      "$defaults",
      "Deleting or rewriting anything under data/tide-archive/"
    ],
    "allow": [
      "$defaults",
      "Restarting the harbor-log dev server on port 4000"
    ]
  }
}
```

**实用提示**：务必在列表里保留 `"$defaults"`，以免覆盖默认行为。请把它配置在 `~/.claude/settings.json` 中（而不是项目级的 `settings.json`，那里会被忽略）。桌面端和终端都会读取这里的配置。云端会话跑在另一台机器上，读不到本机配置，所以你需要把同样的规则用普通句子写进仓库根目录的 `CLAUDE.md`，Auto 模式同样会把它纳入考量。

最后，如果某个目录你绝对不希望被修改，光靠 `soft_deny` 可能还不够——Auto 模式通常会在不检查上述规则的情况下直接批准项目内的文件编辑。请再加一条 `permissions deny` 规则，比如 `Edit(data/tide-archive/**)`，并提交到仓库的 `.claude/settings.json`，这样使用该仓库的云端会话也会生效。同时保留 `soft_deny` 规则，因为它还负责拦 `rm` 这类 shell 命令。

在终端中，你也可以在 `/permissions` 下的 Auto mode 标签页里配置，或者用 [/auto-mode-setup](https://code.claude.com/docs/en/auto-mode-config) 生成第一版草稿。

了解更多：[配置 Auto 模式](https://code.claude.com/docs/en/auto-mode-config)。

![Figure 17](./images/figure-17.jpg)
*改编自官方文档，该例展示了规则如何生效。*

**9. 把长任务丢到云端，然后合上电脑**

如果你在跑一个耗时很长的任务，完全没必要让它占着你的笔记本。改为[在云端启动](https://claude.dev/blog/claude-code-in-the-cloud/)（桌面端新建会话时在 Cloud 下选一个环境），这样你合上电脑后任务依然在后台运行，随时可以去 [claude.ai](https://claude.ai/) 或手机上查看进度。如果任务已经在本地跑了一半，点会话标题旁的 `⋯` 菜单，选择 `Continue in cloud`。

![Figure 18](./images/figure-18.jpg)

你可以同时并发跑很多个会话，因为每个会话都操作各自独立的仓库副本。如果你想只跟一个 Claude 对话，而不是亲自管八个并行会话，可以用 [Project](https://code.claude.com/docs/en/claude-projects)：只交代目标结果，让它去拉起、管理和汇报各个会话（Projects 目前处于 beta 阶段，正在逐步放量）。我们团队很多人现在 90% 以上的工作都是这么干的。

```plaintext
Fix the flaky test in auth.spec.ts
```

**实用提示**：GitHub 只需要绑定一次。只需把本地分支 push 上去，云端就能拉取当前分支。从桌面端迁移到云端时，Claude 会收到一份对话摘要；弹窗也会说明是否会一并传输文件。

如果某件事必须在你本机运行，但你不想一直盯着看，可以用 Remote Control 在手机上监控：在会话里输入 **/rc**（桌面端与终端通用）。前提是笔记本保持开机、会话处于活跃状态（因为它跑在你本机），且你是用 Claude 账号登录的（而非 API key）；如果是 Team 或 Enterprise 版，需确认 Owner 已开启 Remote Control。

在终端中，用 **`claude --cloud "Fix the flaky test in auth.spec.ts"`** 启动云端会话，用 **`/desktop`** 把会话迁往桌面端，用 **`claude --teleport`** 把云端会话拉回终端。拉回前确保本地改动已 commit 或 stash、位于同一仓库，且 Claude 已推送它的分支。

文档：[云端会话](https://code.claude.com/docs/en/claude-code-on-the-web)、[桌面端](https://code.claude.com/docs/en/desktop)、[Remote Control](https://code.claude.com/docs/en/remote-control)。

![Figure 19](./images/figure-19.jpg)
*该示例取材自官方文档。*

最近我越来越喜欢用语音而不是打字来跟 Claude 对话，[Claude Duet](https://claude.com/resources/articles/claude-duet-waitlist-lifted) 和 Claude Code 的语音支持体验都很棒。我特别喜欢出门散个步，顺便口头排上几个想法，等散完步回来，PR 和视频预览就已经准备好了。Duet 尤其擅长主动型工作，搞定了就会主动通知我，非常值得一试。

**10. 把周期性杂务自动化**

有些杂务永远干不完：测试会挂、文档会过时、死代码永远清不干净。如果同一件杂务你已经让 Claude 干了两次，那就把它设成云端每周定时任务，合上电脑也能自动跑。

![Figure 20](./images/figure-20.jpg)

在桌面端侧边栏的 `Scheduled` 下，点击 `New task` → `Cloud`，选好仓库，设置为每周一早上 9 点。提示词可以这么写：

*检查我们最近的 CI 运行记录，挑出目前还没有对应 open PR 的最不稳定的测试。修复它的根因。然后提一个 draft PR，证明它以前会失败、现在连续通过 20 次。如果没找到或者无法复现，就跳过提 PR，直接告诉我你查了哪些内容。*

最好的第一个定时任务，是一件无聊、容易审查、永远不会真正结束的杂务。先在一个仓库里自动化一件事就够了。如果它提了一个糟糕的 PR，你可以手动修好这一个，但别忘了同时让 Claude 更新自己的指令，否则下周你还得再修一遍。

**实用提示**：你不用把它们全合并！几周时间里，Boris Cherny 的日常定时任务跨多个应用一共提了 388 个 PR，其中 180 个被合并——而且全都是由真人审查的。这需要 Claude 订阅 + GitHub 仓库，会消耗你的使用额度；Claude 在 GitHub 上的一切操作都会挂在你的名下。默认会带上你所有的 connectors，所以记得移除该任务不需要的那些。注意该功能目前仍为研究预览版。终端用户请使用 **/schedule**。

文档：[定时任务](https://code.claude.com/docs/en/routines)。

![Figure 21](./images/figure-21.jpg)

**11. 让 Claude 把 PR 准备好随时可合并**

改动已经写完了，但最慢的往往是最后一公里：提 PR、等测试、改个拼写错误、再等测试、回复审查评论……**/ship** 能带你走完从这里到可合并状态的全程，最后由你拍板合并。

![Figure 22](./images/figure-22.jpg)

注意：先跑一遍 `git status`，因为 `/ship` 可能会把所有未提交改动一并 commit，包括你忘了删的那个临时文件。另外，`/ship` 只按文件名检查敏感密钥，不检查文件内容。（在桌面端，Terminal 面板里跑 `git status`，聊天框里跑 `/ship`。）

```shell
git status
/ship
```

**实用提示**：在桌面端它会先弹出一张卡片，在你点击 Allow 之前什么都不会被提交或推送。记住会话要保持打开、电脑不能休眠、分支处于检出状态。需要更轻量的审查可用 `/ship low`，想停下可用 `/ship stop`。务必先关掉 auto-merge，免得检查一通过 PR 就自动合并了。尽管 Claude Code 在独自工作时会拦截 Claude 自己的合并命令，但这并非绝对保证；如果对你很重要，请直接开分支保护。

那云端呢？云端目前还没有 `/ship`。你可以直接在会话里创建 PR，然后在 Changes 卡片里点标题旁的 `⋯` 菜单开启 **Auto-fix**，这样哪怕你合上电脑，Claude 也会自动响应失败的 CI 检查和审查评论。仓库需要提前安装 Claude GitHub App。

对于 GitHub，要求 Claude Code 2.1.333 及以上（Windows 需 2.1.339 及以上）且已登录 GitHub CLI。`/ship` 不会在公开仓库里自动 commit，所以公开仓库里需要你自己先在分支上提交（而且要用终端跑 `/ship`，因为桌面端不会推送到公开仓库）。对于 GitLab、Bitbucket 和 Azure DevOps，需要 2.1.348 及以上版本；如果你用的是 API key 或云厂商托管渠道，那里只能获得审查和有限的监控能力。

文档：[/ship](https://code.claude.com/docs/en/ship-command)、[Auto-fix](https://code.claude.com/docs/en/claude-code-on-the-web#auto-fix-pull-requests)。

![Figure 23](./images/figure-23.jpg)
*取材自官方文档。*

**12. 在任务完成前就先想好你要审查什么**

长时间运行产生的改动量，可能远远超过你有时间逐行看完的上限。因此，在开始读代码之前，先让 Claude 把它的产出、遗漏和自行做的决定摊开来。

![Figure 24](./images/figure-24.jpg)

可以这样发提示词：

*在我看代码之前：这批改动里，如果改错了，哪些最难撤销？针对每一处改动，展示你跑了什么检查。然后列出你没有检查的内容，以及任何你认为我应该知道的决定。*

在前面第 3 条的导出案例里，Claude 明确表示它只在单一数据集上对比了新旧版本；同时它还指出原代码的一个奇特行为——如果两个站点同名，同一分钟的数据会被合并到一行。由于提示词要求保持输出一致，它保留了这个行为。这两点在合并前都值得知情，但别忘了这毕竟是 Claude 的自述，最好自己再复跑其中一项检查。

接下来，点击 Changes 卡片里的行数变化（比如 `+12 -1`），在对话旁打开 diff 视图。悬停到某一行并点 `+` 即可留评论；发送评论后 Claude 会逐条处理。与其把 Claude 写的每一行都从头读到尾，不如把精力集中在难以或昂贵回滚的改动上（比如认证鉴权、计费、删除数据、数据库迁移）。至于其余改动，交给第 1、5、6 条里的检查机制兜底。

顺便一提，如果你想在实现过程中随时插话提问，可以用 `Cmd+;`（Windows 用 `Ctrl+;`）或输入 **/btw** 打开一个旁路小聊天。它能读取截至当前的会话上下文，但回答不会污染主对话。

**实用提示**：在云端会话里，diff 视图可能不会显示尚未推送的改动，让 Claude 先 commit 并 push 即可。在终端里，**/diff** 会在侧边栏打开改动视图——前提是处于 git 仓库中、开启全屏模式（**/tui** fullscreen），且终端宽度至少 110 列。

文档：[在桌面端审查改动](https://code.claude.com/docs/en/desktop#review-changes-with-diff-view)、[/diff](https://code.claude.com/docs/en/interactive-mode#review-changes-with-/diff)。

![Figure 25](./images/figure-25.jpg)
*示意图，来自一次真实运行。*

**结语**

每完成一个大任务，都回想一下：这次你还在哪些地方不得不亲自替 Claude 补位？也许是你帮它粘贴了一段日志，或者替它拍了一个本来可以提前写下来的决定。修好那一个点，然后向更大的目标迈进。

维护一份“目前还做不到的事”的清单，每次新模型发布时拿出来重测。不要仅仅因为你觉得 Claude 会失败，就默认把任务砍小。把完整需求交出去，和它一起把能力边界往前推。

希望这篇文章对你有所帮助！

![Figure 26](./images/figure-26.png)

---

## 第三部分：评论区总结内容

### 1. 元信息与采样说明

- **原帖链接**：https://x.com/addyosmani/status/2136723307953262903
- **原作者**：Addy Osmani（`@addyosmani`）
- **采样视图与数量**：`relevance(67) + recency(27)`，合并去重总计 **69 条**（未触达 100 条上限）
- **时间跨度（UTC）**：`2026-12-26T07:20:48.000Z` → `2026-12-27T06:43:23.000Z`

### 2. 总体概览与情绪分布

```mermaid
flowchart LR
    Total["去重采样 69 条"] --> Auth["原作者回复<br/>6 条 (8.7%)"]
    Total --> Human["实质人类讨论<br/>54 条 (78.3%)"]
    Total --> Short["简短赞叹/互动<br/>3 条 (4.3%)"]
    Total --> Bot["AI Bot 召唤指令<br/>6 条 (8.7%)"]
```

- **精确分类统计**：
  - 原作者回复：6 条
  - 实质人类讨论：54 条（注：其中含 1 条向 `@grok` 提问、1 条日文版转帖、1 条账号申诉求助、少量轻松玩梗如“Let us rest / Touch some grass”）
  - 简短赞叹 / 互动：3 条
  - AI Bot / 工具召唤指令：6 条（`@grok`: 4，`@bot`: 2，多为请求总结或翻译）
  - 疑似引流广告：0 条

**一句话核心结论**：评论区高度认同“自验证闭环（能自己启动应用、跑测试、对抗复核）”才是把大任务交给 Claude Code 的分水岭，同时集中暴露了**上下文膨胀、CI 账单暴涨、云端缺模拟器、Projects 透明度不足与 `/ship` 安全边界**五大工程落地痛点。

### 3. 原作者官方补充

`@addyosmani` 共回复 6 次，主要回应读者对 Projects、CI 成本与内容形式的建议：

- **Projects 的过程可见性与减少“盯梢”**：回应 `@eddiehaug` 时说明，主聊天窗口虽不展示每一步，但可点开任一线程查看进展并纠偏；减少保姆式盯梢需要靠项目指令写清“如何自检、何时停下来提问”（[@addyosmani](https://x.com/addyosmani/status/2136934281578733698)）。
- **CI 成本暴涨**：幽默回应 `@DMMeacham`，指出“这反而是另一个可以直接让 Claude 去尝试优化的问题”（[@addyosmani](https://x.com/addyosmani/status/2136928697894776986)）。
- **互动学习产物邀约**：赞同 `@petergyang` 将系列文章整理为交互式学习材料的提议，表示乐于尝试不同呈现形式（[@addyosmani](https://x.com/addyosmani/status/2136888733328920680)）。
- **其余互动**：回复读者反馈欢迎指出可更清晰处以便补充展开（[@addyosmani](https://x.com/addyosmani/status/2136889540560498692)）。

### 4. 核心讨论主题归类

1. **“测试全绿但应用启动不了”的强共鸣与自验证核心价值**
   - `@Dexen_Liu` 坦言曾多次遇到单测全绿但因缺环境变量导致应用根本起不来，让 Claude 自己启动并戳接口后，人类不再充当冒烟测试员（[@Dexen_Liu](https://x.com/Dexen_Liu/status/2136857867772956847)）。
   - `@cagatay_dev` 将其戏称为“AI Agent 版的在我机器上能跑”（[@cagatay_dev](https://x.com/cagatay_dev/status/2136758042272092535)）；`@harshit10sehgal` 也称这是经典痛点（[@harshit10sehgal](https://x.com/harshit10sehgal/status/2136726579560788328)）。
   - `@nizarsway` 总结大任务跑偏主因通常是“给了目标，但没给快速验证是否弄坏东西的方法”（[@nizarsway](https://x.com/nizarsway/status/2136924479293145517)）。
   - `@b166erX5` 与 `@theai_hub` 均强调最值抄的不是 Prompt 而是验收方式——别只收绿勾截图，要让它跑通使用路径（[@b166erX5](https://x.com/b166erX5/status/2136862903303368953)、[@theai_hub](https://x.com/theai_hub/status/2136727338587140472)）。
   - `@zymplay_ai` 分享将启动命令、量化目标写入指令并将纠正两次的问题沉淀到 `CLAUDE.md`，显著减少返工（[@zymplay_ai](https://x.com/zymplay_ai/status/2136811068252959211)）。

2. **独立对抗验证（Tip 5）与事前定审查重点（Tip 12）备受推崇**
   - `@EvanMaranzano` 评出 12 条中最值钱的两条是“第二独立子智能体反驳结论”与“完成前列出最难回滚的改动”，并补充**先去重再精简规则**的实测经验：Codex 技能条目从 287 去重到 221 后模型选工具明显更稳（[@EvanMaranzano](https://x.com/EvanMaranzano/status/2136983639674224765)）。
   - `@m0rtitech` 指出 Tip 12 决定了在运行前就明确审查标准，能避免“橡皮图章式”走过场审查（[@m0rtitech](https://x.com/m0rtitech/status/2136757288631484672)）；`@UPDAI000` 也点赞“追问什么最难撤销”（[@UPDAI000](https://x.com/UPDAI000/status/2136896434729636132)）。
   - `@HaoLinWang226` 与 `@RaduNemerenco` 吐槽让同一会话自查往往“给自己作业打分太宽容”，人类反而得花 40 分钟核查它写的测试是不是真的在测东西（[@HaoLinWang226](https://x.com/HaoLinWang226/status/2136737200599400684)、[@RaduNemerenco](https://x.com/RaduNemerenco/status/2136726506210471967)）。

3. **Stop Hook 速度、CI 成本与生产权限红线**
   - `@nicolasipp` 提醒 Stop hook 跑全量测试的前提是快：他们将 4,862 个测试从 Vitest 迁到 `bun test`，耗时从 73s 降至 25s（[@nicolasipp](https://x.com/nicolasipp/status/2136861434378367306)）。
   - `@DMMeacham` 反映 CI 管线彻底跟不上且账单暴涨（[@DMMeacham](https://x.com/DMMeacham/status/2136921878379786637)）。
   - `@FilippoCalabre` 明确反对直接接通生产权限：其团队 6 周合入了 168 个 Agent PR（跨 21 个仓库），但每次合入 `main`、生产部署和生产库写入都必须人工批准（[@FilippoCalabre](https://x.com/FilippoCalabre/status/2136749848800203256)）。
   - `@ilmAI_` 直言 `/ship` 默认暂存所有改动且只按文件名查密钥非常容易踩雷（[@ilmAI_](https://x.com/ilmAI_/status/2136730054826840310)）。

4. **规则膨胀、上下文腐化与模型越界**
   - `@0xJugal` 指出大代码库里的上下文膨胀是软件工厂的阿喀琉斯之踵，自动压缩并非万能药（[@0xJugal](https://x.com/0xJugal/status/2136735037404176721)）。
   - `@BramVanRompuy` 追问当仓库攒了几十条规则后，如何防止彼此堆积与矛盾（[@BramVanRompuy](https://x.com/BramVanRompuy/status/2136739243602915761)）。
   - `@chetangoti` 反馈使用 Opus 5.6 很惊艳，但有时它会过于积极地顺手修改/查阅同级兄弟项目（[@chetangoti](https://x.com/chetangoti/status/2136749177887736014)）。
   - `@jurajsalapa` 认为 5.5/5.6 模型已经能自动绕过部分应用启动障碍完成测试，不再需要事事手把手教（[@jurajsalapa](https://x.com/jurajsalapa/status/2137044447854772668)）。

5. **云端协作、Projects 体验与延迟验证场景追问**
   - `@eddiehaug` 称用过 Projects 后退回普通 Sessions，原因是仍需盯梢且看不到幕后细节，而错往往藏在过程里（[@eddiehaug](https://x.com/eddiehaug/status/2136911676998033579)、[@eddiehaug](https://x.com/eddiehaug/status/2136953077668237717)）。
   - `@dorukancs` 指出云端 Agent 无法访问模拟器，限制了移动端带录屏 PR 的自验闭环（[@dorukancs](https://x.com/dorukancs/status/2136786166234194225)）；`@dperetti` 希望终端能无缝切入运行中的云端会话（[@dperetti](https://x.com/dperetti/status/2136828249825309002)）。
   - `@ranme100` 提出非代码场景难题：技术支持工单的真实根因往往延迟很久才确认，如何套用 Tip 1 的即时自验证（[@ranme100](https://x.com/ranme100/status/2136932795402551423)）。

6. **补充实践与对“教程化/高强度工作”的调侃质疑**
   - `@GMusliaj` 推荐搭配 `/insights` 复盘全项目使用习惯，据此调整全局 `CLAUDE.md` 并把重复操作沉淀为 skill（[@GMusliaj](https://x.com/GMusliaj/status/2136767565036716062)）。
   - `@samuelhyravy` 分享对照 Boris Cherny 12 习惯的自查得分（总分 72%），最弱项是“给目标不给步骤”（50%）和“按数字优化”（45%）（[@samuelhyravy](https://x.com/samuelhyravy/status/2136726076063904138)）。
   - 质疑声音方面，`@todayaftertoday` 认为文章更像简化版，质疑如何扩展到数千 Agent（[@todayaftertoday](https://x.com/todayaftertoday/status/2136979958433976539)）；`@AncestorStoic` 吐槽听起来像照搬文档（[@AncestorStoic](https://x.com/AncestorStoic/status/2136743597537894754)）；`@mvanhorn`、`@iASHeeesh`、`@overshadowed_x` 等则幽默吐槽“求求让我们歇几天/摸摸草吧”（[@mvanhorn](https://x.com/mvanhorn/status/2136725008831680889)）。

### 5. 实操建议 / 共识提炼

- **先把“启动+验活”技能化，并优先加速反馈环**：Stop hook 务必保持秒级（如精简子集或迁移至更快测试运行器），否则慢测试和暴涨 CI 账单会先拖垮工作流。
- **关键改动坚持“双 Agent 反驳 + 人工审批生产边界”**：高风险模块不要让同一个会话自批作业；涉及生产部署与数据库写入仍保留人工批准闸门。
- **使用 `/ship` 前养成显式检查习惯**：先跑 `git status`、注意内容级密钥扫描盲区，并给分支配置保护规则。
- **定期给规则和技能“做减法与去重”**：合并重复注入的全局/项目/插件规则，善用 `/doctor prompt-audit` 与 `/insights` 防止 `CLAUDE.md` 臃肿失灵。
