# 让 AI 真正做出你想要界面的 50 个设计术语（概要总结 · 全文翻译 · 评论洞察）

> **英文原标题**：50 design words that make AI build what you actually want
> **作者**：Isaac（`@isaacdsign`）
> **发布时间**：2026-12-26T18:09:49.000Z
> **原文链接**：https://x.com/isaacdsign/status/2136887219574939948
> **配套本地文件**：[英文原稿](./50-design-words-that-make-ai-build-what-you-actually-want.md) ｜ [独立评论区报告](./comments-summary.md)

![Cover](./images/cover.jpg)

---

## 第一部分：整篇文章概要总结

### 1.1 一句话定位

把“让它更现代”“让它更出彩（make it pop）”这类模糊指令翻译为精确的 UI/UX 行业术语：按**布局、组件、浮层、表面质感、文案排版、交互状态、动效** 7 大类别精选 50 个高频设计词，每个词均配一句话释义与可直接复制的 AI Prompt，适用于 Claude、Grok Build、v0、Lovable 等全部编程/建站工具。

### 1.2 核心观点

- **好 Prompt 的瓶颈往往不是技术，而是缺乏精确词汇**：同样一个需求，泛泛地说“现代一点”只能让 AI 瞎猜；换成 `bento grid` + `hairline borders` + `stagger`，一句话就能锁定准确效果。
- **AI 默认会跳过“状态”与“细节约束”**：像骨架屏（`skeleton`）、空状态（`empty state`）、焦点环（`focus ring`）、行内校验（`inline validation`）、渐进式披露（`progressive disclosure`）这些提升产品质感的要素，往往必须点名要求 AI 才会补齐。
- **反向词同样重要**：比如 AI 非常爱在每个区块标题上方塞一个 `eyebrow`（眉标），知道它的名字才能一句话干净删掉（`Remove the eyebrows`）。
- **组合调用远胜单点堆砌**：最清晰的组合公式是按 **布局 → 组件 → 表面质感 → 状态 → 动效** 的顺序串联描述。

### 1.3 方法论

本文 7 大设计术语类别构成一套完整的 AI 界面描述词库：

```mermaid
flowchart LR
    L["01. 布局 Layout<br/>8 个术语<br/>(便当格/瀑布流/全出血...)"] --> C["02. 组件 Components<br/>10 个术语<br/>(面包屑/分段控件/命令面板...)"]
    C --> O["03. 浮层 Overlays<br/>6 个术语<br/>(抽屉/底部面板/吐司...)"]
    O --> S["04. 表面 Surfaces<br/>8 个术语<br/>(暗幕/背景模糊/发丝线...)"]
    S --> T["05. 文案 Text<br/>4 个术语<br/>(眉标/行数截断/均衡换行...)"]
    T --> ST["06. 状态 States<br/>6 个术语<br/>(骨架屏/空状态/乐观UI...)"]
    ST --> M["07. 动效 Motion<br/>8 个术语<br/>(缓出/弹簧/错落入场...)"]
```

| 类别 | 数量 | 高频代表术语（直击痛点） | 典型替代的模糊表述 |
| --- | --- | --- | --- |
| 01. 布局 Layout | 8 | `Bento grid`、`Masonry`、`Full-bleed`、`Container`、`Split layout`、`Zigzag layout`、`Sticky header`、`Floating nav` | “排版高级一点/现代一点” |
| 02. 组件 Components | 10 | `Breadcrumbs`、`Progress stepper`、`Tabs`、`Segmented control`、`Command palette`、`Combobox`、`Chip`、`Badge`、`Kebab menu`、`Split button` | “加个切换/菜单/标签/下拉框” |
| 03. 浮层 Overlays | 6 | `Drawer`、`Bottom sheet`、`Popover`、`Tooltip`、`Toast`、`Banner` | “弹出一个弹窗（popup）” |
| 04. 表面 Surfaces | 8 | `Scrim`、`Backdrop blur`、`Mesh gradient`、`Grain`、`Hairline`、`Elevation`、`Dot grid`、`Edge fade` | “看起来更有质感/像毛玻璃/字看清点” |
| 05. 文案 Text | 4 | `Eyebrow`、`Subhead`、`Line clamp`、`Balanced text` | “去掉上面小字/别让标题掉一个孤词” |
| 06. 状态 States | 6 | `Skeleton`、`Empty state`、`Focus ring`、`Inline validation`、`Progressive disclosure`、`Optimistic UI` | “加载别闪烁/表单别太乱/点完马上有反应” |
| 07. 动效 Motion | 8 | `Ease-out`、`Spring`、`Scroll reveal`、`Stagger`、`Marquee`、`Parallax`、`Crossfade`、`Shared element transition` | “动效丝滑一点（make it smooth）” |

