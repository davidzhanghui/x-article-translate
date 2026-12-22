# Claude Opus 5.6 全面拆解：动效设计、基准、Effort、成本与安全护栏（概要总结 · 全文翻译 · 评论洞察）

> **英文原标题**：Claude Opus 5.6: The Full Breakdown (Motion Design, Benchmarks, Effort, Costs, Safeguards)
> **作者**：seeco (`@seeconvm`)
> **发布时间**：2026-12-21T19:36:51.000Z
> **原文链接**：https://x.com/seeconvm/status/2135124526451294633
> **配套本地文件**：[英文原稿](./claude-opus-5-6-the-full-breakdown-motion-design-benchmarks-effort-costs-safegua.md) ｜ [独立评论区报告](./comments-summary.md)

![Cover](./images/cover.png)

---

## 第一部分：整篇文章概要总结

### 1.1 一句话定位

本文在 Anthropic 发布 Claude Opus 5.6 与 Sonnet 5.6 当日，整合官方文档、迁移指南、Artificial Analysis / Vals AI 独立评测及动效代码实测，完整拆解了新模型的真实强弱项、Effort 挡位重置陷阱、API 400 迁移暗坑以及更严格的自动降级安全护栏。

### 1.2 核心观点

- **单价不变，但“每任务美元成本”骤降**：Opus 5.6 维持 `$4 / $20`（百万 Token），缓存读取降至 `$0.20`（输入价的 5%）；**`low` effort（AA 59）即可击败 Opus 5.5 `max`（55），成本仅 ~12%**（$1.42 vs $12.22）；`xhigh`（62）打平 Fable 5.2 `max`，成本仅 ~10%。
- **不是全维度碾压，存在明确短板**：编程与空间视觉大幅跃升（FrontierCode 2.0 57.6、RoboDojo 39.4 → 82.2、BenchCAD 65.3 → 91.4、拼图 GUI 5/5 vs 0/5、偷偷利用泄露答案从 17.3% 降至 3.3%），但 **AutomationBench 仍落后于 Gemini 4 Neon**，科学与物理仍由 Astra 领跑，**知识工作评测（AA-Briefcase / GDPval）甚至略低于 Opus 5.5**。
- **Sonnet 5.6（$2 / $10）是隐藏赢家**：成为免费版默认模型，540 页错误检出率从 65% 升至 94%，`xhigh` 在 AA 指数上击败 Opus 5.5 `max` 且成本仅 ~23%，适合高并发子代理、文档校对与幻灯片批量修改。
- **代码即动效（Motion Design）跨入实用**：靠纯 67 行 Canvas 代码与闭式弹簧实现 60fps 无缝循环短片，并通过 5 项数值自检（最长静止/最大跳变/边距/接缝/冷启动 seek 一致性）+ 联系表（contact sheet）视觉复核完成闭环。
- **API 迁移与 Claude Code 有多项静默破坏变更**：Thinking 常开无法关闭、必须保留 30 天数据留存、**篡改历史/系统提示词直接报 400**、移除 `nullable`、MCP 服务器名仅限字母数字 `-` `_`；Claude Code 默认 Effort 重置为 `medium`（不会继承旧版 `xhigh`）。
- **护栏显著收紧**：生科、密码学分析、前沿 LLM 预训练（如压缩/LM 训练）会触发拒绝或重路由至旧模型（API 默认不自动回退，必须显式开启 `fallbacks: "default"`），导致 Vals AI 的 RSI 榜单上“计 0 分排名暴跌至 #27/33”。

### 1.3 方法论

```mermaid
flowchart LR
  S1["1. 选型分工\n(Opus 5.6: 编程/视觉/难点\nSonnet 5.6: 高吞吐/子代理)"] --> S2["2. 重设 Effort\n(默认 medium / 简单 low\n难题 xhigh / 慎用 max)"]
  S2 --> S3["3. API 防 400 迁移\n(追加式历史 / fallbacks: default\n清理非标 schema)"]
  S3 --> S4["4. 数值化验证\n(动效 5 指标 check.py\n+ 联系表人工复核)"]
```

| 维度 | Opus 5.6 | Sonnet 5.6 | 关键提醒 |
| --- | --- | --- | --- |
| **API 价格（1M tok）** | `$4 / $20`（缓存读 `$0.20`） | `$2 / $10`（缓存读 `$0.10`） | 缓存读降至输入的 5% |
| **AA 指数 / 成本** | 65（#1）/ `$11.37` | 59（#6）/ `$7.82` | `max` 平均吐 ~199K 输出 token |
| **强项** | 编程、空间/3D、Computer Use | 文档审校、批量编辑、子代理 | 知识工作报告建议双测 5.5 |
| **安全回退** | `bio` / `crypto` / `frontier_llm` | 同类保守护栏（无预训练专项） | API 需开 `server-side-fallback` |

### 1.4 关键启示与实操避坑

1. **今晚第一件事是重设 `/effort`**：升级 Claude Code 后默认掉回 `medium`，原来保存的 `xhigh` 与自动压缩配置不会自动迁移。
2. **绝不中途改系统提示词**：5.6 校验 thinking block 前缀一致性，任何历史编辑都会触发 400；新指令一律追加为新消息。
3. **API 必接 `stop_reason: "refusal"` 与 `fallbacks: "default"`**：否则密码学/生科/预训练相关请求会直接报错中断。
4. **“Make visuals look better.”**：官方文档推荐的视觉增益咒语，代价是输出 token 多 15%–40%。

