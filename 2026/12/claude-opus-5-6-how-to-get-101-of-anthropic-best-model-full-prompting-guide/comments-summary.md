# 评论区洞察报告：Claude Opus 5.6: how to get 101% of Anthropic best model (full prompting guide)

## 元信息与采样说明

- **原帖链接**：https://x.com/0xMovez/status/2135415556492710395
- **作者**：Movez (`@0xMovez`)
- **采样视图**：`relevance`（17 条）+ `recency`（0 条，因 `relevance < 20` 按流程跳过二次跳转）
- **去重条数**：17 条（未触达 100 条上限）
- **时间跨度（UTC）**：`2026-12-22T16:42:12.000Z` -> `2026-12-23T02:04:56.000Z`

## 总体概览与情绪分布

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

## 原作者官方补充

- [`@0xMovez`](https://x.com/0xMovez/status/2135418035305381972)：建议直接把文章发给你的 Opus 让它帮你完成配置（`"just send to your Opus and ask to setup"`）。
- [`@0xMovez`](https://x.com/0xMovez/status/2135418300037550141) 与 [`2135418168118292964`](https://x.com/0xMovez/status/2135418168118292964)：回应清理 `CLAUDE.md` 话题，强调确实该为新模型重构旧规则。
- 其余 4 条回复（`2135420206650368342`、`2135418519017669026`、`2135416108379484473`、`2135415825335005610`）为常规致谢与互动。

## 核心讨论主题归类

### 1. Effort 是“预算旋钮”，不是“质量旋钮”
- [`@surlymochan`](https://x.com/surlymochan/status/2135419669465223353)（2 赞）总结出本帖最精辟的警句：“`Max effort costing 9x for the same score is the Opus 5.6 trap. Effort is a budget knob, not a quality knob. Route by task, cap by accepted result.`”（`max` 贵 9 倍却同分是典型陷阱，应按任务路由、按验收结果封顶）。

### 2. “去步骤化”与“给模板”的内在张力（本帖最高赞锐评）
- [`@f0rgent`](https://x.com/f0rgent/status/2135417632639644039)（**3 赞**）指出：“`the whole pitch is 'stop writing steps, give it the goal and a test.' then the article hands you 10 copy-paste templates and an hour-by-hour evening plan. that's the actual tension worth sitting with`”（整篇文章主张别写步骤、只给目标和测试，但最后又给了 10 套模板和按小时排的夜晚计划——这个张力值得玩味）。

### 3. 清理旧 `CLAUDE.md` 成为普遍共鸣
- [`@phosphenq`](https://x.com/phosphenq/status/2135417749211844863)（2 赞）自嘲：“我古老的 `claude.md` 这波明显躺枪了。”
- [`@hlinDust`](https://x.com/hlinDust/status/2135417046095798389)（2 赞）表示：“是时候清理我的 `CLAUDE.md` 了。”

### 4. 口碑反馈与即刻行动
- [`@SkadooshGG`](https://x.com/SkadooshGG/status/2135424547914752502) 评价这是目前最好的 Opus 5.6 指南之一；[`@0xCodez`](https://x.com/0xCodez/status/2135417226643849454) 表示立刻发给自己的 Opus；[`@eng_khairallah1`](https://x.com/eng_khairallah1/status/2135441982629527770)、[`@VictoriaCP39431`](https://x.com/VictoriaCP39431/status/2135415958793601044) 等点赞好评，[`@deeplinkc`](https://x.com/deeplinkc/status/2135557234189025662) 发图互动，[`@Av1dlive`](https://x.com/Av1dlive/status/2135415617700401525) 简短点赞。

## 实操建议 / 共识提炼

1. **正确理解模板的用法**：正如 [`@f0rgent`](https://x.com/f0rgent/status/2135417632639644039) 提醒，文中的 10 条模板本质上是帮助你声明**目标/边界/验收标准**的“元结构”，而不是把具体业务实现步骤写死——套用时注意保留模型的解题空间。
2. **先控 Effort 再看效果**：将 `medium` 作为默认值，按 [`@surlymochan`](https://x.com/surlymochan/status/2135419669465223353) 的建议把 effort 当预算旋钮而非质量保证。
3. **第一时间做配置体检**：用 `/doctor prompt-audit` 清理旧 `CLAUDE.md` 里的冗余补丁规则，并核实文中提到的 API 400 变更项。