### 1.4 关键启示与实操避坑

1. **防歧义命名细节**：iOS 中 `stepper` 常指加减数字控件，想表达多步进度条时改用 **`progress stepper`** 更安全；`tooltip` 无法在触屏手机上悬停触发，绝不要把关键信息放进 `tooltip`。
2. **区分容易混淆的组件对**：`Tabs` 切换不同区块内容，而 `Segmented control` 切换同一数据的展示视图（如日/周/月）；`Chip` 可点击筛选/移除，而 `Badge` 仅做只读状态展示；`Toast` 自动消失，而 `Banner` 持续驻留提醒关键事件。
3. **无障碍与减弱动态偏好**：为每个按钮、链接和输入框加上清晰 `focus ring`；加 `scroll reveal` 时记得要求“为开启 `prefers-reduced-motion` 的用户关闭”。
4. **遇词穷时先截图反问 AI**：把心仪的界面截图发给 AI 问一句 `What is this pattern called?`，就能快速定位标准术语并沉淀进自己的提示词表。

---

## 第二部分：文章中文全文翻译

# 让 AI 真正做出你想要界面的 50 个设计术语

向 AI 精准描述你想要什么并不总是容易的。于是人们最终只会敲出“让它更现代一点”或者“让它更出彩（make it pop）”之类的话，把猜心思的活儿全丢给了 AI。

很多时候，你脑海里想的那个东西早就有一个现成的术语。一旦知道了这个词，你一句话就能交代清楚。

来看看同一个需求的两种写法：

**模糊写法**：让功能介绍区块看起来更现代一点。

**精确写法**：把功能介绍区块改成**便当格（bento grid）**，一张大卡片配三张小卡片。去掉阴影，改用**发丝线边框（hairline borders）**，并在它们出现时做**错落入场（stagger）**。

![Figure 1](./images/figure-01.jpg)

下面这 50 个设计术语都非常值得掌握，每一个都附带简短释义和一段可直接复制改编的 Prompt。它们在 Claude、Grok Build、v0、Lovable 或任何你用来搭建产品的工具里都管用。

当然，拿来跟人类设计师沟通也一样管用 :)

### 01. 布局（Layout）

用于描述页面上各个元素如何排布的词汇。

## 便当格（Bento grid）

由不同尺寸的卡片组成的网格，通常会有一两张更大的卡片作为视觉焦点。非常适合在不显得千篇一律的前提下，同时展示多项功能。

***Prompt:*** *把功能区展示为便当格（bento grid），主功能用一张大卡片，周围放三张小卡片。*

## 瀑布流（Masonry）

等宽的多列布局，每张卡片保持各自原本的高度，类似 Pinterest。尤其适合照片画廊以及长短不一的内容流。

***Prompt:*** *把图库排成 3 列的瀑布流（masonry grid），间距 16px，不要裁剪图片。*

![Figure 2](./images/figure-02.jpg)

## 全出血（Full-bleed）

一路延伸到屏幕最边缘、没有任何左右留白的元素。常用于大幅图片、背景和视频。

***Prompt:*** *让首屏主图（hero image）做成全出血（full-bleed），但让上面的文字继续与页面其他部分保持对齐。*