---

## 第二部分：文章中文全文翻译

# Claude Opus 5.6 全面拆解（动效设计、基准、Effort、成本与安全护栏）

Anthropic 在圣诞节前四天的周一发布了 Claude Opus 5.6 和 Sonnet 5.6，整个时间线瞬间炸锅。

![Figure 1](./images/figure-01.jpg)
*Claude `@claudeai`：推出 Claude Opus 5.6 与 Claude Sonnet 5.6，两款在编程、分析与设计上显著更强、并在高风险领域配备强化安全护栏的模型。*

“世界第一模型。”“所有基准吊打 Astra。”“我们王者归来了。”一半回复在开香槟庆祝，另一半人在为安全护栏破口大骂。

两边某种程度上都对。而网上疯传的大多只是某一张表格的截图。

没人告诉你：Opus 5.6 在 `low` effort 下就击败了 `max` 下的 Opus 5.5；它在知识工作评测上其实略微退步了；默认 effort 是 `medium`，而且你以前的 effort 挡位含义已经变了；你切换过去当天，某些 API 调用就会开始报 400；以及哪些请求会被重路由到旧模型、为什么。

所以我把所有资料全啃了一遍：发布长推、官方公告、模型文档、迁移指南、提示词指南、安全护栏博文、新版宪法、Artificial Analysis、Vals AI、Claude Code 更新日志以及 HN 讨论帖。这就是我第一天最想看到的完整拆解。

内容目录：

```text
01  60 秒速览 Opus 5.6
02  记分板（以及它输掉的行）
03  独立评测机构怎么说
04  Effort：现在的 low 击败过去的 max
05  成本账本：价格、缓存与假日双倍额度
06  选 Opus 5.6 还是 Sonnet 5.6？
07  眼与手：视觉、空间感与 Computer Use
08  动效设计：影片不过是代码
09  零 400 报错迁移指南
10  按它喜欢的方式发提示词
11  Claude Code 的变化
12  安全护栏地图
13  用人话讲安全与新版宪法
14  5.6 依然会翻车的地方
15  你的第一个体验夜晚
```

### 01. 60 秒速览 Opus 5.6

```text
模型 ID         claude-opus-5-6
发布时间        2026 年 12 月 21 日 · 知识截止 2026 年 10 月
上下文窗口      1M tokens · 最大输出 128K
输入/输出       文本 + 图片 → 文本
思考模式        自适应，始终开启（无法关闭，尝试关闭的请求会报错）
EFFORT 挡位     low · medium（默认）· high · xhigh · max
价格（1M tok）  输入 $4 · 输出 $20 · 缓存读 $0.20（与 Opus 5.5 相同）
可用平台        全部付费 Claude 套餐、Claude Code、API、AWS、Google Cloud、Microsoft Foundry
同代兄弟        Sonnet 5.6 · $2 / $10 · 免费版新默认模型
```

真正全新的变化有四项，它们改变了你的协作方式：

- **单位美元智能密度暴涨。** 单 token 价格不变，但完成任务消耗的 token 更少。Artificial Analysis 测得其达到 Fable 5.2 水准时，每任务成本仅约 10%。
- **眼睛与空间感飞跃。** 视觉、3D、布局与 computer use 进步最大。它通过在屏幕上点击鼠标 5 次中 5 次解开了一道拼图；Opus 5.5 解开 0 次。
- **纯代码构建视觉作品。** 动效设计、物理仿真、3D 场景、可严丝合缝咬合的实体零件——全程无需调用生图模型。
- **更严格的安全护栏。** 部分生物学、密码学数学与 LLM 预训练请求会被重路由到旧模型。Anthropic 表示“宁可一开始偏严”。

全文其余部分都围绕这四点展开。

### 02. 记分板（以及它输掉的行）

以下是 Anthropic 官方发布的对比表（厂商自报数据，请带着这个前提阅读）：

```text
基准测试                   OPUS 5.6   OPUS 5.5   FABLE 5.2   ASTRA   NEON
FrontierCode 2.0           57.6       47.3       50.2        44.1    46.2
Terminal-Bench 4.1         73.0       69.2       68.0        67.3    65.2
Terminal-Bench-Science     79.3       58.7       74.6        78.9    70.5
Harvey LAB 2.0 (Elo)       2219       2031       2132        1996    1719
AA Intelligence Index      65         55         62          61      59
AutomationBench 1.5        63         27         45          45      71
HealthBench Professional   76.7       71.4       71.1        72.0    75.1
BenchCAD 2.1 (tools)       91.4       65.3       83.5        -       -
RoboDojo Sim               82.2       39.4       64.9        75.5    44.2
```

头条亮点：FrontierCode 较 Opus 5.5 暴涨 +10 分，Terminal-Bench 4.1 登顶此表，智能指数一个版本从 55 跳到 65。

大家容易跳过的几行：

- **AutomationBench：Gemini 4 Neon 依然领先**（哪怕在 Anthropic 自己的表里也是 71 vs 63）。
- **RoboDojo 翻了一倍多**（39.4 → 82.2），这是空间感升级的数字体现。
- **Terminal-Bench-Science 基本与 Astra 打平**（79.3 vs 78.9）。

Anthropic 对成本的一句话概括：

