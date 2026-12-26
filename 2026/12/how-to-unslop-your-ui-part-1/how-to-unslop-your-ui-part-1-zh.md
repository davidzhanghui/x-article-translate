# 如何给你的 UI 去「AI 味」（第一篇）：10 个典型特征与修复方法（概要总结 · 全文翻译 · 评论洞察）

> **英文原标题**：How to unslop your UI, part 1
> **作者**：gokhan（`@gkurttech`）
> **发布时间**：`2026-12-24T08:22:00.000Z`
> **原文链接**：https://x.com/gkurttech/status/2136014514784989589
> **原帖形式**：63 秒无旁白演示视频（`1080×1920`，纯音乐配动态字体与 10 组 Before / After UI 对比）
> **配套本地文件**：[英文原稿（含视频逐条拆解）](./how-to-unslop-your-ui-part-1.md) ｜ [独立评论区报告](./comments-summary.md)

![Cover](./images/cover.jpg)

---

## 第一部分：整篇文章概要总结

### 1.1 一句话定位

这是一份用 **63 秒动态 UI 前后对比视频**呈现的「去 AI 味（unslop）」界面审查清单：作者提炼出 AI 生成界面最容易露馅的 **10 个视觉、文案与交互通病**，并逐一给出克制、干净、可立即落地的修正方案。

### 1.2 核心观点

1. **去 AI 味的本质是「做减法与保持克制」**：AI 天生倾向于“加戏”——给每行加彩边、给每条正常数据贴徽章、给每个输入框写说明文字、把页面塞满问候语和指标卡片。真正显得“被认真设计过”的界面，往往靠删掉多余元素来建立秩序。
2. **UI 文案必须说人话**：AI 爱在工具型界面里写出像广告落地页一样的俏皮话（如 `"Your files, finally free"`、`"Sleep well tonight"`），让人抓不住重点。好文案应平实、直白、可扫读。
3. **体验瑕疵比视觉丑陋更像半成品**：多层嵌套弹窗、加载后内容往下跳（Layout Shift）、只有右侧小小的 `View` 可点、以及在错误的骨架屏与空状态之间疯狂闪烁，都是 AI 一次生成原型时最常留下的工程破绽。
4. **先借鉴真实产品的成熟模式，再谈发挥**：面对结账页、列表页等常见流程，对比几个真实应用的布局规律，远比让 AI 凭空发明交互更稳妥。

### 1.3 方法论（10 条「AI 味症状 vs 去 AI 味修复」速查表）

```mermaid
flowchart LR
    Slop["AI 生成初稿 (Slop)"] --> Visual["视觉克制: #1 去彩边 / #6 徽章只标异常"]
    Slop --> Copy["文案精简: #2 删冗余说明 / #4 平实表达 / #5 再删一轮"]
    Slop --> Flow["交互顺手: #3 拍平弹窗 / #8 整行可点 / #9 参考真实应用"]
    Slop --> Polish["加载稳态: #7 零布局抖动 / #10 单一匹配骨架屏"]
    Visual & Copy & Flow & Polish --> Clean["干净、克制、可用的产品界面"]
```