## 容器（Container）

一个看不见的盒子，用来防止内容在大屏幕上拉得过宽。它通常会设定一个最大宽度，并保持在页面中居中。

***Prompt:*** *把页面内容放进一个居中容器（container）里，最大宽度 1200px，移动端左右内边距 16px。*

![Figure 3](./images/figure-03.jpg)

## 分屏布局（Split layout）

把一个区块一分为二，通常一侧放文字、另一侧放图片。常见于首屏（hero）和注册页。

***Prompt:*** *注册页采用分屏布局（split layout），左侧放表单，右侧放撑满高度的图片。*

## 之字形交错布局（Zigzag layout）

图文行在每一行交替调换左右位置：图右、图左、图右。用来逐一介绍多项功能时非常讨喜，能避免每行长得一模一样。

***Prompt:*** *用之字形交错布局（zigzag layout）展示这三个功能。移动端统一把图片放在文字上方。*

![Figure 4](./images/figure-04.jpg)

## 吸顶导航栏（Sticky header）

当页面在下方滚动时始终固定在顶部的栏。其他元素也可以设置粘性固定（sticky），比如侧边栏、表头或购买按钮。

***Prompt:*** *把页头设为吸顶（sticky）。页面开始滚动后，给它加上纯色背景和一条细底线。*

## 悬浮导航（Floating nav）

与屏幕边缘略微拉开距离的导航栏，通常做成圆角胶囊形。它不会横跨整个页面，而是呈现出悬浮在页面之上的感觉。

***Prompt:*** *把页头换成悬浮导航（floating nav）：居中胶囊造型，距顶部 16px，滚动时保持可见。*

![Figure 5](./images/figure-05.jpg)

### 02. 组件（Components）

几乎每个界面里都会出现的较小积木块。

## 面包屑（Breadcrumbs）

显示你当前所在位置的一小串层级链接，例如 `首页 / 项目 / 设置`。当产品存在多层嵌套页面时非常实用。

***Prompt:*** *在页面标题上方加面包屑（breadcrumbs）。除了当前页以外，每一级都要做成可点击链接。*

## 步骤条（Stepper）

可视化指示用户在一个多步流程（如结账或新手引导）中走到了哪一步。在 iOS 里，stepper 通常指加减号数字控件，所以使用 **`progress stepper`** 会更稳妥。

***Prompt:*** *把这张表单拆成三部分，并在顶部加一个步骤条（progress stepper）：基本信息、收货地址、付款。*

![Figure 6](./images/figure-06.jpg)

## 标签页（Tabs）

一排用来在同一个区域里切换不同内容板块的标签。

***Prompt:*** *把设置页拆成几个标签页（tabs）：通用、团队、账单。给当前激活的标签加下划线。*

## 分段控件（Segmented control）

外观有点像标签页，但它切换的是**同一份内容的不同视图**，比如图表上的“日 / 周 / 月”。所有选项并排放在一个圆角框内，因此数量要少、字数要短。

***Prompt:*** *在图表上方加一个分段控件（segmented control），用来切换日、周、月视图。*

![Figure 7](./images/figure-07.jpg)

## 命令面板（Command palette）

覆盖在所有内容之上的搜索框，通常用 `Cmd + K` 或 `Ctrl + K` 呼出。你可以用它快速跳转页面、查找内容或触发快捷操作。

***Prompt:*** *添加一个用 `Cmd + K` 打开的命令面板（command palette），包含页面、最近访问项和快捷操作。*

## 可搜索下拉框（Combobox）

一个允许直接打字的下拉选择框。随着你输入，候选列表会实时缩短；遇到长列表时，它比普通下拉框好用得多。

***Prompt:*** *把国家字段做成可搜索下拉框（combobox），用户可以打字筛选列表，并用方向键选择。*

![Figure 8](./images/figure-08.jpg)

## 筛选标签 / 筹码（Chip）

一个可以点击的小圆角元素，通常用于筛选内容或移除已选项。