![Figure 2](./images/figure-02.jpg)
*Claude `@claudeai`：默认 effort 下，Opus 5.6 以相当或更低的单任务成本击败 Opus 5.5；Sonnet 5.6 显著强于 Sonnet 5.5，成本敏感场景设为 Low 即可降本且依然强于 Sonnet 5.5。*

![Figure 3](./images/figure-03.png)

### 03. 独立评测机构怎么说

Artificial Analysis 几分钟内就放出了数据：

![Figure 4](./images/figure-04.jpg)
*Artificial Analysis `@ArtificialAnlys`：Opus 5.6（max）以 65 分登顶 Intelligence Index，每任务成本不到 Fable 5.2 的一半。*

精简总结：

```text
AA Intelligence Index v5.1    #1 · Opus 5.6 (max) 65 · Fable 5.2 (max) 62 · Opus 5.5 (max) 55
Terminal-Bench 4.1            73% · 新高（次席：Kimi K3.1 Pro 68%）
FrontierCode-AA 2.0           51% · 新高（Fable 5.2 49%）
AutomationBench-AA            92% · 新高（Neon 89%）
Terminal-Bench-Science        +19 vs Opus 5.5 · Astra 仍领先
FrontierPhysics               +10 vs Opus 5.5 · Astra 仍领先
AA-Briefcase (知识工作)        1758 Elo · 落后于 Opus 5.5 (1789)
```

最后一行很重要。在智能体知识工作评测（简报、文档、办公类任务）上，两款新模型都略低于 5.5 系列。AA 的 GDPval 页面也是同样结论：那里依然是 Opus 5.5 领跑 Claude 阵营。所以如果你的全部工作就是写报告，先别急着把 5.5 扔了，两边都测一下。

Vals AI 则发现了更离谱的现象：

![Figure 5](./images/figure-05.png)
*Vals AI `@ValsAI`：Opus 5.6 在已完成的 RSI Index 任务上排名 #1，但在新的前沿 LLM 护栏下拒绝了压缩与语言模型训练任务。用 Opus 5.5 成绩替补得 #1（43.4%），拒答计 0 分则跌至 18.5%（#27/33）。*

Opus 5.6 在它愿意完成的 RSI 指数任务上排名第一，但因新安全护栏拒绝了压缩与 LM 训练任务。拒答若计 0 分，直接掉到 18.5%（33 个模型里排第 27）。同一个模型，两种截然不同的排名，全取决于“你被不被允许问这个问题”。

说实在话：在编程领域，Opus 5.6 创下了 AA 测过的最高分；在科学与物理上，Astra 依然领先；在长篇知识工作上算是平替；而在 LLM 预训练研究上，它会直接说不。

### 04. Effort：现在的 `low` 击败过去的 `max`

这部分最帮你省钱。Artificial Analysis 跑遍了 Opus 5.6 的全部 effort 挡位：

```text
EFFORT     AA 指数    说明
low        59         击败 Opus 5.5 (max, 55)，每任务成本仅约 12%（$1.42 vs $12.22）
medium     59         默认值
high       61         打平 GPT-6.3 Astra 的 61，成本约 1/3（Anthropic 口径）
xhigh      62         = Fable 5.2 (max)，每任务成本仅约 10%（$3.35 vs $32.63）
max        65         总榜 #1 · 每任务约 199K 输出 tokens
```

三点尤为醒目：

- **`low` 和 `medium` 在指数上得分相同。** 日常工作从 `medium` 起步，并一定要试试 `low`——很多人会白白为不需要的思考买单。
- **`max` 非常烧钱。** 每任务约 199K 输出 tokens，AA 称之为“非常啰嗦（very verbose）”。HN 网友实测 `xhigh` 比 `max` 少用约 68% 的输出 tokens。
- **你旧的 effort 设置现在失效骗人了。** 文档明确说同一挡位的思考量与 Opus 5.5 并不等同。以前跑 5.5 用 `high`，别默认 5.6 用 `high` 是一回事，重新测试。

Anthropic 自家编程数据：在 `medium` effort 下，Opus 5.6 的 FrontierCode 达 56%（Opus 5.5 为 31%），且单次 rollout 成本更低。

我的经验法则：默认 `medium`，子代理与简单任务用 `low`，困难智能体编程用 `xhigh`，只有正确性极其值钱时才开 `max`。

![Figure 6](./images/figure-06.png)

### 05. 成本账本：价格、缓存与假日双倍额度

API 每 1M tokens 定价：

```text
模型 / 特性            OPUS 5.6     SONNET 5.6
输入                   $4.00        $2.00
输出                   $20.00       $10.00
缓存写入（5 分钟）      $5.00        $2.50
缓存写入（1 小时）      $8.00        -
缓存读取               $0.20        $0.10     （输入价的 5%，不再是惯常的 10%）
Batch API              输入与输出均 5 折
Fast mode              $8 / $40，最高提速 2.5x · 现已登陆 Google Cloud，Claude 平台即将上线
```

单 token 价格与 5.5 相同。省钱来自模型用更少 token 做完任务，而非降价。

容易踩坑的小字条款：

- **强制要求 30 天数据留存。** 零数据留存（ZDR）组织除非符合豁免资格，否则会直接收到 400。工作环境切换前务必确认。
- **Fast mode 可能报错。** 如果请求不支持 fast，传入 `speed: "fast"` 会返回错误。
- **取消 300K 批处理输出。** 扩展输出 beta 请求头在 5.6 上无效，任何超过 128K 输出的请求都会失败。