| 编号 | 规则（英文 / 中文） | AI 味反例（Before） | 修复做法（After） | 适用维度 |
| :---: | --- | --- | --- | --- |
| #1 | **No colored left borders**<br>不用彩色左边框 | 每行订单都带一条不同颜色的粗左竖线 | 去掉装饰性彩边，靠留白和字重层级区分 | 视觉降噪 |
| #2 | **Delete extra text**<br>删掉多余说明文案 | 标题下、每个字段下、按钮下都塞解释整句话 | 删掉显而易见的废话，只留标签、控件和主按钮 | 文案精简 |
| #3 | **Never nest modals**<br>绝不嵌套弹窗 | 弹窗套弹窗再套确认弹窗（3–4 层堆栈） | 拍平为单一弹窗，用行内输入、标签和下拉联想完成 | 交互架构 |
| #4 | **Write plain copy**<br>写平实直白的文案 | 广告腔、自嗨文案（`Let's go!`、`Room to breathe`） | 改为直白功能词（`Upload files`、`Storage`、`Backups`） | 文案风格 |
| #5 | **Critique it, then delete more**<br>审视后继续删减 | 问候语 + KPI 卡片 + 筛选标签 + 冗余来源副文本 | 砍掉非核心统计与装饰，只留主任务列表与核心按钮 | 信息架构 |
| #6 | **Badges are for exceptions**<br>徽章只用于异常状态 | `Delivered` / `On time` / `Delayed` 每行都贴彩色胶囊 | 正常状态全部去掉徽章，只高亮红色的 `Delayed` 异常 | 视觉层级 |
| #7 | **No layout shift**<br>避免布局抖动 | 封面图晚加载把标题、日期框和按钮整块往下顶 | 提前预留精确容器高度，图片原地渐显、元素纹丝不动 | 性能与稳态 |
| #8 | **Make the full row clickable**<br>让整行都可点击 | 只有最右侧很小的下划线文字 `View` 能点 | 扩大点击热区至整行，配 Hover 高亮与右侧 `>` 箭头 | 交互热区 |
| #9 | **Study real apps**<br>研究真实应用 | 凭想象拼凑表单与结账布局 | 拆解对比多款成熟应用的线框结构，复用底部固定总价 + 主按钮范式 | 设计方法 |
| #10 | **Use one skeleton**<br>只用一套匹配的骨架屏 | 在 2×2 卡片骨架、“暂无消息”空态、纯横线骨架间连环闪烁 | 使用唯一一套与真实消息列表结构一致的骨架屏，平滑过渡到数据 | 加载体验 |

### 1.4 关键启示与实操避坑

- **把这 10 条当作默认审查清单，而不是死板禁令**：评论区多名开发者与设计师提醒，彩色左边框在确有分类语义时可以用，复杂表单的必要说明也可以收进 `?` 提示浮层而不是粗暴全删。
- **工程细节要顺带收口**：拍平嵌套弹窗（#3）后，务必检查关闭时键盘焦点是否正确回到触发按钮；给 AI 写 UI 规范时，建议同时约束间距尺度（如 `4/8/16/24px`）和“不要卡片套卡片”。
- **最省力的工作流是“极简起步 + 截图参考”**：先要求 Agent 只做最小核心功能并参考你认可的真实界面截图，再在收尾阶段用这 10 条逐项体检。

---

## 第二部分：文章中文全文翻译

# 如何给你的 UI 去「AI 味」（第一篇）

- **作者**：gokhan（`@gkurttech`）
- **发布时间**：`2026-12-24T08:22:00.000Z`
- **原文链接**：https://x.com/gkurttech/status/2136014514784989589

### 原帖正文翻译

如何给你的 UI 去「AI 味」（第一篇）

让界面看起来像 AI 生成的 10 个典型特征，以及逐条修复的方法。

---

### 视频内容逐条翻译与画面拆解（01:03）

> 说明：原视频无口播旁白，采用极简纯音乐配合动态排版与 10 组 UI 前后对比演示，结尾汇总全部 10 条并预告第二篇（`Follow for part 2`）。

#### #1 — 不用彩色左边框（`No colored left borders`，00:02–00:06）

