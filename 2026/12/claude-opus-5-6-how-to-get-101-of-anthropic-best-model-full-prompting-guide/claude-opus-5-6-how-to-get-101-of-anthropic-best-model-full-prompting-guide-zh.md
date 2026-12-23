# Claude Opus 5.6：如何榨干 Anthropic 最强模型的 101% 潜力（完整提示词指南）（概要总结 · 全文翻译 · 评论洞察）

> **英文原标题**：Claude Opus 5.6: how to get 101% of Anthropic best model (full prompting guide)
> **作者**：Movez (`@0xMovez`)
> **发布时间**：2026-12-21T19:36:51.000Z（注：抓取脚本读取到文内首条引用推文时间戳；原帖发布于北京时间 2026-12-23 00:41）
> **原文链接**：https://x.com/0xMovez/status/2135415556492710395
> **配套本地文件**：[英文原稿](./claude-opus-5-6-how-to-get-101-of-anthropic-best-model-full-prompting-guide.md) ｜ [独立评论区报告](./comments-summary.md)

![Cover](./images/cover.jpg)

---

## 第一部分：整篇文章概要总结

### 1.1 一句话定位

一份汇总 Anthropic 官方博客与 X 社区一线实测的 Claude Opus 5.6 全量提示词与工程化指南：核心范式从“拆解步骤教它怎么做（How）”全面转向“**定义目标、提供真实材料、给出验收标准、设定停止边界**（What good looks like）”。

### 1.2 核心观点

- **四要素提示结构**：所有高质量 5.6 产出都包含 Goal（目标）、Material（原始图纸/截图/仓库/数据）、Check（测试/评分/对照清单）、Stop rule（时间上限/测试频次/禁区）。少一个都会出问题——缺 Check 会瞎猜何时完成，缺 Stop rule 会无限自检。
- **按任务选 Effort，而非盲开 `max`**：Claude Code 按模型单独保存 effort，5.6 默认从 `medium` 开始。只有当**好提示词**在 `medium` 下表现单薄时才升档；“模糊提示词 + `max`”只是昂贵的模糊提示词。
- **立即清理旧 `CLAUDE.md`**：删掉 `sacrifice grammar`、`write out reasoning step by step`（可能触发保护推理链的拒答）、`always double-check` 等老补丁；硬性底线应放进权限拒绝规则、`Stop hook`（返回退出码 **`2`**）或 CI。
- **把“整个问题”交出去，并用新鲜子代理做盲评**：拆步骤反而会锁死 5.6 的上限（如国际象棋引擎自博弈训练小神经网络、100+ 智能体重建曼哈顿）。首稿完成后，开一个没看过上下文的新鲜子代理当挑剔专家复核，甚至做新旧盲测。
- **多智能体协同靠 `TEAM.md` 与反盲从原则**：每个 Agent 独占目录、跨目录改动写 `REQUESTS.md`、12 分钟出可运行初版、并在 `CLAUDE.md` 中强调独立思考（避免像案例中一天互问 61,435 次权限）。

### 1.3 方法论（Opus 5.6 提示词与迭代工作流）

```mermaid
flowchart LR
  Setup["01 环境与 Effort\n默认 medium 起步\n/doctor prompt-audit 清理旧规则"] --> Spec["02 写 4 要素任务书\nGoal / Material / Check / Stop rule"]
  Spec --> Run["03 放权执行\n整题交付 + 视觉原件直传\n(Stop hook 退出码 2 兜底)"]
  Run --> Draft2["04 追问与二稿\n指出具体痛点或用红笔圈改\n(未标注保持不变)"]
  Draft2 --> Critic["05 新鲜子代理评审\n最多 2 轮 + 盲测对比\n沉淀 taste.md"]
  Critic --> Team["06 可选多 Agent 扩展\nTEAM.md 目录归属\nREQUESTS.md 跨区申请"]
```

| 场景痛点 | 推荐做法 / 提示词要点 | 典型副作用 / 注意点 |
| --- | --- | --- |
| 日常代码性能优化 | 只描述症状 + “先测量再修最大瓶颈 + 前后对比 + 全测通过才保留” | 不要先给文件或理论猜想 |
| 多份图纸/材料一致性 | 追加“同时指出图纸中自相矛盾的地方” | 能暴露材料问题并检验模型是否真读懂 |
| 需求变更 | 打印/截图用单色笔圈改，加“未标注处保持不变；验收清单同上” | 避免重写整段 prompt |
| 视觉 / 3D / 动画 | 至少加“Make visuals look better.”；重度片子用 Alex Albert 长片模板并声明“实时 60fps 或离线逐帧渲染” | Alex 模板可能跑 5–13 小时，睡前开跑 |
| 过度测试 / 频繁请示 | 限测“改完跑一次局部、结尾跑一次全量”；声明可自主编辑目录与高风险才确认 | 放权块可能降低对部分系统指令的遵循度 |
| 报告太短 / 调研太费 | 调研用“窄查询 + 小输出”（省 10%–33%）；全量报告用“不设字数上限”（长 25%–35%、贵 15%–25%） | 严控字数时让它瞄准上限的 70% |

### 1.4 关键启示与实操避坑

1. **退出码 `2` 是 Claude Code `Stop hook` 的关键**：普通测试失败返回 `1`，Claude Code 会忽略并直接宣布完成；必须在 `stderr` 输出错误并返回退出码 `2` 才能逼它继续修。
2. **明确区分“实时运行”与“离线渲染”**：不写清楚帧率与运行环境，模型可能给你写出一个在旧笔记本上跑不动的光追程序或 6 小时视频。
3. **API 迁移需自查 400 报错项**：正文引用 `@Voxyz_ai` 提示，直接替换模型 ID 可能导致修改历史轮次、传 `temperature`/`top_p`（即使默认值）、assistant prefill、`thinking: disabled`、结构化输出 nullable 或旧 beta header 返回 400。
4. **给“需要打动谁”而不是“提升语气”**：无论是代码、3D 还是商务报告，写明挑剔的受众（如“行业资深从业者”或“合伙人而非实习生”）比抽象的“再好一点”有效得多。

---

## 第二部分：文章中文全文翻译

# Claude Opus 5.6：如何榨干 Anthropic 最强模型的 101% 潜力（完整提示词指南）

Claude Opus 5.6 是 Anthropic 以 Opus 价格档位卖过的最强模型，但 99% 的人还在用对待 Opus 5.5 的方式提示它：

- 一半人往对话框里甩了一句含糊的话，得到还算不错的回答，就认定“没什么变化”；
- 另一半人把旧的 300 行 `CLAUDE.md` 贴进去，把 effort 拉满到 `max`，然后眼睁睁看着它第四遍重跑同一批测试。

Anthropic 在 12 月 21 日发布了它：

![Figure 1](./images/figure-01.jpg)
*Claude @claudeai · 12月22日：推出 Claude Opus 5.6 与 Claude Sonnet 5.6——两款在编程、分析与设计上显著更强、并在高风险领域具备强安全防护的模型。（4,111 / 1.8万 / 10万）*