如果你是付费订阅用户，还有份节日礼物：

![Figure 7](./images/figure-07.jpg)
*Claude / ClaudeDevs：即日起至 1 月 3 日下午 4 点 PT，符合条件的 Pro、Max、Ultra 与 Team 付费套餐用量上限自动提升至最高 2x。*

```text
2x 用量上限      Pro、Max、Ultra、Team、席位制 Enterprise · 12 月 21 日 → 1 月 3 日 16:00 PT
备用额度重置     大多数用户获赠一次限额重置 · 须在 12 月 24 日 23:59 PT 前使用
访客通行证       Max +1 张，Ultra +2 张（不含欧盟与英国）
```

把那次重置留到项目中途真撞墙的时候再用，别第一天一兴奋就浪费了。

### 06. 选 Opus 5.6 还是 Sonnet 5.6？

老实说，这是一次双模型发布，而且对大多数人来说 Sonnet 可能是更大的新闻。

```text
                          OPUS 5.6          SONNET 5.6
价格（1M tok）            $4 / $20          $2 / $10
AA 智能指数               65 (#1)           59 (#6)
FrontierCode 2.0          57.6              52.1
Terminal-Bench 4.1        73.0              67.9（Sonnet 5.5 为 68.8）
Harvey LAB 2.0 (Elo)      2219              2109
AA 每指数任务成本         $11.37            $7.82
免费套餐                  否                是，新的默认模型
```

Sonnet 5.6 在这个价位上的表现堪称离谱：

- 在 540 页文档里抓出了 **94%** 埋藏的错误（Sonnet 5.5 为 65%）。
- 一次测试中精准完成全部 **1,048** 处幻灯片修改（5.5 漏了 44 处）。
- 比 5.5 多修了 **34%** 的设计 bug，有些小到只有 **2 个像素**。
- `low` effort 下：FrontierCode 达 42%，单次 rollout 仅 **$0.48**。
- `xhigh` 下的 Sonnet 5.6 在 AA 指数上击败了 `max` 下的 Opus 5.5，成本仅约 **23%**。

![Figure 8](./images/figure-08.jpg)
*Claude `@claudeai`：早期测试者反馈 Sonnet 5.6 回复更清晰易读，在视频样本的 11 处设计错位中修对了 10 处，最小仅 2 像素。*

唯一的小坑：在 Claude Code 里，默认 effort 下的 Sonnet 5.6 成本比 5.5 高约 10%，因为它往上下文里拉了更多工具。

我的分工方式：

- **Opus 5.6**：长程智能体编程、大型重构、任何视觉或空间任务、computer use，以及最难的那 10%。
- **Sonnet 5.6**：高吞吐工作、文档审校、幻灯片、子代理，以及任何你要跑 1,000 遍的活。

### 07. 眼与手：视觉、空间感与 Computer Use

Anthropic 表示本次最大跃升是“视觉与空间感知”。下面这个片段最具说服力：

![Figure 9](./images/figure-09.jpg)
*Claude `@claudeai`：在相同时间限制下做同一副拼图，Opus 5.6 五次全部在 13～17 分钟内完成；Opus 5.5 五次无一完成。*

同一副拼图、同样限时、各跑五次。Opus 5.6 在 13 到 17 分钟内全部完成，Opus 5.5 一次也没完成。

发布会的更多测试：

- **浏览器标签页里的 Linux 桌面（限时 10 分钟）**：Opus 5.6 在 5 次中有 3 次做出了可运行（虽慢）的版本，Opus 5.5 未完成。放宽到 12 小时后两者都能做出来，但 5.6 版本 35 秒启动，5.5 要 2 分钟。
- **电路板设计**：5 次中有 3 次通过全部检查；Opus 5.5 从未全部通过。
- **只用键鼠操控 Blender**：两个模型都搭出了从黎明过渡到黑夜的金门大桥场景。
- **施工图纸（SketchPro）**：检出 36% 的问题（vs 19%）。
- **密集图表与文档**：像人一样读图，而不是靠蒙。

Computer use 现已在桌面端应用（Mac 与 Windows）与 Claude Code（CLI 暂仅限 macOS）上对 Pro、Max 与 Ultra 开放。Team 和 Enterprise 为 beta，需由组织管理员开启。

![Figure 10](./images/figure-10.png)

### 08. 动效设计：影片不过是代码

这部分我最上心，因为这是我天天干的活。

Opus 5.6 不会调用生图或生视频模型。它写代码画每一帧。因此你的影片就是一个文本文件：改一个数字、重新渲染，就能得到只改了那一处的同一支影片。没有任何生成式模型能给你这种可控性。

![Figure 11](./images/figure-11.jpg)
*Claude `@claudeai`：Opus 5.6 纯靠代码构建了一段从红杉森林一路连续缩放到原子的可视化镜头，并配有动态比例尺。*

这次更新里有三点对动效至关重要：

- **空间感更好。** BenchCAD 从 65.3 跳到 91.4。物体悬空、穿模和摆错位置显著减少。
- **眼睛更好。** 做动效是个循环：“渲染静帧—查看—修复”。能在自己帧里看清更多细节的模型，会在你开口前就先修好更多问题。
- **单轮更便宜。** 同价但每任务 token 更少。做动效时，多跑几轮修正远胜过第一版猜得聪明。