![图 01：#1 不用彩色左边框 — 修改前后对比](./images/figure-01.jpg)

- **演示应用**：Marlow Bakery（导航：`Orders` / `Menu` / `Customers`）——「今日订单（`Today's orders`）」与「新增订单（`Add order`）」按钮
- **修改前（AI 味）**：每一行订单左侧都加了一条粗彩色竖条（蓝、黄、绿、紫、红）：
  - `Three tier wedding cake`（三层婚礼蛋糕）· `Priya Shah` — `$420` · `2:30 PM`
  - `24 butter croissants`（24 个黄油牛角包）· `Hotel Lindqvist` — `$84` · `3:00 PM`
  - `Lemon birthday cake`（柠檬生日蛋糕）· `Tom Baptiste` — `$56` · `3:15 PM`
  - `6 sourdough loaves`（6 条酸种面包）· `Corner Table` — `$48` · `4:00 PM`
  - `Dozen pistachio eclairs`（一打开心果闪电泡芙）· `Ana Ruiz` — `$66` · `4:45 PM`
- **修改后**：移除全部装饰性彩色左边框，靠干净的中性底色、留白与清晰的排版层级区分信息。

#### #2 — 删掉多余的文字（`Delete extra text`，00:07–00:11）

![图 02：#2 删掉多余文字 — 修改前后对比](./images/figure-02.jpg)

- **演示应用**：Fernway ——「导出交易记录（`Export transactions`）」弹窗
- **修改前（AI 味）**：表单里塞满了 5 句多余的解释性文字：
  - 弹窗副标题：*「导出可让您将交易记录从 Fernway 移出，并保存为可在其他工具中打开的文件。」*
  - **账户（`Account`）** 下方：*「请选择您要导出交易记录的账户。」*（选项：`Business checking`）
  - **日期（`Dates`）** 下方：*「只有在此范围内的交易才会包含在您的文件中。」*（`Jan 1 to Mar 31, 2026`）
  - **格式（`Format`）** 下方：*「CSV 最适合电子表格。PDF 最适合打印。」*（`CSV` / `PDF`）
  - **导出交易记录**按钮下方：*「点击此按钮将开始导出。文件就绪后将自动下载。」*
- **修改后**：删除全部冗余说明文案，只保留精炼的字段标签、输入控件和主操作按钮。

#### #3 — 绝不嵌套弹窗（`Never nest modals`，00:12–00:17）

![图 03：#3 绝不嵌套弹窗 — 修改前后对比](./images/figure-03.jpg)

- **演示应用**：日历（`March 2026`，`New event`）
- **修改前（AI 味）**：一层套一层的多级嵌套弹窗流程：`新建日程（New event）` → `添加访客（Add guests：搜索联系人、Maya Lindt、Jonas Weber、Lena Ortiz、Create group / Add guests）` → `创建分组（Create group：Group name）` → `放弃此分组？（Discard this group? — "Offsite crew won't be saved."，Keep editing / Discard）`。
- **修改后**：将整个流程拍平为一个单一的「新建日程（`New event`）」弹窗，用行内字段直接完成：`标题（Title：Team offsite）`、`开始时间（Starts：Thu, Mar 12 at 9:00 AM）`、`访客（Guests：行内头像标签 Maya、Jonas，以及直接展开的下拉联想 Lena Ortiz、Leo Tan）`，底部仅留「取消（`Cancel`）」/「创建日程（`Create event`）」。

#### #4 — 写平实直白的文案（`Write plain copy`，00:18–00:22）

![图 04：#4 写平实直白的文案 — 修改前后对比](./images/figure-04.jpg)

- **演示应用**：Cove（导航：`Files` / `Shared` / `Account`）
- **修改前（AI 味）**：在工具型产品里堆砌俏皮、广告腔十足的文案：
  - `Your files, finally free`（你的文件，终于自由了） / 按钮 `Let's go!`（冲吧！）
  - `Room to breathe`（呼吸空间，`42 GB of 100 GB used`）— `Add storage`
  - `Sleep well tonight`（今晚安心睡吧，`Last backup today at 2:10 AM`）— `Back up now`
  - `Better together, not apart`（相聚更美好，而非分离，`6 folders`）— `Share folder`
  - `Goodbye, clutter!`（再见，杂乱！`1.2 GB, removed after 30 days`）— `Delete forever`
- **修改后**：改为平实、直白、一眼可扫读的界面用语：
  - `Files`（文件） / 按钮 `Upload files`（上传文件）
  - `Storage`（存储空间，`42 GB of 100 GB used`）— `Add storage`
  - `Backups`（备份，`Last backup today at 2:10 AM`）— `Back up now`
  - `Shared folders`（共享文件夹，`6 folders`）— `Share folder`
  - `Deleted files`（已删除文件，`1.2 GB, removed after 30 days`）— `Delete forever`

#### #5 — 审视它，然后再删更多（`Critique it, then delete more`，00:23–00:28）

![图 05：#5 审视后继续删减 — 修改前后对比](./images/figure-05.jpg)

- **演示应用**：「预订（`Bookings`）」列表与「新增预订（`Add booking`）」按钮
- **修改前（AI 味）**：顶部堆着问候语（*「欢迎回来，Sam。这是今天发生的事情。」*）、3 张 KPI 数据卡片（`128 Bookings`、`94% Occupancy`、`4.8 Rating`）、筛选胶囊标签（`All` / `Upcoming` / `Past` / `Canceled`），并且每条记录下都带着啰嗦的来源描述（*「3 天前在网站上预订」*等）：
  - `Ines Carvalho` · `Lake cabin` — `Jan 8 to Jan 12`
  - `Marcus Hale` · `Pine cabin` — `Jan 9 to Jan 11`
  - `Yuki Tanabe` · `Ridge cabin` — `Jan 14 to Jan 18`
  - `Dana and Lou` · `Lake cabin` — `Jan 15 to Jan 20`
- **修改后**：砍掉问候语、KPI 指标栏、非必要的筛选标签和干扰视线的预订来源副文案，只保留最核心的预订列表和「新增预订」按钮。

#### #6 — 徽章只用于异常状态（`Badges are for exceptions`，00:29–00:33）

![图 06：#6 徽章只用于异常状态 — 修改前后对比](./images/figure-06.jpg)

- **演示应用**：Northpier Freight（导航：`Shipments` / `Carriers`）——「货运单（`Shipments`）」与 `Add shipment`
- **修改前（AI 味）**：每一行都贴了彩色状态徽章：
  - `Rotterdam to Oslo`（`Delivered Dec 18`）— 绿色 `Delivered` 徽章
  - `Porto to Dublin`（`Arrives Dec 23`）— 蓝色 `On time` 徽章
  - `Hamburg to Gdansk`（`Arrives Dec 24`）— 蓝色 `On time` 徽章
  - `Antwerp to Bergen`（`Arrives Dec 29, was Dec 24`）— 红色 `Delayed` 徽章
  - `Malmo to Tallinn`（`Arrives Dec 27`）— 蓝色 `On time` 徽章
  - `Lisbon to Cork`（`Delivered Dec 17`）— 绿色 `Delivered` 徽章
- **修改后**：去掉所有正常行（`Delivered` / `On time`）的徽章，只在唯一需要关注的异常项 `Antwerp to Bergen` 上保留红色 `Delayed` 徽章，让问题一眼跳出。

#### #7 — 不要产生布局抖动（`No layout shift`，00:34–00:39）

![图 07：#7 避免布局抖动 — 修改前后对比](./images/figure-07.jpg)

- **演示应用**：Casa Marea（导航：`Rooms` / `Restaurant`）——「双人海景房（`Double room, sea view`）」，`$148 per night`，日期框 `Feb 6, 2026` / `Feb 9, 2026`，按钮 `Book room`，提示 `Free cancellation until Feb 4`
- **修改前（AI 味）**：头图晚加载撑开高度后，下方的标题、价格、日期选择器和「预订房间（`Book room`）」按钮整块被往下顶（画面用虚线框与向下箭头标出位移）。
- **修改后**：提前为图片预留精确高度，图片加载完毕原地呈现，页面其余元素纹丝不动。

#### #8 — 让整行都可点击（`Make the full row clickable`，00:40–00:44）

![图 08：#8 让整行都可点击 — 修改前后对比](./images/figure-08.jpg)

- **演示应用**：Linden Clinic（导航：`Patients` / `Calendar`）——「患者（`Patients`）」与 `Add patient`
- **列表行**：`Amara Osei`（`Next visit Jan 6`）、`Felix Brandt`（`Next visit Jan 7`）、`Rosa Delgado`（`Next visit Jan 7`）、`Theo Marsh`（`Next visit Jan 12`）、`Wen Li`（`Next visit Jan 15`）
- **修改前（AI 味）**：只有每一行最右侧一个很小的下划线文字 `View` 可以点击。
- **修改后**：将整行都设为宽敞的点击热区，鼠标悬停时整行高亮（示例停留在 `Felix Brandt` 行），右侧配克制的 `>` 箭头指示。

#### #9 — 研究真实的应用（`Study real apps`，00:45–00:50）

![图 09：#9 研究真实的应用 — 线框对比与结账页](./images/figure-09.jpg)

- **演示应用**：Petal Post（导航：`Shop` / `Cart`）——「结账（`Checkout`）」，`Deliver to: 18 Alder Street, Leeds`、`Delivery date: Sat, Feb 14`、`Card: Visa ending in 4417`、`Total $64.00`、`Place order`
- **画面演示**：将 3 款真实移动应用的结账页线框图并排对照，提炼出它们共有的「底部固定金额汇总 + 主操作按钮」成熟结构，再将其应用到 `Checkout` 界面。

#### #10 — 只使用一套骨架屏（`Use one skeleton`，00:51–00:56）

![图 10：#10 只使用一套骨架屏 — 4 阶段加载过程](./images/figure-10.jpg)

- **演示应用**：Brightwell Tutoring（导航：`Lessons` / `Messages`）——「消息（`Messages`）」
- **修改前（AI 味，底部进度条第 1–3 段）**：加载过程在 3 个互不匹配的占位状态之间连环闪烁——先出现 2×2 卡片网格骨架屏，接着闪现错误的 `"No messages yet"`（暂无消息）空状态，又跳成纯横线文本骨架屏，最后才突然切换到真实列表。
- **修改后（第 4 段及核心要点）**：不要在多种加载态与错误空态之间反复横跳，只使用唯一一套与真实消息列表结构一致的骨架屏，平滑过渡为真实收件箱内容（`Hana Brooks`、`Owen Diaz`、`Priya Nair`、`Leo Kowalski`、`Sofia Almeida`）。

#### 片尾总览（00:57–01:02）

1. 不用彩色左边框（`No colored left borders`）
2. 删掉多余文字（`Delete extra text`）
3. 绝不嵌套弹窗（`Never nest modals`）
4. 写平实直白的文案（`Write plain copy`）
5. 审视它，然后再删更多（`Critique it, then delete more`）
6. 徽章只用于异常状态（`Badges are for exceptions`）
7. 不要产生布局抖动（`No layout shift`）
8. 让整行都可点击（`Make the full row clickable`）
9. 研究真实的应用（`Study real apps`）
10. 只使用一套骨架屏（`Use one skeleton`）

*关注以查看第二篇（`Follow for part 2`）— `@gkurttech`*

---

## 第三部分：评论区总结内容

### 1. 元信息与采样说明

- **原帖链接**：https://x.com/gkurttech/status/2136014514784989589
- **原作者**：gokhan（`@gkurttech`）
- **采样视图**：`relevance`（130 条）+ `recency`（84 条）双视图合并去重
- **去重总量 / 截取窗口**：去重共 **184** 条，按时间倒序截取最近 **100** 条（**已触达 100 条上限**）
- **窗口时间跨度（UTC）**：`2026-12-24T18:55:48Z` → `2026-12-26T05:53:53Z`
- **说明**：原帖核心内容为 63 秒无旁白演示视频，因此评论区除了针对 10 条规则的共鸣与辩论外，还出现了大量“求把视频转为文本清单 / Prompt / `SKILL.md`”的诉求。

### 2. 总体概览与情绪分布

基于最近 100 条窗口的精确预分类统计与人工复核（复核后未发现卖账号、代理或币圈引流等伪装广告）：

| 分类 | 条数 | 占比 | 说明 |
| --- | ---: | ---: | --- |
| 原作者回复 | 2 | 2% | 窗口内含 2 条实质回应 |
| 实质人类讨论 | 67 | 67% | 含观点共鸣、反驳探讨、经验分享与工具化诉求（注：其中 8 条顺带 `@grok` / `@bot` 提问） |
| 简短赞叹 / 互动 | 12 | 12% | 收藏、致谢、短评与 `@` 好友 |
| AI Bot / 工具召唤指令 | 19 | 19% | `@bot`: 11、`@grok`: 7、`@threadreaderapp`: 1 |
| 疑似引流广告（已剔除） | 0 | 0% | 人工复核无漏网推广回复 |

```mermaid
flowchart LR
    Total["采样窗口 100 条 (去重 184)"] --> H["实质人类讨论 67"]
    Total --> B["AI Bot 召唤 19"]
    Total --> S["简短赞叹互动 12"]
    Total --> A["原作者回复 2"]
    Total --> P["已剔除广告 0"]
    B --> B1["@bot 11"]
    B --> B2["@grok 7"]
    B --> B3["@threadreaderapp 1"]
```

- **一句话核心结论**：绝大多数开发者与设计从业者高度认同“AI 生成 UI 的通病在于过度装饰、冗余文案和交互失控”，评论区最强烈的共鸣集中在**克制与删减**，而最迫切的现实需求则是**将这套视频清单沉淀为可直接喂给 Coding Agent 的 `SKILL.md` 或文本 Prompt**；同时也有专业声音提醒不要把“去 AI 味”变成教条。

### 3. 原作者官方补充

#### 3.1 窗口内回复（2 条）

1. **谈文案与风格取舍**（`2026-12-24T21:02:38Z`，赞 4 / 评 1，[原评链接](https://x.com/gkurttech/status/2136205937102774410)）：
   > 即使你想走繁复主义（maximalism）路线，也没人愿意读 AI 生成的文字。因此要么彻底重写文案，要么选择更容易掌控的极简主义。
2. **回应观点重合质疑**（`2026-12-24T18:55:48Z`，赞 33 / 评 4，[原评链接](https://x.com/gkurttech/status/2136174017090646247)）：
   > 我让 Grok 和 Claude 在全网搜罗了几十条类似经验，看起来和你的内容有很多重合，抱歉 😣

#### 3.2 窗口外 DOM 观察补充（仅供上下文参考）

在检查原帖主视图时还观察到以下两条早期回复（发布时间早于最近 100 条窗口起点 `18:55:48Z`，未计入上方统计表）：

- `@gkurttech` 在 `2026-12-24T17:37:04Z`（[原评链接](https://x.com/gkurttech/status/2136154201277247548)）回复 `@theXipuLi` 时总结了 AI 写 UI 文案的三大典型症状：① 像在写广告营销文案；② 默认用户已经掌握所有上下文；③ 自以为幽默且人见人爱——并预告正在做一个专门修复这些问题的工具。
- `@gkurttech` 在 `2026-12-24T12:01:32Z`（[原评链接](https://x.com/gkurttech/status/2136069763134595349)）对 `@code_bucks_98` 建议的“给 Agent 规定 `4/8/16/24px` 小间距尺度”回复 `noted ✍️🧐`。

### 4. 核心讨论主题归类

#### 主题一：强烈呼吁封装为 `SKILL.md` / Agent Prompt（最高频诉求）

由于原帖只有视频没有正文列表，大量开发者直接发问或召唤 Bot 提取为规则文件：

- `@krismicinski`（[原评](https://x.com/krismicinski/status/2136656984795718085)）：询问能否提供一份 `SKILL.md`。
- `@jacolansac`（[原评](https://x.com/jacolansac/status/2136579457670390197)）：称赞这是近期 AI 设计领域最有用的内容，希望汇总更多规则做成 skill。
- `@AlexCrudu`（[原评](https://x.com/AlexCrudu/status/2136421642742161668)）：吐槽“没有配套文字，我怎么把视频喂给我的 Agent？”
- `@hey_atharva`（[原评](https://x.com/hey_atharva/status/2136394450666701300)）、`@ClubBotguin`（[原评](https://x.com/ClubBotguin/status/2136474744694382963)）、`@nirgn975`（[原评](https://x.com/nirgn975/status/2136382759556071728)）、`@noahshopguide`（[原评](https://x.com/noahshopguide/status/2136588883819405640)）以及 `@antiidotee_`（[原评](https://x.com/antiidotee_/status/2136221574470742114)）均集中索要 Prompt 或 Skill。
- `@krisolo7`（[原评](https://x.com/krisolo7/status/2136517377030496631)）直接付诸行动，在评论区分享了自己根据该视频整理的开源设计 Skill（GitHub 仓库 `Heroko699/unslop-ten`），让编码 Agent 检查这 10 项并在删减前先询问用户。
- `@hakluke`（[原评](https://x.com/hakluke/status/2136645012838600855)）、`@BeveySpits`（[原评](https://x.com/BeveySpits/status/2136572381955305974)）、`@elias_pfeffer`（[原评](https://x.com/elias_pfeffer/status/2136515172852523391)）、`@mohgharabawy`（[原评](https://x.com/mohgharabawy/status/2136424093729857807)）等则直接呼叫 `@grok` / `@bot` 把视频提取为可执行规则清单。

#### 主题二：对 AI 冗余、嵌套与“模板味”的强烈共鸣与增补

不少一线开发者表示“功能做完后 80% 的时间都在干这些去味工作”（`@thevdm_`，[原评](https://x.com/thevdm_/status/2136564816789623085)），并补充了视频未覆盖的高频 AI 味特征：

- **冗余文案与废话**：`@RealDrunkenmage`（[原评](https://x.com/RealDrunkenmage/status/2136213885661155643)）直言 AI 生成的 UI 过于啰嗦；`@tryjude`（[原评](https://x.com/tryjude/status/2136231869570285749)）的做法是直接加一句 `"remove every filler text"`。
- **过度套框 / 卡片嵌套**：`@OdayNoman`（[原评](https://x.com/OdayNoman/status/2136234587365769713)）建议第二期讲“别把所有东西都塞进卡片，有时候一条线加留白就够了”；`@mathi_thangavel`（[原评](https://x.com/mathi_thangavel/status/2136187402511356212)）补充“第 11 条特征：卡片套卡片套卡片，去掉一层边框，一半 AI 味就没了”；`@SeniM_97`（[原评](https://x.com/SeniM_97/status/2136511939304206719)）则指出 AI 总是把空间塞满、缺乏留白。
- **紫色渐变与中间点分隔符**：`@nrn4imur`（[原评](https://x.com/nrn4imur/status/2136531820439326915)）调侃“紫色渐变应该上榜两次”；`@TiinyHost`（[原评](https://x.com/TiinyHost/status/2136527653049925909)）呼应早期创业落地页清一色紫色渐变；`@tdudek4`（[原评](https://x.com/tdudek4/status/2136593222667559399)）幽默吐槽记得删掉满屏的 `• • •` 中间点分隔符。
- **嵌套弹窗与无障碍焦点细节**：`@pachacutec_vibe`（[原评](https://x.com/pachacutec_vibe/status/2136623136171082210)）补充了非常专业的工程细节——拍平“添加访客”多层弹窗时，**还要验证关闭后键盘焦点是否回到触发该流程的按钮上**。
- **动效去 AI 味**：`@piefayth`（[原评](https://x.com/piefayth/status/2136526299065979175)）追问后续是否会讲如何给 UI 动画去 AI 味。

#### 主题三：克制与边界——反驳“一刀切”教条

评论区不乏冷静反思，提醒不要机械照抄规则：

- **彩色左边框并非原罪**：`@Doctorthe113`（[原评](https://x.com/Doctorthe113/status/2136403700231139729)）指出彩色左边框本有其合理用途，只是 AI 喜欢滥用；`@b_rvier`（[原评](https://x.com/b_rvier/status/2136407921374405094)）和 `@mikubeam`（[原评](https://x.com/mikubeam/status/2136310689761476662)）也表示合理使用时挺好用。
- **删除帮助文案的折中方案**：`@GorkaCesium`（[原评](https://x.com/GorkaCesium/status/2136617546191171668)）和 `@Ykulvaarlck`（[原评](https://x.com/Ykulvaarlck/status/2136495329105310036)）认为有些场景解释性文字难以避免；`@fabioNdev`（[原评](https://x.com/fabioNdev/status/2136600378439270609)）给出实用折中方案：**把说明文字收进 `?` 提示图标/Popover 里**，既保清爽又不丢失澄清。
- **色彩的重要性**：`@TheRobKennedy`（[原评](https://x.com/TheRobKennedy/status/2136192099447959992)）提醒过分去色会忽略绝大多数用户的视觉习惯与色彩本身的信息传达功能。
- **核心在于减法与设计师判断力**：`@byrrgis`（[原评](https://x.com/byrrgis/status/2136177404808733056)）精辟总结：“这 10 条归根结底都是克制（restraint）——只有当有人愿意删东西时，界面才开始像被设计过的。”`@harjotsinghkaur`（[原评](https://x.com/harjotsinghkaur/status/2136435707425980720)）也认为根本问题在于缺乏明确指令与设计判断，AI 自己“发挥创意”就容易产出 slop。

#### 主题四：字体作者与“meta 吐槽”名场面

- **Inter 字体作者亲自下场**：`@rsms`（Rasmus Andersson，赞 36 / 评 2，[原评](https://x.com/rsms/status/2136234923350745419)）幽默点评视频自身海报排版：“Step 1: 开启 Inter 的 `opsz` 光学字号轴（你海报里的正文用了大字号版 Inter 来排小字）”。
- **对视频本身与营销套路的吐槽**：`@Anubhavick`（[原评](https://x.com/Anubhavick/status/2136508533344805260)）和 `@pyro143143`（[原评](https://x.com/pyro143143/status/2136488921735303372)）觉得演示视频本身仍带点 AI 模板感；`@calvinhobbes881`（[原评](https://x.com/calvinhobbes881/status/2136583985560166704)）吐槽“这本可以是一封邮件/图文”；`@danieldrizin`（[原评](https://x.com/danieldrizin/status/2136504234397090085)）调侃 X 上常见的“评论 CLAUDE.md 就送你 skill”引流话术。

#### 主题五：社区分享的实战 Prompt 与 AI 协作策略

- **“极简起步，按需加回”**：`@Kawaruuu3`（[原评](https://x.com/Kawaruuu3/status/2136229570798104715)）分享自己总让 Agent 从绝对最小核心功能开始做，“宁可精简到怕缺功能，因为发现缺了什么远比发现该删什么容易”。
- **直接给参考截图**：`@SeanMMasters`（[原评](https://x.com/SeanMMasters/status/2136190341506318754)）给出最朴素的“1–100 篇通用秘籍”：找几张你喜欢的真实界面截图丢给 AI 说 `"like this"`。
- **反查代码里的偷懒补丁**：`@fellowholder`（[原评](https://x.com/fellowholder/status/2136230059983913002)）推荐 Prompt `"list any workarounds in the codebase"`，揪出 Agent 硬编码或打补丁偷懒的地方。
- **维护个人规范文件**：`@16kalmond`（[原评](https://x.com/16kalmond/status/2136379814344864107)）表示每次都会固定附带自己几个月前手写的 txt 规范文件；`@carolletta`（[原评](https://x.com/carolletta/status/2136340071120843180)）则认为先加上 `"minimalist"` 就能滤掉不少噪声。

### 5. 实操建议与共识提炼

1. **先用减法约束起步，再做视觉判断**：在 Prompt/规范中明确要求“最小核心功能、无废话占位、不嵌套卡片与弹窗、只给异常打徽章”，比事后逐条修补更省力。
2. **规则服务于语义，而非机械禁令**：彩色左边框、色彩区分、帮助文案在确有信息价值时依然有用；复杂或低频说明建议折叠到 `?` Tooltip/Popover 中，而不是一律粗暴删除。
3. **补齐工程与无障碍底线**：拍平嵌套弹窗后记得校验键盘焦点回退；为异步媒体预留尺寸避免布局抖动（CLS）；用与真实内容结构一致的单一骨架屏消除闪烁。
4. **沉淀为可复用的文本规范 / `SKILL.md`**：将这 10 条规则加上“不套娃卡片、少用紫色渐变、控制间距尺度（4/8/16/24px）、参考真实应用截图”合并为项目级 UI 审查清单，在 PR Review 或 Agent 交付前跑一遍。