***Prompt:*** *在列表上方加一排筛选标签（filter chips）。选中的标签用实心填充，并带一个用来移除的小 `x`。*

## 徽章（Badge）

用于展示状态或数字的小标签，比如 `New` 或 `3`。它看起来和 Chip 很像，但只是用来展示信息，而不是用来点击的。

***Prompt:*** *给每张发票加上状态徽章（status badge）：已支付、待支付或已逾期。*

![Figure 9](./images/figure-09.jpg)

## 竖三点菜单（Kebab menu）

出现在列表项或卡片旁边的三个竖排小圆点。点击它通常会展开编辑、复制、删除等附加操作。如果是三个横排小圆点，则叫肉丸菜单（meatball menu）——没错，真的叫这个名字。

***Prompt:*** *把编辑、复制和删除收进每一行末尾的竖三点菜单（kebab menu）里。*

## 分体按钮（Split button）

由两部分组成的按钮：点击主体触发主操作，点击旁边的小箭头则展开包含相关操作的下拉菜单。

***Prompt:*** *把“发布”做成分体按钮（split button），下拉菜单里放“定时发布”和“存为草稿”。*

![Figure 10](./images/figure-10.jpg)

### 03. 浮层（Overlays）

浮现在页面之上的元素。如果你把它们统统叫作“弹窗（popup）”，AI 大概率会随机给你塞一个。

## 抽屉（Drawer）

从屏幕侧边滑出的面板。适合在不让用户离开当前页面的前提下展示更多详情。

***Prompt:*** *点击某一行时，从右侧滑出一个宽 480px 的抽屉（drawer）展示详情，背后表格保持可见。*

## 底部面板（Bottom sheet）

基本就是移动端的抽屉。它从屏幕底部向上滑出，通常可以通过向下滑动来收起。

***Prompt:*** *移动端点击筛选时，打开带拖拽手柄的底部面板（bottom sheet），支持下滑关闭。*

![Figure 11](./images/figure-11.jpg)

## 气泡卡片（Popover）

出现在被点击元素旁边的小面板，里面可以放按钮、输入框或简短表单。

***Prompt:*** *在按钮下方用气泡卡片（popover）打开筛选器，点击外部区域时关闭。*

## 文字提示（Tooltip）

鼠标悬停在某个元素上时出现的小提示标签，通常只用几个字说明图标或按钮的作用。不过别把重要信息放进 Tooltip，因为手机上没有悬停操作。

***Prompt:*** *给工具栏的图标按钮加上文字提示（tooltips），在鼠标悬停和键盘聚焦时显示。*

![Figure 12](./images/figure-12.jpg)

## 吐司提示（Toast）

在屏幕边缘弹出并在片刻后自动消失的简短消息，非常适合用来确认某项操作已成功。

***Prompt:*** *保存后，在右下角弹出一个吐司提示（toast），文案为“更改已保存”，并附带“撤销”按钮。*

## 横幅通知（Banner）

用于传达必须让人看到的信息的全宽横条，比如付款失败或试用期即将结束。与 Toast 不同，它会一直留在那里。

***Prompt:*** *当试用期只剩 3 天时，在顶部显示一条横幅（banner），带升级链接和关闭按钮。*

![Figure 13](./images/figure-13.jpg)

### 04. 表面质感（Surfaces）

用来形容元素近看时质感的词汇——人们说“让它看起来高级一点”时，通常指的就是这些。

## 暗幕 / 渐变遮罩（Scrim）

垫在图片与上方文字之间的深色半透明层，用来确保文字清晰可读，通常做成逐渐淡出的渐变。模态框背后那层变暗的背景也叫 scrim。

***Prompt:*** *给首屏主图下半部分加一层暗幕（scrim），从 60% 黑色渐变到透明，让白色文字清晰易读。*

## 背景模糊（Backdrop blur）

把元素背后的画面模糊掉，营造磨砂玻璃的质感，是玻璃拟态（glassmorphism）的核心要素之一。