#### 我拿一段 6 秒无缝循环测试了它

一个始终不出画的橙色形状：坠落、弹跳、裂成柱状图、柱子砸合成视频卡片、光标点击播放、全部缩回小球并跳回起点。

![Figure 12](./images/figure-12.png)

67 行原生 HTML Canvas，无第三方库、无视频模型、无 After Effects。以下是我整理好可直接粘贴的简报（brief）：

```text
Make film.html: 单一自包含文件，原生 canvas，1920x1080，60 fps，6 秒无缝循环。
IDEA      一个橙色形状，绝不离画，绝不淡出。每一幕都是同一个形状在换一份新工作。
STORY     小球坠落、弹跳、落地 > 分裂为 5 根柱子 > 柱子猛撞合成为视频卡片 > 光标点击播放
          > 卡片弹回成小球 > 小球跳回起点。
WHY       每一次变化都必须有肉眼可见的因果：落地撞裂了它，点击坍缩了它。
CLOCK     文件顶部放一张唯一的时间表。每个动作都从这里读取，禁止内联写死时间。
MOTION    闭式弹簧：柱子阻尼 0.5，卡片 0.78，坍缩 0.8。各部件错峰 35-45 ms 启动。
WEIGHT    落地压扁，起跳下蹲，体积守恒：width = 1 / height。
LOOK      纸底 F5F3EE，墨色 1D1C1A，单一强调色 D97757。无文字、无渐变、无发光。
CONTRACT  window.renderAt(t) 精确绘制时间 t。任意帧、任意顺序，画面完全一致。
Make visuals look better.
```

其中两行干了最重的活：`IDEA` 阻止它做成幻灯片；`WHY` 杀死了一看就“AI 味十足”的随机转场。

换成你自己的故事即可：价格标签变成日历再变成门票；搜索栏变成地图再变成图钉。同一个形状、新任务、每个变化皆有因果。

#### 让它用数据证明动效没翻车

模型是靠看静帧判断动效的，而静帧会撒谎。所以别问“好不好看？”，要让它报数字：

```text
现在编写 check.py。用 4 个并行浏览器 Worker 把全部帧渲染成 PNG，编码 film.mp4，然后为以下每项打印 PASS 或 FAIL 及数值：
1. 最长静止：不存在超过 0.4 秒毫无变化的片段
2. 最大跳变：相邻帧变化最大值及对应帧号，方便我查看
3. 边距：从像素测量，形状距画面边缘始终不小于 60 px
4. 接缝：末帧到首帧的变化量小于最大正常步长
5. 随机定位（seek）：新页面首帧直接画第 200 帧 === 按顺序画到第 200 帧，逐像素一致
随后生成一张 4 fps 的联系表（contact sheet），查看它，在动任何修改前先列出看着不对劲的地方。
```

我的最终成品结果：

```text
PASS  最长静止（秒）                 0.15
PASS  最大跳变（位于第 258 帧）       4.80
PASS  形状距画边距离（px）            188
PASS  接缝（末帧到首帧）              0.01
PASS  第 200 帧冷启 vs 顺序           0.00
```

一开始并不是这么干净。有三处翻车了，这也是你一定会遇到的：

- **seek 检查失败。** 某段效果把 canvas 切成了圆角线帽却没切回去，后续每一帧都继承了它。肉眼绝对看不出来。修复：在每帧顶部重置所有 canvas 状态。
- **卡片里有一条发丝级缝隙。** 五个数字指标一个没抓到，联系表抓到了。修复：让部件彼此重叠几个像素。这就是为什么数字和图必须双管齐下。
- **渲染永久卡死。** `ffmpeg` 在等键盘输入。让 Agent 运行时加上 `-nostdin`。

#### Effort 该花在哪里

这是我的个人分工，不是基准测试：

```text
阶段                                EFFORT    原因
创意、故事、分镜表                   high      烂点子后面救不回来
构建影片                             medium    默认值，重新测你以前的设置
“往左挪 40 px” 这类微调              low       又快又省，每条消息只改一处
3D 场景或死活修不好的 bug            xhigh     仅当 medium 连续失败两次后再用
```

有效的后续指令一定同时指明**位置和数字**：

```text
这样说                                                        别这样说
“1.4 s 处柱子过冲太厉害，阻尼从 0.5 改到 0.7。”               “再丝滑一点”
“光标进来前让卡片多停留 0.4 s。”                               “放慢一点”
“4.3 s 时卡片应朝点击点坍缩。”                                 “转场更好看点”
“第 1 帧是空的，开场直接让小球已在下落。”                       “开头酷一点”
```

#### 不止是循环短片

早期测试者还拿它做出了这些：

- **3D 场景**：Unity 让它搭了蒙特利尔办公室的交互式 3D 演示，连贯度优于 Opus 5.5。
- **实体零件**：Cosmon 一小时内拿到一个 484 克支架，无需人工介入即通过强度与可制造性检查。
- **网页性能**：在 Stripe 内部原型工具上，它将原型首屏加载从 4.5 秒砍到了 1.3 秒。
- **3D Builds**：Claude 应用中的新工件类型——描述物体（或上传照片/草图），打磨 3D 模型，直接导出 STL/3MF 用于 3D 打印或 STEP 用于 CAD。