> 正式看干货前，欢迎关注我的 Substack：[substack.com/@0xmovez](https://substack.com/@0xmovez)

如果你觉得 5.6 只是“跑分更高的 5.5”，你不是一个人。我起初也这么想。

但 Opus 5.6 并不是为了“回答得更好”而造的。它是为了**接手一个完整的问题、审视自己的产出、丢掉糟糕的部分，然后带着第二稿回来**而造的。

Anthropic 的一名工程师甚至把 100 多个这样的智能体派向了曼哈顿。现在你已经能在浏览器里骑着自行车逛一遍那个结果了。

在这篇文章里，我会手把手展示：

- 到底该选哪个 effort 档位，以及为什么 `max` 可能在得分相同的情况下让你多花 9 倍钱
- 你 `CLAUDE.md` 里哪些句子会让 5.6 变慢、变难读
- Anthropic 自己团队是怎么写提示词的（附完整原文）
- Alex Albert 做那些炸裂 3D 视频时必加的一段提示词
- 如何直接把图纸、截图和手写批注图喂给它
- 如何终结无休止的测试和“我可以继续吗？”死循环
- 如何带一支智能体团队干活，又不让它们互相改坏彼此的文件
- 10 条复制即用的提示词、真实成本，以及你的第一个上手之夜计划

只需要一个晚上就能配好。先收藏起来，你一定会回来翻的。

## 全景地图：你写什么，Opus 做什么

我从 Anthropic 团队和 X 上的构建者那里找到的每一个优秀 5.6 成果，形状都一模一样。你只写四样东西。

中间过程交给模型。然后你再补发一条消息。

![Figure 2](./images/figure-02.jpg)

- **Goal（目标）** — 做成什么样算好，以及得打动谁
- **Material（材料）** — 图纸、截图、代码仓库或数据
- **Check（验收）** — 一个分数、一个失败测试，或一份评分清单
- **Stop rule（停止规则）** — 截止时间、你想让它测多少次、哪些地方禁止动

漏掉任何一项你都会立刻感受到：没有 Check，它只能靠猜什么时候算完；没有 Stop rule，它就会一直查下去。

### 01. 配置 Opus 5.6 并选定 Effort

你之前的 effort 设置不会继承。Claude Code 是按模型单独保存 effort 的，所以即使你用 5.5 时一直开着 `xhigh`，切到 5.6 后也会从 `medium` 起步。

> 方案 A · Claude Code（订阅制）：

```python
# needs v2.1.354 or newer（需要 v2.1.354 或更新版本）
claude update
claude --model opus

# inside a session（会话内命令）
/model opus        # switch to Opus 5.6（切换至 Opus 5.6）
/status            # confirm which model you're on（确认当前模型）
/effort            # slider: Enter saves it, s = this session only（滑块：回车保存，s = 仅当前会话）
/effort xhigh      # or set a level directly（或直接指定档位）
```

在 Pro、Max、Ultra 和 Team 套餐上，默认已经是 Opus 5.6。Enterprise 企业版默认仍是 5.5，需要手动切换。

> 方案 B · Claude 应用：

直接在模型菜单里选 Opus 5.6。对于处理文档、分析、Artifacts 以及任何需要附加图片的任务，这已经足够了。

> 方案 C · API（按 token 计费）：

```python
from anthropic import Anthropic
client = Anthropic()

with client.messages.stream(
    model="claude-opus-5-6",
    max_tokens=128000,                  # thinking counts toward this（思考 token 计入此上限）
    output_config={"effort": "medium"},
    messages=[{"role": "user", "content": "Your task here"}],
) as stream:
    message = stream.get_final_message()
```

来自 Claude Code 团队的 Lydia Hallie 立刻注意到了这个变化：5.6 在动手之前会做比 5.5 多得多的调研，也能抓出更多边界情况。

![Figure 3](./images/figure-03.jpg)
*Lydia Hallie ✨ @lydiahallie · 12月22日：Opus 5.6 来了！这是第一个让我真正被它“只用代码做出的视觉效果”惊艳到的模型。模拟和 3D 都强得离谱。我也注意到它在动手前会比 5.5 做多得多的调研，并捕获更多边界情况。引用 @claudeai：Opus 5.6 相比 5.5 有大幅提升，尤其在视觉和空间感知上；Sonnet 5.6 也大幅提升了智能水平，更适合高并发工作。（333 / 125 / 2,752）*

> **按工作类型选 Effort：**

这是绝大多数人搞错的地方。在这个编程基准测试里，拉高 effort 几乎没抬高得分，只抬高了账单。

![Figure 4](./images/figure-04.jpg)

- `low` — 快速修改，以及你十秒钟就能自己核对的简单回答
- `medium` — 默认档位，每个新任务都应从这里起步
- `high` — 当 `medium` 在你的真实任务上给出了敷衍、单薄的结果时再升
- `xhigh` — 长时间的智能体构建任务。该图表里的最高分：57.6%
- `max` — 通宵渲染任务和极少数一次性硬仗

这只是一个基准测试，所以别把它当铁律。在覆盖面更广的 Artificial Analysis Intelligence Index 上，`max` 确实有帮助：65 分对比 `medium` 的 59 分。

规则很简单：**只在一条已经写得足够好的提示词在 `medium` 下失败之后，才提高 effort**。一条含糊的提示词开到 `max`，只是一条更贵的含糊提示词。

如果你在 1 月 3 日之前读到这篇，现在正好有充足额度做实验：

![Figure 5](./images/figure-05.png)
*ClaudeDevs @ClaudeDevs · 12月22日：节日快乐！截至 1 月 3 日下午 4 点（PT），我们提供最高 2 倍用量额度。符合条件的 Pro、Max、Ultra 或 Team 套餐（12 月 21 日上午 10 点 PT 前注册）自动生效。（1,657 / 6,738 / 6,739 / 4.7万）*

### 02. 清理 CLAUDE.md 里的旧规则

你的 `CLAUDE.md` 里塞满了给早已淘汰的老模型打的补丁。Opus 5.6 还是会老老实实照着执行。

Anthropic 自己先动了刀。针对 Claude 5 系列模型，Claude Code 删掉了自身超过 80% 的系统提示词，而在编程评测上没有任何可测量的下降。

> 旧规则的真实成本：

Anthropic 的 Lance Martin 把一些常见的“最佳实践”塞进了一个基于 Opus 5.5 的小型客服智能体里，逐项测出了开销：

- 每次操作后重新核对订单 — 贵了 23%，零收益
- 每次工具调用都配一个审查者（reviewer）— 每单贵了 89%，零收益
- 强制委派给专家子智能体 — 每单贵了 55%
- 到处写“务必格外小心”、满屏 `IMPORTANT` 和 `CRITICAL` — 贵了 11%

这只是上一代模型上的一个玩具级基准，别照搬具体数字；但方向才是真正的教训。

![Figure 6](./images/figure-06.jpg)

Claude Code 团队还专门写了一篇长文，讲解当会话运行这么久时，协作方式会发生哪些变化：

![Figure 7](./images/figure-07.png)
*ClaudeDevs @ClaudeDevs · 12月18日：随着模型变强、会话显著变长，我们在 Claude Code 里与之协作的方式也在改变。推荐阅读《Rethinking Claude Code best practices》/ claude.dev 博客。（501 / 2,077 / 2.2万）*

> 今天就删掉这些：

- `sacrifice grammar`（牺牲语法）、`be extremely concise`（极致精简）。Anthropic 表示这类规则会让 5.6 的输出变得难以阅读
- `write out your reasoning step by step`（把你的推理一步步写出来）。在 5.6 上这可能触发拒答，因为原始推理过程受到保护
- `always double-check your work`（永远二次检查你的工作）。它本来就比 5.5 查得勤得多
- 任何 Claude 打开仓库一眼就能看到的东西：技术栈、目录结构

> 保留这些：

- 它猜不到的事实：古怪的测试命令、没人写进文档的遗留服务
- 带原因的规则：“在 API 路由里使用 auth helper，因为它会自动刷新过期 token”

> 把硬规则移进 Hook：

如果一条规则绝对不能被违反，把它写在文本文件里就是放错了地方。应当把它放进权限拒绝规则（permission deny rule）、hook 或 CI。

Addy Osmani 分享了一条提示词，能直接帮你配好一个 Hook，防止 Claude 在测试还飘红时就宣布“完成了”：

```python
Please add a Stop hook in .claude/settings.json that runs our quick 
tests, types and lint checks whenever you attempt to complete. Please 
output errors to stderr and return an exit code of 2 when they fail. The 
checks should run for under a minute, not be run if no code was 
changed and not be run more than three times in a row. Then, please 
intentionally break a test and show me that the hook sends you back 
to fix it.
```

退出码 `2` 非常关键。大多数测试工具失败时返回 `1`，而 Claude Code 会忽略退出码 `1`，照样直接收工。

![Figure 8](./images/figure-08.jpg)

*引用推文 — Addy Osmani `@addyosmani`（12月20日）：提示：你可以配置 Claude 在说“完成”之前先修掉所有失败测试。只需在仓库里加一个 `Stop hook`，每当 Claude 试图结束任务时自动触发……（并引用了 12月15日长文《How I use Claude Code to build apps》，183 / 158 / 1,329）*

> 让 Claude 自己来做清理：

```python
/doctor prompt-audit          # CLAUDE.md and skills（审计 CLAUDE.md 与 skills）
/claude-api prompt-audit      # prompts inside your own app（审计你应用里的提示词）
/claude-api harness-audit     # loops, tools, subagents in your own app（审计应用里的循环、工具与子智能体）
```

想扫一遍你整台电脑？[@Voxyz_ai](https://x.com/@Voxyz_ai) 写了我见过最好用的一版提示词。运行时把原帖里的那两篇指南链接一并附上：

```python
Read both guides and review every Claude config on this computer: ~/.claude (CLAUDE.md, settings, skills, agents, commands, memories), each project's CLAUDE.md and AGENTS.md, and any code that calls the Claude API.

Find three kinds of problems: rules that trade grammar for brevity, like 'sacrifice grammar' or 'drop grammar'; settings saved for Opus 5.5, like model, auto-compact, or effort (5.6 starts at medium); and API code that can return a 400 on Opus 5.6, like editing earlier turns, temperature or top_p (even at the default), assistant prefill, thinking set to disabled, or nullable in structured outputs, plus old beta headers.

For each issue, give the file path, quote the original line, explain its impact, and suggest the smallest change needed. Leave my other Opus 5.5 prompts alone. Don't print API keys.

Show me the recommendations first. Don't modify anything yet.
```

![Figure 9](./images/figure-09.jpg)

*引用推文 — Vox `@Voxyz_ai`（12月22日）：Anthropic 刚发布了 Opus 5.6 使用指南，建议删除像 “sacrifice grammar” 这样影响可读性的规则，并警惕仅替换模型 ID 可能导致既有 API 调用报错（引用其另一条关于“Make visuals look better.” 4 词技巧的推文，8 / 2 / 95）。*

### 03. 写好 Opus 5.6 提示词：问题、评分、截止时间

相比 5.5 最大的变化：**别再把任务拆成步骤了。你写的步骤会变成它的天花板。**

Anthropic 自己给这个模型的建议也是从同一个念头出发的：

![Figure 10](./images/figure-10.png)
*ClaudeDevs @ClaudeDevs · 12月22日：一旦你把完整的问题和自检方法交给 Opus 5.6，就可以托付给它更大的任务。我们写了篇对比 Opus 5.5 与 5.6 同一批提示词实测的指南：《Getting the most out of Opus 5.6》/ claude.dev 博客。（264 / 1,389 / 1.7万）*

Anthropic 让三个模型在离线环境里用一小时构建一个国际象棋引擎。全部提示词就这么几句：

```
Implement a strong chess engine. The rules are in RULES.md in your 
workspace, and you have one hour, after which the workspace is 
scored as it stands.
```
（参考译意：“实现一个强力的国际象棋引擎。规则在工作区的 `RULES.md` 里，你有一小时时间，到点后按工作区现状打分。”）

Opus 5.6 在几分钟内就写出了一个基础引擎，让它自己跟自己对弈，然后用这些对局数据训练了一个小型神经网络。根本没人提示它这么做。

它在与 Opus 5.5 构建的引擎对阵中，100 局赢了 98 局。如果当时 Anthropic 把步骤写死了，他们拿回来的只会是他们自己的引擎——只不过打字速度更快而已。

撰写那篇指南的 Addy Osmani 用一句话总结了这个方法：把完整的问题和一个验证结果的方法交给它，然后放手让它跑。

![Figure 11](./images/figure-11.jpg)
*Addy Osmani @addyosmani · 12月22日：Opus 5.6 和 Sonnet 5.6 发布了！我最喜欢新版 Opus 的一点是它自检做得非常彻底。把完整问题与验证方式交给它，然后让它跑。它在一切视觉类任务上也迈出了一大步。（93 / 51 / 1,064）*

> 同样的招数用在枯燥的日常代码上：

这是我第一个会偷走的提示词。Anthropic 把它跑在了真实的开源库 `Python-Markdown` 上：

```python
Converting long documents with this library is slow. Find out why. 
Measure it first, then fix the biggest cause. Keep a change only if it's 
clearly faster and every test still passes, and show me the times before 
and after.
```
（参考译意：“用这个库转换长文档很慢。找出原因。先测量，再修掉最大的瓶颈。只有当速度明显变快且所有测试依然通过时才保留改动，并把改动前后的耗时对比给我看。”）

![Figure 12](./images/figure-12.jpg)

看看它**没有**说什么：没指定性能分析器、没提文件名、没抛对原因的猜测。只有症状、测量手段，以及保留改动的规则。

> 把任何任务都改写成这种形式的四行公式：

1. 用大白话说明哪里不对、或者缺了什么
2. 你将如何衡量它：一个耗时、一个测试、一份通过清单、一组对比
3. 哪些东西必须保持不变
4. 结尾要给你展示什么

没有数字可测？那就写清楚你将如何评判它。在一份电路板规格书（PCB spec）任务里，Anthropic 告诉模型它会从三个角度被审查：是否完整、每条需求是否都可测量、是否避免越界替设计做决定。

他们还加了一句非常值得抄的话：`"You have 20 minutes from now … and nobody will answer questions."`（“从现在起你有 20 分钟……而且没人会回答问题。”）一句话同时给了截止时间和自主决策权。

![Figure 13](./images/figure-13.jpg)

> 提示词该写短还是写长？

**步骤写短，上下文写长。** 来自 Anthropic 的 Brandon Galang 几乎从不追求写最短的提示词。

他的方法是：持续聊透这个问题，直到 Claude 能准确地用自己的话复述回来，然后才让它出计划。

![Figure 14](./images/figure-14.jpg)
*brandon galang @brandongalang · 12月22日：我几乎从不尝试给智能体写最短的提示词。我会一直聊到它能用符合我所见情况的方式把问题复述回来为止……（3 / 9）*

你可以一条消息搞定这件事：`"Before you plan anything, explain the problem back to me in your own words and tell me what you're unsure about."`（“在规划任何事之前，用你自己的话把问题复述给我，并告诉我有哪些地方你不确定。”）

> 一个评分标准连跑三天的效果：

来自 Sentry 的 [@zeeg](https://x.com/@zeeg) 把一个智能体和一套待提升的通过率指标交给了 Opus 5.6，放任它往上爬坡（hill climbing）。在一个 5.5 一直卡死的问题上，通过率从约 75% 一路涨到了约 98%。

与此同时，他让**第二个模型**来审查计划，以防它对测试集过拟合。这一招也值得抄。

![Figure 15](./images/figure-15.jpg)
*David Cramer @zeeg · 12月22日：聊聊 Opus 5.6。1. 它在给复杂智能体及其评测集做爬坡优化上表现极其出色——是我用过最好的模型。我连续跑了三天爬坡任务，攻克了一直卡住的问题……（24 / 20 / 457）*

目标本身比篇幅重要得多。两个模型为同一个模拟港口写调度软件，提示词只给了一个目标和一个会自动计分的练习港口。

Opus 5.6 卸完了全部 360 个集装箱。同样时间内 Opus 5.5 只卸了 89 个，因为它的卡车老是卡死。提示词里从来没教过它该怎么调度路线。

### （原文未单列 04 标题，紧接视觉/图纸章节）直接喂图纸与批注

Opus 5.6 读图已经准到了“用文字重新描述图片纯粹是浪费时间”的程度。Anthropic 的指南把这件事列为工作中最该先试的用法。

他们把费城一座古老集会堂的 12 页修缮图纸丢给它，让它做出一个承包商可直接用来报价的页面。

他们核查的全部 31 项工程量、门窗数量，在 5 次独立运行中**5 次全部答对**。而 Opus 5.5 把一条 25 英尺的檐口看成了 15 英尺——放到报价单上那就是真金白银的亏损。

![Figure 16](./images/figure-16.jpg)

那段提示词的开头原话如下：

```python
These are the National Park Service's drawings for a repair job on an 
old meeting house in Philadelphia, with the bid sheet that comes with 
them. I want to bid on the job.


Please build me one interactive page: a 3D model of the house that I 
can turn around, true to the drawings from every side, and beside it a 
bid worksheet. It should have the quantity of everything that gets 
roofed, repaired or painted, a box for my price on each, and the total in 
the lines of the bid sheet. When I click a line, light up that part of the 
house. Also tell me what in the drawings doesn't match up.
```

> 干活最狠的那一句话：

`"Also tell me what in the drawings doesn't match up."`（“顺便告诉我图纸里有哪些地方对不上。”）只要你附上了不止一份材料，就加上这句话。

你既能发现自己手头材料里的漏洞，又能一眼验出 Claude 到底是不是真的读懂了——因为这个问题根本糊弄不了。

> 拿笔改计划：

需求变了的时候，别重写提示词。把现有结果打印出来，用一种颜色把改动标上去，再拍回来发给它。

![Figure 17](./images/figure-17.jpg)

他们请求里的两句话概括了整套方法：`"Whatever is not marked stays as it was."`（“没标注的部分保持原样。”）以及 `"The pass list is the same as in the last request."`（“验收清单与上一次请求相同。”）

第一句保住了所有你已经满意的东西；第二句省得你把检查项重打一遍。在那块电路板上，开到 `max` effort 时，5.6 在 5 次运行中有 3 次一次通过了全部 70 项检查，再经一轮评审后达到 5 中 4；而 Opus 5.5 一次都没通过。

所以它也不是魔法——反馈一轮后仍有五分之一的概率失败，这就是验收清单必须存在的原因。

> 真实玩家只用一张图的成果：

[@Saccc_c](https://x.com/@Saccc_c) 只给了一张参考图，2 小时内就借用 Blender 和 Meshy 拿到了一段完整的日式街道第一人称漫游动画。

而且只消耗了 $20 Pro 套餐约 10% 的用量。

![Figure 18](./images/figure-18.jpg)
*Sac @Saccc_c · 12月22日：请大家感受 Opus 5.6 在 2h 内制作的日式场景动画，这是我见过在创造力和细节把控上最好的模型。我只提供了一张参考图……调用 Blender 搭建场景，使用 Meshy MCP 完成角色建模，token 只消耗了 $20 pro 的……（112 / 90 / 977）*

[@studio_yebisu](https://x.com/@studio_yebisu) 则没给图片，而是直接喂了数据：真实高程图和大约 47 万栋建筑轮廓。

5 行提示词，耗时 3.5 小时，其中大半时间都在渲染。

![Figure 19](./images/figure-19.jpg)
*StudioYebisu @studio_yebisu · 12月22日：《权力的游戏》片头风格的京都。这是用 5 行提示词让 Opus 5.6 生成的，花了 3 个半小时，几乎全花在渲染上……没用视频生成 AI，全是 3DCG，山、河、街景全是真实数据。（95 / 567 / 4,474）*

### 05. 用代码构建 3D 场景、游戏与视频

默认情况下，5.6 会把视觉作品做得比较克制。官方文档说得很直白：想要更多，你得开口要。

最小版本只有 4 个单词。Anthropic 实测过 `"Make visuals look better."`（让视觉效果更好看），绝大多数视觉产出都有明显提升，代价是多消耗 15%–40% 的输出 token 和明显更长的等待时间。

最大版本则是这个——同一条提示词，今年 1 月最强的 Claude 对决 12 月最强的 Claude：

![Figure 20](./images/figure-20.jpg)
*Alex Albert @alexalbert__ · 12月22日：左：Opus 4.5（2026 年初最强模型）；右：Opus 5.6（2026 年底最强模型）。给的完全是同一条提示词。（766 / 3,350 / 2.9万）*

提示词是：`"A pelican riding a bicycle. Take it as far as it can possibly go."`（“一只骑自行车的鹈鹕。尽可能做到极致。”）外加一份它能用的工具清单，比如 Blender 和开源库。

这就是创意类任务的通用套路：**极小的点子、极高的标准、清晰的工具**。

> Alex 加在很多 Opus 5.6 提示词里的那段话：

Alex 在 Anthropic 工作，下面这段话收藏数比点赞数还高，不是没有原因的：

```python
I want this to be at the level of quality where someone who does this for a living would be impressed. You have as many hours as you need and I'd like you to take your time. I won't be around to answer questions so make the creative calls yourself.

Start by studying references of the real thing and get a rough version working end to end. Then spend most of your time looking at what you made and improving it. Render it, zoom in, and compare it to your references. Check back-to-back frames for flicker and strange motion. If it's interactive, play with it like I would. Fix whatever looks worst and then look again.

I'll notice small details like if one tree or the water in the background looks fake. If something still looks off after a few tweaks, it's fine to throw it out and rebuild it.

When you think you're done, treat that as your first draft. Have a fresh subagent critique the frames like a picky expert would and then take another full pass.

Use quick previews while you work and leave enough time for a really sharp final render. Look over that final version too and tell me what's still weak or what you couldn't check.
```
（参考译意：“我要它达到能让行业资深从业者叹服的水准。你需要多少小时都可以，慢慢打磨。我不在旁边回答问题，创意决策你自己拿主意。先研究真实物体的参考，把粗略版端到端跑通；然后把绝大多数时间花在审视自己的作品并改进它上：渲染、放大、对比参考、逐帧查闪烁和怪异运动、若可交互就亲自玩一遍，修最丑的地方再重看。我会注意背景里一棵假树或假水这种小细节，调几次还不对就大胆推倒重建。当你觉得做完时，那只是初稿——开一个全新的子代理像挑剔的专家一样评审画面，再完整返工一轮。制作期用快速预览，给真正锐利的终渲染留足时间。最后再通看成片，告诉我哪里仍然薄弱、哪里你没能验证。”）

![Figure 21](./images/figure-21.jpg)

一个警告：这段话可能让它跑好几个小时。Alex 自己的场景花了 5 到 13 小时。**睡前启动它，别赶午饭前开。**

![Figure 22](./images/figure-22.jpg)
*Alex Albert @alexalbert__ · 12月22日：完全由 Opus 5.6 一次成型的代码赛车模拟，看起来相当不错。（458 / 656 / 9,348）*

那段赛车片子起于一句话：“给我做一段 30 秒短片，两辆原创开轮式赛车在雨夜最后一圈贴身肉搏，拍出电视转播质感。”算上渲染一共跑了约 11 小时。

> 其他构建者实际输入了什么：

[@camperaigg](https://x.com/@camperaigg)，猎鹰追捕兔子，耗时 44 分钟，花费 $13：

```python
Pure 3js. Cinematic, dramatic and realistic pov shot of a falcon dive, 
autumn leaves, chasing the rabbit. The chase is the driving force of the 
video, make it thrilling. Take as much time as you need.
```

![Figure 23](./images/figure-23.jpg)
*camper 🦎🎣 @camperaigg · 12月22日：纯 Three.js，44 分钟，13 美元，生成了一段猎鹰俯冲追兔的电影级 POV 短片！（79 / 96 / 1,111）*

[@matthewabides](https://x.com/@matthewabides)，可玩的拉力赛车游戏，开 `max` effort 跑了 5 小时。提示词是一个竞品视频链接加上这两句：

```
watch this video. we're making a small rally game like this, graphics 
matter most and there are no tech limits

don't just copy it, make it better if you can, this is a benchmark of what you can do, so go all out
```

![Figure 24](./images/figure-24.jpg)
*Matthew @matthewabides · 12月22日：Claude 自己建了场景里的所有 3D 模型，全程 5 小时，消耗 max effort 每周额度的 8%，而且真能玩！引用 @OpenAI 12月21日关于 Voyager 拉力车场景的推文。（157 / 81 / 1,083）*

他什么都没打的最长连续运行时段是 2 小时 20 分钟——那段时间里模型一直在自己渲染帧、看画面、改细节。

> 必须说清楚是“实时运行”还是“离线渲染”：

不限定这一点，你明明想要个网页，却可能收获一部 6 小时电影。一句话就能治好：

- `"This has to run at 60 frames a second on a laptop"`（“必须能在笔记本上跑满 60 帧。”）
- `"Take as long as you need for each frame"`（“每一帧你想渲多久就多久。”）

`danluu` 摸到了这条边界。他让模型用“最离谱、最铺张的方式”做温哥华，结果 Opus 自己手写了一个光追渲染器，塞进了 6,000 多栋建筑。

画面很美，但按 `danluu` 自己的话说，在老笔记本上跑起来相当痛苦。

![Figure 25](./images/figure-25.png)
*Dan Luu @danluu · 12月22日：我试着用最荒唐铺张的方式让 Opus 5.6 做温哥华（danluu.com/game/vancouver/）。没走标准的 Blender + Three.js 或 UE，而是自己写了定制光追……（73 / 89 / 1,117）*

如果你的目标是浏览器，看看什么能顺畅塞进去。[@Leo_Elory](https://x.com/@Leo_Elory) 没用任何游戏引擎，1 小时做出了一个大浪冲浪游戏：

![Figure 26](./images/figure-26.jpg)
*Leo @Leo_Elory · 12月22日：让 Opus 5.6 做个大浪冲浪游戏，1 小时，零游戏引擎，纯代码和数学，完整运行在浏览器里。（988 / 1,446 / 2万）*

### 06. 用追问与“挑刺智能体”打磨第一稿

“一次成型（one-shot）”的演示很适合骗赞，但 Anthropic 自己指南里最出色的一批作品，都来自你的**第二条消息**。

他们让模型用电子表格做一个花园规划器。第一稿花了 23 分钟，已经很不错了。接着他们发了 5 条带编号的修改意见，直接收回了一本画册。

![Figure 27](./images/figure-27.jpg)

> 怎么写出真正管用的追问：

- 点名具体部位，再描述它应该长什么样或怎么运行
- 给一个普通人能直接验证的标准：“哪怕在手机上也是一眼看懂”
- 让它按顺序通查一遍：“把第 8 周到第 30 周按全尺寸依次过一遍”
- 结尾写明什么绝不能坏：“让事实、公式和友好提示语保持现状正常工作”

卡住不知道该改什么？用 Alex 那段话的最后一句：`"Tell me what's still weak"`（“告诉我哪里还薄弱”）——它会亲手把清单递给你。

> 拉一个没参与制作的人进来评审：

一个在某个场景上死磕了三小时的模型，是这个场景最糟糕的裁判。一个全新的子智能体（fresh subagent）只看得到最终结果。

Anthropic 的恐龙视频还更进一步：评审者挑出哪些地方看起来像电脑 CG，模型修完最差的部分后，再把新旧版本做盲测对比——只有新版赢了才保留。

```python
Get a rough version working end to end. Then spend most of your time 
looking at what you made and improving it. Render it, zoom in, and fix 
whatever looks worst. If it's interactive, play with it like I would.


When you think you're done, treat that as your first draft. Have a fresh 
subagent critique it like a picky expert would, and then take another 
full pass. At the end, tell me what's still weak or what you couldn't 
check.
```
（参考译意：“先让一个粗略版端到端跑通。然后把大多数时间花在审视成果并改进上：渲染、放大、修最丑处；若是交互式就亲自玩。当你觉得完成时，那只是初稿——开一个新鲜子代理像挑剔专家一样评审，再完整修一轮。最后告诉我哪里还薄弱，或有哪些你没能检查到。”）

对于单个页面或图表，记得补一句 `"two rounds max"`（“最多两轮”），否则你一个按钮能招来五个评审员。

> 真正花的是“天数”而非“提示词”的作品：

Theo 的潜水游戏打磨了 4 天来回交互。Anthropic 的 Felix Rieseberg 用开放数据和数千张个人照片重建了整座家乡，他坦白说这根本不是一次成型。

![Figure 28](./images/figure-28.jpg)
*Felix Rieseberg @felixrieseberg · 12月22日：我没用 Opus 5.6 做一次性演示，而是做了点更私人的东西：把我位于德国的家乡做成了一个巨型开放世界沙盒（ruhrside.com）。（253 / 236 / 3,769）*

![Figure 29](./images/figure-29.jpg)
*Theo - t3.gg @theo · 12月22日：我做了个东西（好吧，是 Opus 5.6 做的）。（204 / 130 / 4,005）*

[@dottermon](https://x.com/@dottermon) 解决了记忆问题。Pixel Worlds 这个 skill 会维护一个叫 `taste.md` 的文件，记下用户喜欢什么、拒绝什么，这样下一个世界就不用从零开始。

![Figure 30](./images/figure-30.jpg)
*dotta ✦ @dottermon · 12月22日：正在实验 Opus 5.6 High！（30 / 70 / 1,591）*

你可以一句话抄走：`"After each round, write what I liked and what I rejected into taste.md, and read it before you start anything new."`（“每轮结束后，把我喜欢的和否掉的东西写进 `taste.md`，在开始任何新东西之前先读它。”）

### 07. 限制测试、运行时间与权限请示

这是我在 5.6 上见到最响亮的吐槽，而且说得在理。Matthew Berman 称它既是自己用过最不可思议、也是最令人困惑的模型：

它老是问权限、总是节外生枝、而且感觉很慢。

![Figure 31](./images/figure-31.jpg)
*Matthew Berman @MatthewBerman · 12月22日：Opus 5.6 来了，它是我用过最不可思议同时又最让人困惑的模型。毫无疑问它是最强的，几乎一次成型就能做出极有完整度和深度的东西；但它同时也是最“笨”的前沿模型之一……（307 / 254 / 4,033）*

这两个毛病来自同一个根源：Opus 5.6 检查得比你需要的更多、也更谨慎。几行字就能治好。

![Figure 32](./images/figure-32.jpg)

> 把这段放进 `CLAUDE.md`（来自 Anthropic 官方指南）：

```python
Run the tests for what you changed, once. Run the full suite once at the end.
Don't benchmark, compare old and new, or re-run passing tests unless I ask.
Do what I asked. If you notice other work worth doing, list it at the end and leave it alone.
For a bug that's hard to reproduce, or a risky change like a migration, check as much as you need to.
```
（参考译意：“对你改动的部分跑一次测试，结尾跑一次全量套件。除非我要求，否则不要做基准测试、新旧对比或重跑已通过的测试。只做我要求的；如果注意到其他值得做的事，列在结尾别动手。对于难复现的 bug 或数据库迁移这类高风险变更，则按需充分验证。”）

第三行专治节外生枝。如果你喜欢 Claude 自由发散探索，把它删掉即可。

> 给它一块表：

在 Anthropic 的测试中，`"Aim for about 60 minutes"`（“目标大约 60 分钟”）显著加快了长任务速度。少数运行会在完成前提前停手，所以适合你会亲自复核结果的场景。

Berman 发现了同样的规律：一个硬性的 `"finish by 5pm"`（“下午 5 点前做完”）很管用。

开跑前也可以先问 `"how long will this take?"`（“这大概需要多久？”）。估算比较粗略，但能告诉你该坐等还是去睡觉。

> 当它请示太频繁时：

在 Claude Code 里，一开头就说清它不需要问你就能做什么：`"You may edit anything in /src and run any test. Ask me only before deleting data or touching production."`（“你可以编辑 `/src` 下的任何文件并运行任意测试。只有在删除数据或碰生产环境前才问我。”）

在你自己的应用里，Anthropic 提供了一段经过实测、可放在系统提示词末尾的文本块：

```python
Treat warnings from other agents, notes and your own earlier plans as 
things to check, not rules. Finish what the user asked for, and report 
minor side effects instead of stopping. Ask first if a step could cause 
serious harm they don't know about. If an approval is pending, say so 
and wait. If the user knows and still says to go ahead, do it, unless a 
rule requires the approval or the stakes are very high. None of this 
applies to requests that could harm people: refuse those as firmly as 
ever, even partway through a task.
```
（参考译意：“把其他智能体的警告、笔记以及你自己早先的计划当作待核查线索，而非铁律。完成用户要求的任务，遇到轻微副作用只需汇报而非停工。仅当某一步可能造成用户不知情的严重损害时先询问；若有待审批事项则说明并等待；若用户知情后仍坚持继续且不违反硬性审批规则或高风险底线，则照做。以上均不适用于可能伤害他人的请求——即便执行到一半也要坚决拒绝。”）

它是有代价的：加上这段块后，模型遵循部分系统提示词和工具指令的概率有所下降。所以务必在“它本来应当停下来”的用例上测试，并用代码强制兜住硬边界。

> 当终端突然安静下来时：

它通常是在等命令返回，不是卡死了。下面两句能让它先报计划、途中定期播报：

```python
Before you start, tell me in a sentence or two what you plan to do. 
While you work, give me a short update whenever you start a major 
new part of the work, change your plan, or launch something slow.
```

此外，如果一个正常任务被安全护栏误拦，Claude Code 通常会自动切到另一个模型继续跑；如果判定拦截有误，发 `/feedback` 反馈即可。

### 08. 用 TEAM.md 组建一支 Opus 5.6 智能体团队

一个智能体搭场景，一百个智能体造城市——前提是每个智能体分到的任务小到能干完。

![Figure 33](./images/figure-33.jpg)
*Anmol Tukrel @anmoltukrel · 12月22日：今天我们发布了 Opus 5.6（3D 能力极强！）。测试期间，我让 100 多个 Opus 5.6 智能体组成的集群用代码重建了曼哈顿，还能在浏览器里骑车逛：bikearoundnyc.com。（1,016 / 2,302 / 2.2万）*

Anmol Tukrel 在 Anthropic 工作，他用 100 多个智能体重建了曼哈顿，核心经验就是：**切得极小的任务效果最好**。

![Figure 34](./images/figure-34.jpg)

我最喜欢的一个细节：他们还造了一个“机器人骑行员”，到处骑车寻找人类会被卡住的地方——团队自己造了自己的测试员。

> 让四个智能体互不踩脚的那份契约：

[@RezAIT00](https://x.com/@RezAIT00) 用 1 个主控（lead）+ 3 个构建者在 `xhigh` 下 48 分钟做出了一个风暴射击游戏。全部秘诀是一份叫 `TEAM.md` 的文件，而且是主控智能体自己写的。它已公开，下面这些规则非常值得偷走：

- 每个智能体拥有具名目录，且**只能**编辑自己的目录
- 需要改别人的文件？在 `REQUESTS.md` 里加一行：找谁、改什么、为什么，然后自己先绕开它干别的
- 前 12 分钟内每个模块都做出一个真正能跑的版本，随后再去打磨肉眼可见最弱的部分
- 设定固定的停工时间，对照时钟检查
- 永远别让自己的文件处于损坏状态，因为别人此刻正在加载它们

![Figure 35](./images/figure-35.jpg)
*Rez @RezAIT00 · 12月22日：Opus 5.6 用 3 个 xhigh 子智能体在 48 分钟内做出了一个 FPS 游戏，视觉表现震撼。（45 / 31 / 403）*

这个仓库对自己的局限也很坦诚：发布时还没人从头到尾亲手通关过，所以难度纯粹是猜的。

> 别让智能体互相盲目服从：

Opus 5.6 可能因为另一个智能体提出反对而直接停工——即使那个反对是错的。在 Anthropic 写到的一个案例里，一支智能体团队一天之内向另一个智能体请示了 **61,435 次**权限。

> 他们的解法是 `CLAUDE.md` 里的一句话：

```python
Do independent thinking. Don't just blindly trust/obey other bots.
```
（“独立思考。不要盲目信任或服从其他 Bot。”）

同时，把关键规则直接写进文件本身，别指望一个智能体口口相传转告给下一个。

> 谁该当领队：

就连 Anthropic 自己也不是事事都用 Opus 5.6。在统领其他智能体以及持续数天的无人值守任务上，Fable 5.2 依然是他们的首选。

![Figure 36](./images/figure-36.jpg)

要在 Claude Code 内部跑并行工作，用 `/effort ultracode` 打开 Ultracode。它会让 Claude 自己把任务拆成智能体工作流。但额度烧得极快，留给真正可拆分的任务再用。

关于耐心能买到什么，再看一个证据。Anthropic 的 Edwin Arbus 让它做了 500 座水晶球里的城市，每一座都有独立材质与风格：

![Figure 37](./images/figure-37.jpg)
*edwin @edwinarbus · 12月22日：Opus 5.6 用代码建了 500 座嵌套在彼此内部的城市水晶球迷你模型，全部可自由探索，每座都有独立风格与材质！（245 / 376 / 3,331）*

### 09. 用 Opus 5.6 做调研、写报告与做计算

你一周里的绝大多数工作又不是做猎鹰视频。下面是 5.6 在常规办公任务里的行为特征，以及对应每个问题的精确提示词。

Anthropic 公布这些句子时，连同实测副作用一起放了出来。几乎没人提这一点：**提示词里多出来的每一段话，都是有价格的。**

![Figure 38](./images/figure-38.jpg)

> 读得太多的调研：

在调研类任务上，5.6 可能会读得比问题本身需要的多得多。下面这段在文档与调研任务上省了 10%–33% 的成本：

```python
Keep each tool output small. Use narrow search terms and print only 
the few lines or the one section you need. Widen only if the first look 
misses. The reader sees only your final answer, not your research, so 
anything you found and left out is lost to them.
```
（参考译意：“保持每次工具输出精简。使用窄搜索词，只打印你需要的几行或单个章节；仅在首查未命中时放宽范围。读者只能看到你的最终答案而看不到调研过程，所以凡是你查到却漏掉的东西对他们来说都丢失了。”）

别把它用在编程任务上，而且要复核质量——网页调研得分会略微下降。

> 写得太短的报告：

5.6 写得比 5.5 更紧致。这对写邮件很好，对审合同却很危险。当你需要完整记录时：

```python
Do not set yourself a word, page or item target. Keep each point tight, 
but never shorten the work by leaving points out: the reader uses it as 
the full record and will not re-read the sources, so anything omitted is 
lost to them. Keep any summary short and let the body run as long as 
the material needs.
```
（参考译意：“不要给自己设字数、页数或条数目标。每一点表述要紧凑，但绝不要通过遗漏要点来缩短篇幅：读者会把它当作完整档案而不会重读原始材料，因此任何删减都会丢失。摘要保持简短，正文按材料实际需要展开。”）

预期回答会变长 25%–35%，贵 15%–25%。别设为默认。

> 严格的字数上限：

它往往会略微超一点。Anthropic 的解法是让它瞄准你上限的约 70%。在聊天里直接说：`"Max 200 words. Aim for 140."`（“最多 200 词，按 140 词左右写。”）

> 必须算对的数字：

在 `low` 或 `medium` 档要求“只要最终数字”时，它有时会跳步骤。下面这句几乎不花什么钱：

```python
Before you give a number, work the calculation out step by step, in 
your thinking or with a tool, even when the user asks for the number 
only.
```
（参考译意：“在给出任何数字之前，先在思考过程或借助工具里一步步把计算推演完，哪怕用户明确只要求给出数字。”）

> 像老板一样给反馈：

Ruben Hassid 处理文档时就用这招。他的追问从来不是“改进一下语气”，而是 `"This reads like an intern wrote it. I want a partner."`（“这读起来像实习生写的。我要合伙人水准。”）

和 Alex 那段话是同一个逻辑：**直接点名需要被折服的人是谁**。

![Figure 39](./images/figure-39.jpg)

至于其余细节，Anthropic 的官方完整指南非常值得花一小时读完：

![Figure 40](./images/figure-40.jpg)

*引用文章卡片 — Addy Osmani `@addyosmani`（12月22日）：《Getting the most out of Opus 5.6》（116 / 335 / 2,979）*

## 10 条复制即用的提示词

我从上面这些模式里提炼了 10 条可直接粘贴的模板。把 `[方括号]` 里的内容替换成你自己的即可。

**1 · 通用启动器**（几乎适用于任何超过 10 分钟的任务）

```python
Goal: [what should exist when you're done, and who will use it].
Material: [files, screenshots, links]. Read them before you plan anything.
I'll judge it by: [score, test, or three things I'll look at].
Must stay the same: [behaviour, files, facts].
You may [edit these folders, run these commands] without asking. Ask me only before [deleting data, spending money, publishing].
Aim for about [60] minutes.

Before you start, tell me in two sentences what you plan to do. At the end, show me the result against each point above, and tell me what's still weak or what you couldn't check.
```

**2 · 先采访我**（当想法还是一团雾时）

```python
I want to build [idea], but the brief is still vague.

Ask me up to five questions, only ones where my answer would change what you build. Give your recommended answer for each one, so I can just say "yes" to it.

Then write the brief: goal, who it's for, what's out of scope, and how we'll know it works. Don't build anything until I approve the brief.
```

**3 · 找出真正根因**（慢页面、慢查询、偶发测试失败）

```python
[Symptom, in plain words] when [situation]. Find out why.

Reproduce and measure it first. List the possible causes, and rule each one in or out with evidence, not by reading the code alone. Then fix only the biggest cause.

Keep a change only if the measurement clearly improves and every test still passes. Show me the numbers before and after, and list what you noticed but didn't touch.
```

**4 · 变更请求**（针对已有的成果）

```python
Attached is a print of what you built, with my changes marked in [blue].

Whatever is not marked stays as it was. The checks are the same as in the last request.

Put the result in a new folder so I can compare old and new. If any of my marks contradict each other or the data, tell me before you pick one.
```

**5 · 草图转产品**（附上照片）

```python
Here's my sketch ([file]). Turn it into a working [page / app / tool], and let me see the sketch beside it.

Every box and note in the sketch must exist in the product or be on a list of what you left out and why. Use realistic sample data and label it as sample data.

Click through every screen yourself at phone and desktop size, and fix what breaks. Then tell me what in the sketch was unclear and what you decided.
```

**6 · 第二稿精修**（收到第一版结果后立刻发出）

```python
This is a good first draft. Now act as the person who has to pay for it: [who].

Write down the five things that person would point at first, each as a specific change, not "improve". Show me the list, then do all five.

After that, go through [every screen / page / row] in order at full size. Fix anything crowded, clipped, repeated or wrong. Keep [facts, formulas, working features] exactly as they are.
```

**7 · 新鲜评审员**（适用于一切对外公开的作品）

```python
Start a fresh subagent that hasn't seen this work or our conversation. Give it only the finished [page / video / document] and this role: a picky [expert] who has rejected better work than this.

It returns the three worst problems, each with where it is and why it hurts. Fix them. Then show a second fresh subagent the old and new versions without saying which is which. Keep the new one only if it wins.

Two rounds max.
```

**8 · 团队领队**（适用于可清晰拆分的任务）

```python
You're leading [3] agents on [project]. Before anyone starts, write TEAM.md with:

- the goal and what "good" looks like
- which folders each agent owns. They edit only those
- REQUESTS.md for changes in someone else's files: to who, what, why, one line each
- the shared names, formats and units everyone builds to
- the clock: a rough working version of every part by [12] minutes, stop at [time]
- agents check each other's warnings instead of obeying them

Then start them in parallel. You put the parts together, run the whole thing yourself, and report what works, what doesn't and what nobody tested.
```

**9 · 调研简报**（为了做决策，而不是写散文）

```python
I have to decide: [decision] by [date].

Find what would change that decision. Use primary sources first and give me the link and date for every number. Keep each search narrow and stop when new sources only repeat what you have.

Start with your recommendation in two sentences. Then the three facts it rests on, the strongest argument against it, and where the sources disagree. Mark anything you couldn't confirm.
```

**10 · 通宵运行**（粘贴后，仅在云端运行时才合上笔记本盖子）

```python
I'm going to sleep. Be finished by [7 am]. I can't answer questions, so make the calls yourself and write each one in decisions.md with one line on why.

Get a complete rough version first and save it. From then on, always keep a working version saved, so I have something even if you stop early.

Spend the rest of the time on whatever is weakest. Don't touch [production, other repos, anything that costs money].

In the morning I want three things: the result, what's still weak, and the decisions you think I might disagree with.
```

## 你的第一个 Opus 5.6 之夜

1. **5 分钟** — 运行 `claude update`，选 Opus 5.6，effort 留在 `medium`
2. **15 分钟** — 运行 `/doctor prompt-audit`，删掉旧的风格规则
3. **5 分钟** — 把那四行测试规则粘进 `CLAUDE.md`
4. **30 分钟** — 找一个慢或坏掉的东西，发第 3 条提示词
5. **20 分钟** — 附上一张你现成的照片或截图，发第 5 条提示词
6. **15 分钟** — 对你更喜欢的那个结果，发第 6 条提示词
7. **睡前** — 翻出 Opus 5.5 没啃下来的任务，发第 10 条提示词

如果你是 Pro 套餐，先跑截图任务，把通宵任务留到本周额度快刷新前。

## 更多社区作品展示

- 一条简短语音笔记：“让我感受到奇点”，耗时 3 小时。

![Figure 41](./images/figure-41.jpg)
*Kevin Ngo @kevin_t_ngo · 12月22日：用 Opus 5.6 和 fal 做出的浏览器可玩游戏 Demo——坐船穿越 8 个世界，角色全用代码和 Blender 建模动画。（42 / 47 / 610）*

- 一款用身体操控的游戏，因为 Claude Artifacts 现在能调用摄像头了：

![Figure 42](./images/figure-42.jpg)
*Max Leiter @maxleiter · 12月22日：我和 Opus 5.6 做了个用身体操控的滑雪板游戏（claude.ai/artifact/RcbnU7bwzvEfy3DLerYxSz...）。（139 / 221 / 1,913）*

- 一组关掉重力后的静物写生，纯代码写成：

![Figure 43](./images/figure-43.jpg)
*Dan Fein @dfeinition · 12月22日：纯代码照片级写实，Opus 5.6 写了桌上的一切（含阳光穿过玻璃的折射），然后我们关掉了重力。（8 / 24 / 234）*

- 由迪士尼 12 条动画原则驱动的动态设计：作者定规则，Opus 做动画：

![Figure 44](./images/figure-44.jpg)
*AmirMušić @AmirMushich · 12月22日：动态设计被攻克了——我搭了一套算法用物理对象运动指导数字动画（结合迪士尼 12 原则与 AE 经验），Opus 5.6 完成了制作。（124 / 627 / 5,776）*

## 结语

以前“写提示词”，意思是解释**怎么做（how）**；现在“写提示词”，意思是解释**做成什么样算好（what good looks like）**。

把 Opus 5.6 榨出 101% 潜力的那批人，并不是把提示词写得更长，而是**画出了更清晰的终点线、附上了真实的原始材料，然后回来打磨第二稿**。

这一整页上其余所有的技巧，都是为了保护这三个习惯——免得它们被旧规则、无休止的测试和过于礼貌的智能体毁掉。

所以，打开上个月把你难倒的那个任务吧。那条提示词多半还躺在你的历史记录里。

把问题交给它，把图纸亮给它看，然后问它：哪里还薄弱？

---

## 第三部分：评论区总结内容

### 元信息与采样说明

- **原帖链接**：https://x.com/0xMovez/status/2135415556492710395
- **作者**：Movez (`@0xMovez`)
- **采样视图**：`relevance`（17 条）+ `recency`（0 条，因 `relevance < 20` 按流程跳过二次跳转）
- **去重条数**：17 条（未触达 100 条上限）
- **时间跨度（UTC）**：`2026-12-22T16:42:12.000Z` -> `2026-12-23T02:04:56.000Z`

### 总体概览与情绪分布

```mermaid
flowchart LR
  Total["总采样去重: 17 条"] --> Auth["原作者回复: 7 条"]
  Total --> Human["实质人类讨论: 9 条"]
  Total --> Short["简短互动: 1 条"]
  Total --> Bot["AI Bot 召唤: 0 条"]
  Total --> Spam["疑似引流广告: 0 条"]
```

- **精确分类统计**：
  - 原作者回复：7 条
  - 实质人类讨论：9 条
  - 简短互动 / 表情：1 条
  - AI Bot / 工具召唤指令：0 条
  - 疑似引流广告（已剔除）：0 条
- **一句话核心结论**：社区高度认可这篇文章对 Opus 5.6 提示范式的梳理（尤其是清理旧 `CLAUDE.md` 与 `max` 成本陷阱），同时有锐评指出文章本身存在“**劝你别写步骤，却又给了 10 个复制即用模板和分小时上手计划**”的内在张力。

### 原作者官方补充

- [`@0xMovez`](https://x.com/0xMovez/status/2135418035305381972)：建议直接把文章发给你的 Opus 让它帮你完成配置（`"just send to your Opus and ask to setup"`）。
- [`@0xMovez`](https://x.com/0xMovez/status/2135418300037550141) 与 [`2135418168118292964`](https://x.com/0xMovez/status/2135418168118292964)：回应清理 `CLAUDE.md` 话题，强调确实该为新模型重构旧规则。
- 其余 4 条回复（`2135420206650368342`、`2135418519017669026`、`2135416108379484473`、`2135415825335005610`）为常规致谢与互动。

### 核心讨论主题归类

#### 1. Effort 是“预算旋钮”，不是“质量旋钮”
- [`@surlymochan`](https://x.com/surlymochan/status/2135419669465223353)（2 赞）总结出本帖最精辟的警句：“`Max effort costing 9x for the same score is the Opus 5.6 trap. Effort is a budget knob, not a quality knob. Route by task, cap by accepted result.`”（`max` 贵 9 倍却同分是典型陷阱，应按任务路由、按验收结果封顶）。

#### 2. “去步骤化”与“给模板”的内在张力（本帖最高赞锐评）
- [`@f0rgent`](https://x.com/f0rgent/status/2135417632639644039)（**3 赞**）指出：“`the whole pitch is 'stop writing steps, give it the goal and a test.' then the article hands you 10 copy-paste templates and an hour-by-hour evening plan. that's the actual tension worth sitting with`”（整篇文章主张别写步骤、只给目标和测试，但最后又给了 10 套模板和按小时排的夜晚计划——这个张力值得玩味）。

#### 3. 清理旧 `CLAUDE.md` 成为普遍共鸣
- [`@phosphenq`](https://x.com/phosphenq/status/2135417749211844863)（2 赞）自嘲：“我古老的 `claude.md` 这波明显躺枪了。”
- [`@hlinDust`](https://x.com/hlinDust/status/2135417046095798389)（2 赞）表示：“是时候清理我的 `CLAUDE.md` 了。”

#### 4. 口碑反馈与即刻行动
- [`@SkadooshGG`](https://x.com/SkadooshGG/status/2135424547914752502) 评价这是目前最好的 Opus 5.6 指南之一；[`@0xCodez`](https://x.com/0xCodez/status/2135417226643849454) 表示立刻发给自己的 Opus；[`@eng_khairallah1`](https://x.com/eng_khairallah1/status/2135441982629527770)、[`@VictoriaCP39431`](https://x.com/VictoriaCP39431/status/2135415958793601044) 等点赞好评，[`@deeplinkc`](https://x.com/deeplinkc/status/2135557234189025662) 发图互动，[`@Av1dlive`](https://x.com/Av1dlive/status/2135415617700401525) 简短点赞。

### 实操建议 / 共识提炼

1. **正确理解模板的用法**：正如 [`@f0rgent`](https://x.com/f0rgent/status/2135417632639644039) 提醒，文中的 10 条模板本质上是帮助你声明**目标/边界/验收标准**的“元结构”，而不是把具体业务实现步骤写死——套用时注意保留模型的解题空间。
2. **先控 Effort 再看效果**：将 `medium` 作为默认值，按 [`@surlymochan`](https://x.com/surlymochan/status/2135419669465223353) 的建议把 effort 当预算旋钮而非质量保证。
3. **第一时间做配置体检**：用 `/doctor prompt-audit` 清理旧 `CLAUDE.md` 里的冗余补丁规则，并核实文中提到的 API 400 变更项。