***Prompt:*** *给导航栏加上背景模糊（backdrop blur），搭配 70% 不透明度的白色背景。*

![Figure 14](./images/figure-14.jpg)

## 弥散渐变（Mesh gradient）

由多种颜色以柔和、不规则的形状彼此融合而成的渐变。与普通线性渐变不同，它不沿着单一的直线方向过渡。

***Prompt:*** *首屏背景使用弥散渐变（mesh gradient），配色为浅蓝、纯白和一点点蜜桃色，保持克制柔和。*

## 颗粒噪点（Grain）

铺在纯色、渐变或照片上的一层细微噪点。它能增加质感，还能遮盖平滑渐变里偶尔出现的色带断层。

***Prompt:*** *在渐变上叠加一层细腻的颗粒噪点（grain），不透明度约 5%。*

![Figure 15](./images/figure-15.jpg)

## 发丝线（Hairline）

非常纤细的线条，通常只有 1px，颜色只比背景深一点点，用于安静克制地分隔元素。

***Prompt:*** *去掉卡片的阴影，改用 1px 的发丝线边框（hairline borders），颜色为 8% 不透明度的黑色。*

## 海拔层级（Elevation）

某个元素看起来“浮在页面上方多高”。层级越高，它的阴影就越大、越柔和。

***Prompt:*** *使用三级海拔阴影（elevation）：卡片无阴影，下拉菜单用小阴影，模态框用大阴影。*

![Figure 16](./images/figure-16.jpg)

## 点阵网格（Dot grid）

均匀排列的小圆点，像点阵笔记本一样。这是给空白背景增加纹理质感最简单的方法。

***Prompt:*** *在首屏后方加上点阵网格（dot grid）：1px 圆点，间距 24px，用极浅的灰色。*

## 边缘渐隐（Edge fade）

让内容在边缘处逐渐淡出，而不是生硬地一刀切。常用于滚动 Logo 墙和横向轮播。

***Prompt:*** *给 Logo 排左右两侧加上边缘渐隐（edge fade），让 Logo 柔和淡出而不是被截断。*

![Figure 17](./images/figure-17.jpg)

### 05. 文案排版（Text）

用于描述标题周围文字、以及文字过多时该如何处理的词汇。

## 眉标（Eyebrow）

放在大标题上方的一小行文字，通常是分类或短标签。AI 工具非常喜欢在几乎每个区块里都塞一个眉标，所以当你想把它们删掉时，知道这个词同样超级实用。

***Prompt:*** *删掉各区块标题上方的眉标（eyebrows），只保留首屏里的那一个。*

## 副标题（Subhead）

大标题下方用来做进一步解释的一两句话。

***Prompt:*** *给首屏写一句副标题（subhead）：一句话、20 词以内，说清楚产品做什么以及给谁用。*

![Figure 18](./images/figure-18.jpg)

## 行数截断（Line clamp）

在指定行数后截断文字，并在末尾加上“……”。无论标题长短，都能让所有卡片保持整齐一致的高度。

***Prompt:*** *把卡片标题截断为最多 2 行，描述文字最多 3 行（line clamp）。*

## 均衡换行（Balanced text）

调整文字折行方式，让标题各行的长度大致相当，避免最后一行孤零零只剩下一个单词。在 CSS 中这叫 `text-wrap: balance`。

***Prompt:*** *给所有标题启用均衡换行（balanced text wrapping）。*

![Figure 19](./images/figure-19.jpg)

### 06. 交互状态（States）

加载中、空数据或出错时用户看到的画面。除非你点名要，否则 AI 经常直接跳过它们。

## 骨架屏（Skeleton）

在内容加载期间显示、与真实内容布局形状相匹配的灰色占位块。它能让等待显得没那么突兀，并防止真实内容出现时页面剧烈跳动。

***Prompt:*** *把加载转圈图标换成骨架屏（skeleton），形状与列表布局保持一致。*

## 空状态（Empty state）

还没有任何内容可展示时用户看到的界面，比如还没有任何发票的新账户。好的空状态会说明这里将来放什么，并给用户一个立刻开始的入口。