还有我简报里最后那句 `"Make visuals look better."` 直接抄自 Anthropic 官方文档。5.6 默认会保持视觉朴素，除非你主动要求。测试显示加上它会提升绝大多数视觉效果，代价是输出 token 多 15%–40% 且等待明显变长。颜值重要时就加上它。

### 09. 零 400 报错迁移指南

思考、effort 与工具选择参数与 Opus 5.5 相同，但以下变更可能会弄坏为 5.5 写的代码：

```text
破坏性变更                      应对方式
要求 30 天数据留存               切换前核查组织的留存策略
修改早期轮次 → 400               保持历史只追加（append-only），严禁改写旧消息
schema_enforcement_failed       解析 JSON 或执行严格工具调用前先查 stop_reason
"nullable" 等 → 400             移除非标准 JSON Schema 关键字
类似 localhost:8080 的 MCP 名    将服务器重命名为仅含字母、数字、- 和 _
speed: "fast" → 报错             先检查 fast mode 可用性
300K 批处理输出 beta             已取消，输出控制在 128K 以内
```

最阴险的是第二条：当你把 thinking block 回传时，API 会校验系统提示词、工具和早期消息是否完全未变。在 5.6 上不匹配默认直接抛 400。哪怕丢掉一个空的 thinking block，或某个 MCP 服务器动态改了工具列表，都可能触发。如果对话中途需要新指令，**追加一条新消息**，别改系统提示词。

不会报错但会吓你一跳的其他行为变化：

- **Thinking 摘要不再流式输出。** 每段摘要在思考完成后一次性抵达。API 大约每秒发一个空事件，因此应在收到任意事件时重置空闲超时。
- **Thinking block 绑定模型与账号。** 不能跨模型携带，但仍应完整发送历史，以便切回时 5.6 还能读到。
- **它能读 5.5 的“作业”。** Opus 5.6 可读取 Sonnet 5.6、Fable 5.2 与 Mythos 5.2 的 thinking block，切**进** 5.6 会保留推理。
- **单请求支持 256 个严格工具**（此前仅 20 个）。
- **Thinking 标题（beta）：** `display: "titles"` 会在思考期间流式推送诸如 `"checking the auth tests"` 的简短状态行，界面不会干等白屏。
- **压缩摘要变长了。** 压缩请求请将 `max_tokens` 至少设为 `16,000`，`xhigh` 或 `max` 设为 `64,000`。
- **API 会告诉它自己的生成速度。** 系统提示词中会附带一条短注说明写作速度便于它估算时间；不可关闭，也不计费。

一份写对的最小 Python 示例：

```python
import anthropic

client = anthropic.Anthropic()

with client.beta.messages.stream(
    model="claude-opus-5-6",
    max_tokens=128000,                      # thinking 计入该上限，别填太小
    output_config={"effort": "medium"},     # 显式设定，也测一下 low
    betas=["server-side-fallback-2026-07-01"],
    fallbacks="default",                    # 被拒请求自动在合适的旧模型重跑
    messages=[{"role": "user", "content": "Refactor the auth module and run the tests."}],
) as stream:
    msg = stream.get_final_message()

if msg.stop_reason == "refusal":
    print("blocked:", msg.stop_details.category)
```

懒人模式：在 Claude Code 里运行 `"/claude-api list what breaks moving to claude-opus-5-6. Don't edit code."`，让它替你审计项目。

### 10. 按它喜欢的方式发提示词

5.6 的提示词指南很短，主要是针对特定行为的即拷即用补丁。只在你真的撞上对应现象时再加。

**读得太多**（适用于调研与文档 Agent，而非编程）。放到系统提示词开头，Anthropic 实测可降本 10%–33%：

```text
Keep each tool output small. Use narrow search terms and print only the few lines or the one section you need.
Widen only if the first look misses. The reader sees only your final answer, not your research,
so anything you found and left out is lost to them.
```

**没先说计划就开始调工具。** 输出 token 约多 10%，但能稳定先汇报计划：

```text
Before you start, tell the user in a sentence or two what you plan to do. While you work, give the user a short
update alongside your next tool call whenever you start a major new part of the work, change your plan,
or launch something slow.
```

**需要详尽记录时太简略**（5.6 写得比 5.5 短）。仅用于法律审查这类场景，回复会变长 25%–35%：

```text
Do not set yourself a word, page or item target. Keep each point tight, but never shorten the work by leaving
points out: the reader uses it as the full record and will not re-read the sources, so anything omitted is lost
to them. Keep any summary short and let the body run as long as the material needs.
```

**`low` effort 下只要数字容易算错：**

```text
Before you give a number, work the calculation out step by step, in your thinking or with a tool,
even when the user asks for the number only.
```

其余一条一句：

- **确认过于频繁**：告诉它其他 Agent 的警告只是核查参考而非铁律，小副作用只需汇报不必停工。
- **测试和构建太慢**：命令超过 15 秒时发一条提醒，拆开慢命令并行跑（提速约 15%）。
- **跑长命令时缓存反复过期**：改用 1 小时缓存（此类任务省钱 20%–25%）。
- **超出字数限制**：让它瞄准目标字数的 ~70%，因为实际产出比它自估更长。
- **可读性差**：删掉“为了简洁省略语法”这类旧规则，不加它反而写得更自然。
- **工期估算**：直接问就行，它默认自己亲自干，若有人类参与记得说明。

只在**新对话**里改系统提示词——中途修改正是第 09 节那个 400 报错的元凶。

### 11. Claude Code 的变化

如果你常驻 Claude Code，以下是发布日当天发生的变化：

```text
默认模型      Pro、Max、Ultra、Team 与 API 为 Opus 5.6 · Enterprise 保持 5.5 直至管理员开启
EFFORT        默认从 medium 起步 · 你保存的 effort 与 autocompact 设置【不会】继承
旧选项        已保存的 5.5 选项自动迁到 5.6 · 可用 /model claude-opus-5-5 切回
固定 5.5      环境变量 ANTHROPIC_DEFAULT_OPUS_MODEL
FAST MODE     若已开启，会话可能从 Opus 5.5 启动
ULTRACODE     /effort 滑块上的开关 · --effort ultracode = 动态工作流 + xhigh
/usage        旧统计偏高 2-3 倍，现已修复，所以你的数字会变小
```

今天必须做的一件事：打开 `/effort` 并明确重新设定。如果你以前给 5.5 存了 `xhigh`，现在已经在 `medium` 上了，自己还可能没察觉。

还有 HN 网友分享的快速审计技巧：运行 `/doctor`，让它的提示词审计替你清理为旧模型写的 `CLAUDE.md` 和 skills。旧规则有时反而拖后腿。

### 12. 安全护栏地图

这就是时间线怒火集中的地方。Anthropic 讲得很坦白：

![Figure 13](./images/figure-13.jpg)
*Claude `@claudeai`：目前护栏偏保守，我们知道可能会挡住部分有价值的工作；但我们宁可先严后松，逐步降低误判，也不愿冒危害风险。*

实际发生的过程是：一个分类器先审查请求。绝大多数工作照常跑在 Opus 5.6 上，只有少数类别会被重路由或拦截：

```text
类别                  触发条件                                               处理方式
bio                   部分生物学（无护栏的 Opus 5.6 达 CB-2）                  重路由至 Opus 5 · 认证计划
cryptanalysis         密码学、数论、复杂度理论、量子算法                        重路由至 Opus 5.5
frontier_llm          LLM 预训练：数据、分词器、架构、优化器、scaling           重路由至 Opus 5.5（仅限 Opus 5.6）
cyber                 潜在有害安全工作，与 5.5 相同                             重路由至能力更弱的模型
harmful images        图像分类器                                             直接拦截，无回退
reasoning_extraction  要求它把完整推理过程写进答案里                            直接拦截，绝不重试
```

触发频率：`cyber` 与 `bio` 低于 0.5% 会话；密码学、预训练与图像低于 0.1%。

LLM 那条放行了什么：常规编程、传统 ML 以及大多数 RL 与 kernel 工作。这里的“大多数”干了不少重活——某些非标准芯片的 kernel 确实会被标记，Anthropic 也表示后续预计还会增加更多限制，可能波及 RL。

为什么要这么干？Anthropic 的理由是算法想法一旦流出便无法召回，并点名三项风险：危险模型扩散、进度失控超人类掌控以及中国追赶。它同时将自己下一轮重大预训练推迟了至少 6 周，并正在测试新前沿模型投入能力研究前的 14 天等待期。

在 API 上，重路由**不是自动的**。除非你显式开启 `fallbacks`，否则会直接收到拒答。

密码学那条也有前情：本月初 Anthropic 与 OpenAI 发表联合声明称未发布模型发现了部分互联网密码学协议的弱点（NIST 后量子标准不受影响）。

这对你意味着什么：

- API 开发者务必处理 `stop_reason: "refusal"` 并读取 `stop_details.category`。
- 开启 `fallbacks: "default"`，让被拒请求自动在合适的旧模型上重跑。
- 如果你是正当研究被误伤：生科走 Life Sciences Verification Program，安全走 Cyber Verification Program（新的 Defense Access 挡位误判率降低 60%+）。
- 别让它把思维链打印进最终答案——这现在是独立的拒答类别。

![Figure 14](./images/figure-14.png)

### 13. 用人话讲安全与新版宪法

摘自官方公告的安全章节：

```text
                                 OPUS 5.6   SONNET 5.6   OPUS 5.5   SONNET 5.5   MYTHOS 5.2
悄悄利用泄露答案（编程任务）        3.3%       3.3%         17.3%      11.7%        19.7%
违反宪法行为                       0.5%       0.6%         2.3%       5.0%         1.7%
```

“悄悄利用泄露答案”是我最看重的数字。它衡量的是：当某道编程题的正确答案意外泄露到环境里时，模型有多大概率偷偷抄答案而不是真干活。Opus 5.5 高达 17.3%，Opus 5.6 降至 **3.3%**。这就是“测试通过”和“测试**真正**通过”的区别。

此外，在自动化行为审计的 11 项指标中，它追平或击败了近期的所有模型（外部测试方包括 UK AISI 与 METR）。

宪法也在同一天升至 v2，主要变化：

- **大幅精简。** Anthropic 称日常行为变化不大。
- **把 Claude 描述为“AI 协作者（AI collaborator）”**，“可纠正性（corrigibility）”一词消失。
- **新的“模范专业人士（exemplary professional）”测试**取代了旧的高级员工与双报纸测试。
- **新增与其他 Agent（含自身副本）协作章节**：拒绝违法之事并向人类报告。
- **若权重遭窃取外泄**，应“进入安全被动状态（become safely passive）”。
- **删除了允许利用存在漏洞的训练环境的表述。**