***Prompt:*** *为发票页设计一个空状态（empty state），包含简短标题、一句话说明和一个“创建发票”按钮。*

![Figure 20](./images/figure-20.jpg)

## 焦点环（Focus ring）

当用户通过键盘切换焦点时，标示当前选中元素的外轮廓线。它很容易被遗忘，但有些用户没有它根本没法使用你的产品。

***Prompt:*** *为每个按钮、链接和输入框添加清晰的焦点环（focus ring）：2px 宽，使用品牌色，外偏移间距 2px。*

## 行内校验（Inline validation）

在用户填写表单的同时进行校验，把错误提示直接显示在对应字段旁边，而不是等最后提交时抛出一长串错误列表。

***Prompt:*** *给表单加上行内校验（inline validation）：离开每个输入框时立刻校验，把报错直接显示在它正下方。*

![Figure 21](./images/figure-21.jpg)

## 渐进式披露（Progressive disclosure）

只展示用户当下真正需要的内容，把其余选项先藏起来，等到需要时再展开。当页面或表单显得臃肿压人时尤其有效。

***Prompt:*** *在这个表单里使用渐进式披露（progressive disclosure）：只显示必填字段，把其余字段收进“高级选项”里。*

## 乐观更新界面（Optimistic UI）

在用户操作后不等服务器确认，界面就立刻更新。例如点击点赞后爱心马上变红；如果请求最终失败，再自动回滚复原。

***Prompt:*** *把点赞按钮做成乐观更新（optimistic UI）：立即点亮爱心并增加计数，如果请求失败再撤销。*

![Figure 22](./images/figure-22.jpg)

### 07. 动效（Motion）

如果不知道准确的术语，动效可能是最难描述的东西——“让它丝滑一点（make it smooth）”几乎可以指代任何效果。

## 缓出（Ease-out）

起步快、末尾慢慢减速停下的运动曲线。它感觉利落又自然，是屏幕上一切“出现”动作的好默认选择。

***Prompt:*** *让下拉菜单在 200ms 内以缓出（ease-out）曲线打开，不要回弹。*

## 弹簧动效（Spring）

模拟真实弹簧物理特性的动画，在落定前可能会略微冲过目标再收回来。非常适合拖拽元素、开关切换和交互式组件。

***Prompt:*** *给开关切换使用弹簧动效（spring animation），回弹幅度非常轻微。*

***参考资源：*** *如需更多动效曲线参考，可以查看 [https://www.easing.dev/](https://www.easing.dev/)（非赞助推广 :)）*

![Figure 23](./images/figure-23.jpg)

## 滚动显现（Scroll reveal）

当你向下滚动到某个区块时，元素才逐渐显现出来，通常伴随轻微的淡入与上移。

***Prompt:*** *给每个区块加上滚动显现（scroll reveal）：淡入并向上移动 16px，仅触发一次。为开启了减弱动态效果（prefers-reduced-motion）的用户关闭它。*

## 错落入场（Stagger）

一组元素依次一个接一个地出现，彼此之间带着极短的时间延迟，而不是一股脑儿同时冒出来。

***Prompt:*** *让卡片出现时做错落入场（stagger），每张卡片之间间隔 50ms。*

![Figure 24](./images/figure-24.jpg)

## 跑马灯（Marquee）

一行持续横向循环滚动的内容，你大概在落地页的客户 Logo 墙或用户评价栏里经常见到。

***Prompt:*** *把 Logo 排做成慢速跑马灯（marquee），两侧加上边缘渐隐，鼠标悬停时暂停。*

## 视差滚动（Parallax）

滚动页面时不同图层以不同速度移动，从而营造出景深感。它很容易做过头，所以通常点到为止最好。

***Prompt:*** *给首屏加上克制的视差效果（parallax），让背景比文字移动得更慢。*

![Figure 25](./images/figure-25.jpg)

## 交叉淡入淡出（Crossfade）

一个元素淡出的同时，另一个元素在同一个位置淡入。

***Prompt:*** *切换标签页时，用 150ms 的交叉淡入淡出（crossfade）切换内容，不要左右滑动。*

## 共享元素过渡（Shared element transition）

让一个元素在切换页面时保持自身身份并平滑形变的动画。比如项目网格里的一张缩略图，点开该项目后直接长大成顶部的头图。

***Prompt:*** *打开项目详情时，使用共享元素过渡（shared element transition），让缩略图平滑放大为头图。*

![Figure 26](./images/figure-26.jpg)

## 把它们组合起来

一旦把其中几个词组合使用，威力会大得多。一个好用的描述顺序是：**布局 → 组件 → 外观质感 → 状态 → 动效**。

举个例子，下面是一段完整的定价页 Prompt：

***Prompt:*** *在一个居中容器里构建定价页，最大宽度 1200px。加一个分段控件（segmented control）用于切换按月/按年付费。用三张带发丝线边框（hairline borders）的卡片，给推荐档加一个徽章（badge）。不要眉标（no eyebrows）。价格加载时显示骨架屏（skeleton），切换计费周期时使用交叉淡入淡出（crossfade）。*

另外，如果你碰到某个叫不出名字的效果，直接截张图问 AI：“What is this pattern called?（这个设计模式叫什么？）”，然后在下一条 Prompt 里直接用这个词就行。

### 速查表（Cheatsheet）

- **布局（Layout）：** bento grid、masonry、full-bleed、container、split layout、zigzag layout、sticky header、floating nav
- **组件（Components）：** breadcrumbs、stepper、tabs、segmented control、command palette、combobox、chip、badge、kebab menu、split button
- **浮层（Overlays）：** drawer、bottom sheet、popover、tooltip、toast、banner
- **表面质感（Surfaces）：** scrim、backdrop blur、mesh gradient、grain、hairline、elevation、dot grid、edge fade
- **文案排版（Text）：** eyebrow、subhead、line clamp、balanced text
- **交互状态（States）：** skeleton、empty state、focus ring、inline validation、progressive disclosure、optimistic UI
- **动效（Motion）：** ease-out、spring、scroll reveal、stagger、marquee、parallax、crossfade、shared element transition

![Figure 27](./images/figure-27.jpg)

---

## 第三部分：评论区总结内容

### 1. 元信息与采样说明

- **原帖链接**：https://x.com/isaacdsign/status/2136887219574939948
- **原作者**：Isaac（`@isaacdsign`）
- **采样视图与数量**：`relevance(18) + recency(0)`（评论数 `< 20`，自动跳过 recency 视图），原始去重总计 **18 条**（未触达 100 条上限）
- **时间跨度（UTC）**：`2026-12-25T23:09:40.000Z` → `2026-12-27T07:10:42.000Z`

> **数据降噪说明**：脚本预分类统计为作者回复 0 条、实质讨论 16 条、简短互动 1 条、Bot 指令 1 条、疑似广告 0 条。经人工复核，实质讨论中有 **4 条**（`@mernit` 的 `beam.cloud` 推广贴、`@trq212` 1.5 万赞独立热帖、`@Layton_Gott` 3,836 赞 Bloodshot 贴、`@mynameisyahia` 9,209 赞自研浏览器贴，部分发帖时间甚至早于本文发布时间）系 X 页面底部推荐流/“更多探索”混入，已剔除不计入本文真实讨论；有效真实互动共 **14 条**（真实读者实质讨论 12 条 + 简短致谢 1 条 + Bot 指令 1 条）。

### 2. 总体概览与情绪分布

```mermaid
flowchart LR
    Total["原始采样 18 条"] --> Human["真实读者讨论<br/>12 条 (66.7%)"]
    Total --> Short["简短致谢<br/>1 条 (5.6%)"]
    Total --> Bot["AI Bot 指令<br/>1 条 (5.6%)"]
    Total --> Noise["已剔除推荐流混入<br/>4 条 (22.2%)"]
```

- **精确分类统计**：
  - 原作者回复：0 条
  - 实质人类讨论（复核后有效）：12 条（原始预分类 16 条，已剔除 4 条无关推荐流混入）
  - 简短赞叹 / 致谢：1 条
  - AI Bot / 工具召唤指令：1 条（`@bot`: 1）
  - 已剔除疑似广告 / 无关推荐流：4 条

**一句话核心结论**：读者普遍被 `"make it pop"` 的模糊痛点精准戳中，高度评价这份设计术语清单实用性极高，同时补充了两条更高阶的 AI 前端提示词心法——**“精确术语 + 真实应用截图”双管齐下**，以及**真正困难的是想清楚页面到底需要哪一个词**。

### 3. 原作者官方补充

采样窗口内原作者 `@isaacdsign` 尚未在评论区进行回复。

### 4. 核心讨论主题归类

1. **对 `"make it pop"` 式模糊提示词的集体自嘲与共鸣**
   - `@zmylwvi` 与 `@anupsth23` 直言 `"make it pop"` 就是自己平时的全部词库，立刻收藏（[@zmylwvi](https://x.com/zmylwvi/status/2137083735552254372)、[@anupsth23](https://x.com/anupsth23/status/2137005797230211217)）。
   - `@a_lungeanu` 感叹“终于有除了 `make it pop` 之外的词了”（[@a_lungeanu](https://x.com/a_lungeanu/status/2136912740023480528)）；`@0xmaxxing` 调侃“试过‘别犯错’也试过‘加倍 swarm’，是时候试试真正的设计术语了”（[@0xmaxxing](https://x.com/0xmaxxing/status/2136938794205192282)）。

2. **进阶补充：“术语定语义，截图定感觉”**
   - `@Saurabhsblogs` 提出实用组合技：光说术语还不够，最好同时丢给 AI 一张真实应用的截图——**术语告诉它“你要什么”，截图展示给它“长什么样”**（[@Saurabhsblogs](https://x.com/Saurabhsblogs/status/2136951559682695443)）。

3. **深度反思：难的不是词，而是做设计决策**
   - `@_Harqheem` 一针见血指出：“记住词从来不是最难的，知道页面真正需要哪一个词才是；说 `make it pop`，本质上只是你还没做好决定”（[@_Harqheem](https://x.com/_Harqheem/status/2136903556162564307)）。
   - `@smmd999a` 补充：“没有所谓的死记硬背，只有真正理解”（[@smmd999a](https://x.com/smmd999a/status/2136903437342192008)）。

4. **具体术语收获与极高收藏评价**
   - `@turntupjason` 表示以前只会手动加换行符，看完才知道有 `balanced text`（`text-wrap: balance`）这个神词（[@turntupjason](https://x.com/turntupjason/status/2136931731286462543)）。
   - `@karimabaz` 盛赞这是 X 推出长文功能以来自己看过的第一篇真正有用的文章（[@karimabaz](https://x.com/karimabaz/status/2136973156464165346)）；`@mylegacymyers` 也表示非常有用（[@mylegacymyers](https://x.com/mylegacymyers/status/2136952756535513533)）。
   - `@deeplinkc` 甚至已经把全文整理成了一张信息图（[@deeplinkc](https://x.com/deeplinkc/status/2136997083169337804)）。

### 5. 实操建议 / 共识提炼

- **按“术语 + 参考截图”组合喂给 AI**：先用本文 7 大类术语消除歧义，再附带一张你喜欢的真实界面截图，显著收敛 AI 的自由发挥空间。
- **先想清楚要解决什么问题，再挑术语**：不要为了炫技把 `bento grid`、`mesh gradient`、`parallax` 全塞进同一页，如 `@_Harqheem` 所提醒，真正克制的做法是先做设计判断，再精准下词。
- **遇到叫不出名字的效果就反向请教 AI**：结合正文建议，直接截图问 AI “What is this pattern called?”，持续扩充自己的个人设计词库。