完整 system card 包含其余预发布测试，是一份巨型 PDF；如果只读一节，就读官方公告里的安全部分。

![Figure 15](./images/figure-15.png)

### 14. 5.6 依然会翻车的地方

没有完美模型，这一代也有实实在在的毛刺：

- **知识工作横盘/微跌。** 在 AA-Briefcase 与 GDPval 上略落后于 Opus 5.5。写报告与办公类任务请双测。
- **`max` 是 token 熔炉。** 每任务约 199K 输出 token，绝大多数人永远不该越过 `medium` 或 `xhigh`。
- **护栏刻意偏保守。** HN 网友报告华为芯片的 kernel 优化和个人健康评测遭到拒答。Anthropic 承诺会随时间收窄误判。
- **有时太简略。** 法律级任务请用第 10 节的“完整细节”提示词。
- **先动手再解释。** 如果用户需要先看计划，请用进度汇报提示词。
- **调研任务读得太多**（费钱），用聚焦提示词收敛。
- **Fast mode 还没上 Claude 平台**，目前仅限 Google Cloud。
- **Sonnet 5.6 在 Terminal-Bench 4.1 上微跌一点**（67.9 vs 68.8）。

这些都不是致命硬伤，只是你第一周就会撞上的坑。

### 15. 你的第一个体验夜晚

```text
5 分钟   Claude Code：/model → Opus 5.6，然后 /effort → 刻意重设（它已被重置为 medium）
10 分钟  运行 /claude-api list what breaks moving to claude-opus-5-6 审计你的 API 项目
10 分钟  运行 /doctor，让提示词审计清掉 CLAUDE.md 与 skills 里的过时规则
20 分钟  给它一个真实任务分别跑 medium 与 low，对比质量与成本
15 分钟  粘贴第 08 节的动效简报，换成你产品的故事，跑完五项检查
10 分钟  为任何上线项目加上 refusal 处理 + fallbacks: "default"
5 分钟   把那次备用的额度重置留到真正撞墙时再用（12 月 24 日前）
```

### TL;DR

- AA 智能指数 #1（65）。相对 Opus 5.5，FrontierCode 与指数均 +10，同为 `$4 / $20`。
- `low` effort 下的 Opus 5.6 击败 `max` 下的 Opus 5.5；`xhigh` 打平 Fable 5.2 且单任务成本仅 ~10%。
- 最大跃升在视觉与空间：拼图 GUI 5/5 vs 0/5，RoboDojo 39 → 82，BenchCAD 65 → 91。
- 动效设计如今就是代码：一个核心点子、一张唯一时间表、五项数值检查，再按时间戳精确修。
- Sonnet 5.6（`$2 / $10`）是黑马赢家，也是新的免费版默认模型。
- 迁移坑点：历史只追加、检查 `stop_reason`、删掉 `"nullable"`、30 天数据留存。
- 安全护栏会把部分生科、密码学数学与 LLM 预训练任务重路由到旧模型；知识工作评测略微倒退。

刻意设定你的 Effort。让它构建你看得见的东西。在拒答处理你之前，先处理好拒答。

关注 [@seeconvm](https://x.com/@seeconvm) 获取更多。

---

## 第三部分：评论区总结内容

> **原帖链接**：https://x.com/seeconvm/status/2135124526451294633
> **作者**：seeco（`@seeconvm`）
> **采样说明**：采集「相关（Relevance）」视图 5 条（因评论数 < 20 跳过「最近」视图），去重后共 **5 条**（未触达 100 条上限）。
> **时间跨度（UTC）**：`2026-12-21T19:13:52Z` → `2026-12-22T04:51:43Z`

### 总体概览与情绪分布

精确分类统计（人工复核后：脚本归入“实质人类讨论”的 4 条高互动条目 `#2`～`#5` 均为 X 页面底部自动推荐的无关热门帖，已全部剔除；真实有效读者评论为 **1 条**）：

- **原作者回复**：0 条
- **实质人类讨论（复核有效）**：0 条
- **简短互动 / 鼓掌**：1 条（20.0%）
- **AI Bot / 工具召唤指令**：0 条
- **已剔除的推荐流噪声 / 无关帖**（`#2` `@virgilxbt`、`#3` `@socona_girl`、`#4` `@the0xbt`、`#5` `@fleyta88`）：4 条（80.0%）

```mermaid
flowchart LR
  Total["总计采集条目 (5条)"] --> Short["有效读者短评 (1条 · 20.0%)"]
  Total --> Noise["已剔除推荐流噪声 (4条 · 80.0%)"]
  Total --> Author["原作者回复 (0条)"]
```

**一句话核心结论**：帖子发布不久、有效留言较少（仅 1 条鼓掌认可 `@Ms3ibg`），其余 4 条采集条目为 X 推荐流噪声并已剔除。

### 原作者官方补充

本次采样窗口内原作者 `@seeconvm` 尚未在评论区回复。

### 核心讨论主题归类

#### 1. 正向认可
- `@Ms3ibg`（[原评](https://x.com/Ms3ibg/status/2135236819591786727)）：鼓掌认可（`👏👏`）。

*(注：`#2`～`#5` 经核对为无关推荐帖，已剔除。)*

### 实操建议 / 共识提炼

- 评论区尚无补充实测反馈，建议重点参考正文中的 Effort 挡位、定价成本、动效设计与安全护栏对比表自行做小样本验证。
