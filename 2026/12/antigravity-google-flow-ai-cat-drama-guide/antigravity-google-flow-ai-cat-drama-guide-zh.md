# 保姆级教程：用 Antigravity + Google Flow 制作爆款 AI 猫咪短剧（Skill 已开源）（概要总结 · 原文归档 · 评论洞察）

> **原稿语言**：中文（跳过翻译，完整收录原文）
> **作者**：Smartpig (@Smartpigai)
> **发布时间**：2026-12-24T06:53:15.000Z
> **原文链接**：https://x.com/Smartpigai/status/2136356303966753210
> **配套本地文件**：[原始抓稿](./antigravity-google-flow-ai-cat-drama-guide.md) ｜ [独立评论区报告](./comments-summary.md)

![Cover](./images/cover.jpg)

---

## 第一部分：整篇文章概要总结

### 1.1 一句话定位

作者开源了面向 Google Antigravity 的 MIT 协议导演 Skill **Cat Story Director**（`ht426/cat-story-director`），零额外 API Key、零 `pip install`，用「Antigravity 内置生图 + Google Flow（Veo 3.1 - Lite）+ 零依赖 Python/FFmpeg 脚本」，10 分钟将一句话创意变为带原生音效、配乐与双语字幕的 42~50 秒爆款 AI 猫咪短剧。

### 1.2 核心观点

- **AI 拟人猫咪短剧是天然跨语言「一鱼五吃」赛道**：强情绪钩子带来高完播，烧录中英双语字幕后可同时分发 YouTube Shorts、TikTok、Instagram Reels、抖音与微信视频号，且无真人出镜与翻车成本。
- **普通人卡壳的 4 大死穴都能工程化解决**：角色变脸与恐怖五指猫爪（靠定妆照 + `immutable_traits` 锁死）、提示词地狱（靠 Skill 自动编剧分镜）、音画割裂与堆 API Key（靠 Veo 原生音画 + `STRICTLY NO background music` + 独立 60s BGM）、后期返工崩溃（靠单镜状态机与 `--only-subtitles` 0 点数秒改字幕）。
- **三维解耦架构胜过写死提示词**：通过 `styles/`、`stories/`、`narratives/` 三个动态注册库自由混搭，V0.3 已支持 3×3×3 = **27 种组合**，并坚持「先跑通真片再点亮模块」。
- **成本极低且可控**：一条 7~8 镜的完整成片仅耗 **35~40 个 Google Flow 点数**（Veo 3.1 - Lite 720p 每镜 5 点数），并内置 3 道导演确认关卡避免盲目烧额度。

### 1.3 方法论（三维模块 + 5 步工业化流水线）

```mermaid
flowchart LR
  Idea["一句话创意"] --> G1["第1关: 立项规格/画幅/字幕"]
  G1 --> G2["第2关: 5幕剧本与角色圣经"]
  G2 --> G3["第3关: 分镜表与storyboard.html"]
  G3 --> Img["Nano Banana 定妆图 + 起始帧"]
  Img --> Flow["Google Flow Veo 3.1 Lite (5点/镜)"]
  Flow --> Exp["export_project.py 三轨混音+双语字幕"]
```

| 阶段 | 核心工具/产物 | 关键工程约束 |
| :--- | :--- | :--- |
| 安装 | `git clone` 或 `npx skills add` | Python ≥ 3.10 标准库 + FFmpeg，0 第三方依赖 |
| 策划（3 道确认关） | `character_bible.json`、`storyboard.json` | 人工拍板后再调用生图和视频额度 |
| 锁脸生图 | Nano Banana + `quality-rules.md` | 先出定妆照，再强制挂载参考图生成每镜起始帧 |
| 视频与音乐 | Google Flow + Lyria/Suno + 可选 BYO 配音 | `Frames → Start`、x1 输出、`STRICTLY NO background music` |
| 合成导出 | `export_project.py` | 自动 EBU R128 响度平衡、对白窗口 BGM 压低 0.55×、双语硬字幕与纯净母带 |

**3 条官方实测标杆案例**：`A1+S1+N1` 催泪家庭反转（50.2s / 40 点）、`A2+S2+N2` 黏土厨神泡面喜剧（42.1s / 35 点 / 英文旁白 7/7 首遍无吞字）、`A3+S3+N3` 16:9 24fps 手绘职场反内卷（42.1s / 35 点 / 1 镜 1 人正反打）。

### 1.4 关键启示与实操避坑

- **英文精炼短句远稳于密集中文旁白**：Veo 3.1 - Lite 6 秒片段里 8~10 个英文词（0.3s–4.2s）几乎 100% 精准；中文配音建议用 BYO 外部配音插件（ElevenLabs/CosyVoice/Fish Speech 等）走三轨混音。
- **死锁禁止模型自带配乐**：每条视频提示词必加 `STRICTLY NO background music`，避免逐镜音乐打架，后期统一铺一首 60 秒纯器乐 BGM 质感骤升。
- **先用 `--only-subtitles` 做轻量迭代**：错别字、字号与暖金样式调整全部基于纯净母带秒级重烧，零 Flow 点数成本。
- **AI 短视频的胜负手已转向「可复制生产线」**：从抽卡思维转向模板化、可断点续作、低成本批量的工业工作流。

---

## 第二部分：文章完整原文

# 保姆级教程：用 Antigravity + Google Flow 制作爆款 AI 猫咪短剧（Skill 已开源）

今天这篇保姆级教程，手把手带你用 **Google Antigravity + Google Flow**，把你脑海里的一句话创意，直接变成一条带原生音效、配乐、中英双语电影字幕的完整 AI 猫咪短剧。

**全文干货极密，强烈建议先点赞 + 收藏（Bookmark），照着做 10 分钟就能出你的第一条成片！**

**先说结论**：如果你最近刷 YouTube Shorts、TikTok、抖音或微信视频号，一定刷到过那种让人停不下来的「AI 拟人猫咪爆款短剧」

**零真人出镜、完播率拉满、天然全球无国界。**

为了把这套爆款生产线彻底自动化，我做了一个面向 **Google Antigravity** 的开源导演 Skill——**Cat Story Director（directing-cat-stories）**，现已按 MIT 协议完全开源：

**GitHub 开源地址**：[https://github.com/ht426/cat-story-director](https://github.com/ht426/cat-story-director)

## 一、为什么 AI 猫咪短剧是当下最香的“印钞级”内容赛道？

打开 YouTube Shorts 或抖音，你很快会发现一个反常识的现象：

很多粉丝从 0 起步的新号，既不露脸、也不需要写几万字长稿，单靠 **40~60 秒的 AI 猫咪剧情短片**，动辄跑出几十万甚至数百万播放。

为什么偏偏是「AI 猫咪短剧」能打穿全球流量池？原因就四个字：**一鱼五吃**。

1. **情绪钩子极强，完播率恐怖**：人类对毛茸茸的小动物天生缺乏抵抗力。把“苦情反转”“一本正经搞笑”“职场反内卷”套在拟人猫咪身上，前 3 秒留存率天然比真人剧情高出一大截。
2. **零语言国界，全球多平台变现**：同一条 45~60 秒短剧，烧录上**中英双语字幕**，一套素材同时分发 **YouTube Shorts**（吃海外高 RPM 广告分成）、**TikTok**（Creator Rewards Program）、**Instagram Reels**、**抖音**（中视频/星图/橱窗）和 **微信视频号**（创作者分成计划）。
3. **无真人成本，极易矩阵化量产**：不用租场地、不用请演员、不怕塌房，一个人就是一家全天候运转的微型动画工作室。

![Figure 1](./images/figure-01.jpg)
*Smartpig
@Smartpigai
·
12月24日
最近刷 YouTube Shorts 发现一个很离谱的流量密码：

AI 拟人猫咪反转短剧。

猫妈独自带娃、猫爸离家回归、穷猫逆袭……30 到 60 秒强情绪反转，靠画面和表情讲故事，天然跨语言，随便一条都是几百万播放，头部系列甚至破亿。
1
2*

但为什么 90% 的普通人试了两天就劝退？

看别人发一条赚流量，轮到自己上手做 AI 短剧，马上就会掉进 **4 个致命深坑**：

- **死穴 1 · 角色疯狂变脸 + 恐怖“五指猫爪”**：第 1 镜是橘猫，第 3 镜变成三花，第 5 镜猫爪直接长出 5 根人类手指，恐怖谷效应瞬间劝退观众。
- **死穴 2 · 提示词写到凌晨怀疑人生**：一条 60 秒短剧至少 7~10 个镜头，每个镜头都要手动对齐画幅、机位、光影、动作、音效和前后连续性，根本没法规模化。
- **死穴 3 · 音画割裂，还得买一堆 API Key**：生成的无声视频像 PPT；直接让视频模型自己出声，每段镜头又自带风格打架的乱配乐；想接外部配音和剪辑，又要到处注册付费 API。
- **死穴 4 · 后期返工地狱**：好不容易剪完导出，发现第 4 镜字幕有个错别字，或者第 5 镜动作穿帮，进剪辑软件重调时间线直接崩溃。

**既然手搓这么痛苦，为什么不直接把整套导演工作流封装成一个开源 Skill？**

## 二、开源神器登场：Cat Story Director 到底强在哪里？

**Cat Story Director**（directing-cat-stories）的核心理念只有一句话：

> **One Idea. One Skill. A Complete Cat Story.**

你只需要把一个主题或故事灵感发给 **Google Antigravity**，它就会自动扮演你的**制片人 + 编剧 + 美术指导 + 分镜师 + 剪辑师**：

- **零额外 API Key · 零 pip install**：直接使用 Antigravity 内置生图（Nano Banana）+ 你现有的 Google Flow 账号额度 + 12 个零第三方依赖的 Python 3.10+ 标准库脚本与 FFmpeg。
- **极低实测成本**：一条 42~50 秒的高完播完整成片（7~8 个镜头），实测仅消耗 **35~40 个 Google Flow 点数**（Veo 3.1 - Lite 每镜 5 点数）。
- **V0.3 三维自由混搭（27 种玩法）**：视觉风格、故事题材、叙事声音完全解耦，支持 9:16 竖屏（1080×1920 @ 30 FPS）与 16:9 宽银幕电影（1920×1080 @ 24 FPS）。
- **先拍板再花点数**：内置 **3 道交互式导演确认关卡**，没得到你的同意绝不盲目生图或烧视频额度；支持断点续作、单镜头精准返工、--only-subtitles 0 点数秒改字幕。

![Figure 2](./images/figure-02.jpg)

**为什么它的架构能玩出海量爆款组合（并且持续更新）？**

传统提示词模板最大的问题是“写死”——换个画风就得推倒重写。而 Cat Story Director 在架构上把创作彻底拆成了 **3 个完全独立的扩展库**（通过各自的 registry.json 动态加载）：

维度
	
当前已实现模块（V0.3）
	
各自控制什么？


视觉风格库 (styles/)
	
A1 超写实拟人猫咪 / A2 手工定格黏土动画 / A3 治愈系手绘绘本
	
角色解剖比例、材质质感、镜头语言、视觉质检


故事题材库 (stories/)
	
S1 家庭情感反转 / S2 搞笑日常 / S3 职场逆袭故事
	
5 幕情绪弧光、前 3 秒钩子、冲突升级与反转


叙事声音库 (narratives/)
	
N1 弱对白视觉叙事 / N2 英文旁白解说（支持 BYO 配音） / N3 多角色英文对白（支持 BYO 多声线）
	
声音设计、台词节奏、字幕规范与剪辑韵律

这三个维度可以像乐高一样**任意交叉混搭**，而且后续每新增一个画风、题材或叙事模块，组合数都会成倍增长（持续更新中）：

- 想拍 **手工黏土版职场反内卷对白剧**？选 A2 + S3 + N3；
- 想拍 **吉卜力水彩风催泪家庭出海剧**？选 A3 + S1 + N1；
- 想拍 **超写实橘猫一本正经搞笑纪录片**？选 A1 + S2 + N2！

## 三、不画饼！直接看 3 条全链路实测成片（附真实数据与剧本拆解）

这个开源项目坚持一条铁律：**每上线一个新模块，必须先真刀真枪跑通一条完整成片，再把卡片点亮。** 下面 3 个案例的完整剧本、character_bible.json 和 storyboard.json 全部开源在仓库的 examples/ 目录下，你可以直接复现！

**案例一（催泪反转 · 流量基本盘）：《猫爸爸离开妻儿，多年后却重新找上门》**

- **模块组合**：A1 超写实拟人猫咪 + S1 家庭情感反转 + N1 弱对白视觉叙事
- **复现目录**：examples/he-left-his-family/
- **实测成片数据**：**成品规格**：50.2 秒，9:16 竖屏 1080×1920 @ 30 FPS**生图资产**：Nano Banana 生成 **4 张锁定角色定妆照** + **8 张竖屏分镜起始帧**
- **视频成本**：Google Flow Veo 3.1 - Lite（720p · x1）生成 8 条 48kHz 原生音视频（7×6s + 高潮 8s），**累计仅消耗 40 Flow 点数**
- **电影配乐**：Google Lyria 60.2s 纯器乐，经 compose_video.py 自动响度平衡、淡入淡出、对白窗口自动压低 0.55×（实测 -21.9 dB 均值 / -0.5 dB 峰值无破音）

**为什么这条片子能把人看哭？看它的两大神级设计：**

1. **道具伏笔闭环**：一块裂纹黄铜边木质旧手表在 shot_01 雨夜留下 → shot_03 被猫妈珍藏在深夜灯下的架子上 → shot_07 16 年后由长大成人的猫儿子修好、重新走动后还给淋雨的猫爸。
2. **跨越 16 年的角色一致性锁**：为了确保 6 岁小猫长成 22 岁面馆老板后观众一眼认出是同一只猫，Skill 在 character_bible.json 里用 immutable_traits 把“左耳尖 V 形小缺口 + 白色三角胸毛 + 真实毛茸茸猫爪（严禁人类手指）”直接焊死：

```
"immutable_traits": [
  "Exact small V-notch on left ear tip inherited from CHAR_SON_CHILD",
  "Exact bright white triangle chest patch and hazel-amber eyes",
  "Authentic furry cat paws (no human fingers)",
  "Charcoal canvas shop apron over warm oatmeal sweater"
]
```

![Figure 3](./images/figure-03.jpg)
*Smartpig
@Smartpigai
·
12月24日
看完我也心痒，想照着做一条。

我直接写了个开源的「AI 猫咪短剧导演 Skill」，把编剧、锁脸、分镜、配乐、剪辑全打包进去了。

先看它用一句话跑出来的第一条 50 秒正片——超写实电影画风 + 家庭亲情反转 + 弱对白视觉叙事：《猫爸爸离开妻儿，多年后却重新找上门》👇
引用
Smartpig
@Smartpigai
·
12月24日
最近刷 YouTube Shorts 发现一个很离谱的流量密码：

AI 拟人猫咪反转短剧。

猫妈独自带娃、猫爸离家回归、穷猫逆袭……30 到 60 秒强情绪反转，靠画面和表情讲故事，天然跨语言，随便一条都是几百万播放，头部系列甚至破亿。
2
1
1*

**案例二（反差搞笑 · 高完播神器）：《米其林大厨的第一碗泡面》**

- **模块组合**：A2 手工定格黏土动画 + S2 搞笑日常 + N2 英文反差旁白
- **复现目录**：examples/chef-orange-noodles/
- **实测成片数据**：**成品规格**：42.1 秒，9:16 竖屏 1080×1920 @ 30 FPS
- **黏土状态锁定**：Nano Banana 生成 **2 套锁定状态定妆照**（整洁厨神状态 vs 炸锅满脸烟灰 + 右耳挂一根弯曲黏土面条）+ **7 张微缩厨房定格帧**，严格锁定手工指纹泥塑质感与右耳奶油色缺口。
- **视频成本**：Google Flow Veo 3.1 - Lite（720p · 6s · x1）一次跑通全部 7 条英文旁白片段，**累计消耗 35 Flow 点数，7/7 首遍零报错，逐镜实听 100% 逐词贴合字幕！**
- **喜剧配乐**：Google Lyria 59.8s 轻快纯器乐（*The Copper Pot Shuffle*），自动旁白闪避混音（实测 -19.9 dB 均值 / -0.9 dB 峰值）。

**笑点核心在于“BBC 顶级美食纪录片式的一本正经反差”**： 画外音用深沉严肃的英式纪录片腔调赞叹：

> *"Tonight, a Michelin master tackles peak cuisine."*（今夜，米其林级厨神，决定挑战巅峰料理。）

画面里，肥嘟嘟的黏土橘猫闭眼潇洒“灵魂撒盐”，调料全撒在了灶台旋钮上；一记颠勺把面条直接甩上了吊灯；最后顶着一头烟灰，在一坨冒烟的焦黑碳块上庄严放上**一片鲜绿欧芹叶**，一脸骄傲地端向镜头！

![Figure 4](./images/figure-04.jpg)
*Smartpig
@Smartpigai
·
12月24日
做出这样的视频，你还怕自媒体赚不到钱吗？

编剧、锁脸、分镜、英文旁白、配乐、双语字幕、自动剪辑，全打包进开源的 Cat Story Director 里了（AI 猫咪短剧导演 Skill，刚更到 V0.2）——画风、题材、叙事三大模块自由混搭（已支持 8 种组合），还能接入自己的配音。

看它一句话跑出来的 42
显示更多
引用
Smartpig
@Smartpigai
·
12月24日
0:50
看完我也心痒，想照着做一条。

我直接写了个开源的「AI 猫咪短剧导演 Skill」，把编剧、锁脸、分镜、配乐、剪辑全打包进去了。

先看它用一句话跑出来的第一条 50 秒正片——超写实电影画风 + 家庭亲情反转 + 弱对白视觉叙事：《猫爸爸离开妻儿，多年后却重新找上门》👇  x.com/i/status/21359…
12
3
15*

**案例三（质感出海 · 16:9 电影宽银幕）：《六点准时下班的实习猫》**

**模块组合**：A3 治愈系手绘绘本 + S3 职场反内卷故事 + N3 多角色英文对白

**复现目录**：examples/logged-off-at-six/

**实测成片数据**：

- **成品规格**：42.1 秒，**16:9 电影宽银幕 1920×1080 @ 24 FPS**
- **三角色水彩档案 + 锁定专属声线**：Nano Banana 生成 3 张手绘水彩定妆图，并在 character_bible.json 中为每位角色绑定独立声线：  CHAR_INTERN_MISO（实习生小咪）：沉稳温柔、不疾不徐的年轻女声；CHAR_BOSS_PERCY（帕西总监）：傲慢急躁、沙哑低沉的英式男中音；CHAR_CLIENT_CLARA（克拉拉总裁）：干练权威的美式女高管声线。
- **视频成本**：7 条 16:9 6 秒对白片段，**累计消耗 35 Flow 点数**，通过 **「1 镜 1 人正反打」** 纪律，实现 3 位角色声线清晰分离、口型干净对齐，且全程保持纯正 2D 水彩质感零 3D 飘移！
- **配乐与转场**：Google Lyria 60.1s 治愈微爵士（*Notebook Sketches*）+ 跨夜 soft_dip 柔和黑场淡入淡出转场

![Figure 5](./images/figure-05.jpg)
*Smartpig
@Smartpigai
·
12月25日
这不是请动画团队做的，是一句话用 AI 跑出来的 16:9 手绘动画短片。

我开源的 Cat Story Director 刚更到 V0.3，把编剧、多角色锁脸、分声线英文对白、配乐、双语字幕和剪辑全打包进去了。

现在已经支持 3 种画风 × 3 种题材 × 3 种叙事 = 27 种组合，也可以接入自己的配音。

这条 42
显示更多
引用
Smartpig
@Smartpigai
·
12月24日
0:42
做出这样的视频，你还怕自媒体赚不到钱吗？

编剧、锁脸、分镜、英文旁白、配乐、双语字幕、自动剪辑，全打包进开源的 Cat Story Director 里了（AI 猫咪短剧导演 Skill，刚更到 V0.2）——画风、题材、叙事三大模块自由混搭（已支持 8 种组合），还能接入自己的配音。

看它一句话跑出来的 42  x.com/i/status/21360…
4
2
9*

## 四、保姆级 5 步实操教程：从零安装到导出你的第一条爆款成片

整条生产线的运转逻辑非常丝滑，先看一眼全局流程图：

![Figure 6](./images/figure-06.jpg)

准备工作（3 分钟配齐，真的 0 API Key、0 pip install）

你只需要准备 4 样东西：

1. **Google Antigravity**（自带内置 Nano Banana 生图能力）；
2. **Python >= 3.10**（全程只用标准库，**不需要 pip install 任何包**）；
3. **FFmpeg & FFprobe**（已加入系统 PATH，一行命令装完）：
   - **Windows**：`winget install Gyan.FFmpeg`
   - **macOS**：`brew install ffmpeg`
   - **Linux**：`sudo apt install ffmpeg`
4. 一个可访问 **Google Flow**（[https://flow.google.com/](https://flow.google.com/)）的账号（直接用你现有额度即可）。

注意：如果额度足够也可以直接让 AI 操控**Antigravity 中的内置浏览器完成这些！！！**

**Step 1：一键安装 Skill（两种方式任选）**

**方式一（推荐 · 直接克隆并用 Antigravity 打开）：**

```
git clone https://github.com/ht426/cat-story-director.git
```

直接用 **Google Antigravity** 打开克隆下来的文件夹，仓库根目录的 .agents/skills.json 会**自动发现并加载** skills/directing-cat-stories/SKILL.md，零配置开箱即用！（也可以把 skills/directing-cat-stories/ 复制到全局 ~/.gemini/config/skills/ 目录供所有项目调用。）

**方式二（支持** [**skills.sh**](https://skills.sh/) **生态的一行命令安装）：**

```
npx skills add ht426/cat-story-director --skill directing-cat-stories
```

**Step 2：丢给它一句话，走完「3 道导演确认关卡」**

打开 Antigravity 对话框，直接把下面任意一条开箱提示词（Starter Prompts）复制发给它，或者换成你自己的脑洞：

```
# 玩法 1：60 秒竖屏催泪家庭反转（最容易跑出高互动）
帮我制作一个猫妈妈独自抚养孩子、多年后迎来感人反转的 60 秒竖屏猫咪短剧。

# 玩法 2：手工黏土搞笑日常 + 英文一本正经反差旁白（完播率神器）
帮我用黏土动画风格（A2）拍一条 45 秒搞笑日常（S2）猫咪短剧，配英文纪录片反差旁白（N2）：一只自封米其林大厨的橘猫，像做顶级法餐一样一本正经煮泡面结果炸锅。

# 玩法 3：16:9 24 FPS 治愈水彩职场反内卷 + 多角色英文对白（出海质感天花板）
帮我用治愈系手绘绘本风格（A3）拍一条 16:9 横屏 24 FPS 的 42 秒职场故事（S3），配多角色英文对白（N3）：一只每天六点准时合电脑下班的实习猫，面对内卷总监的嘲讽从容反转。

# 玩法 4：断点续作 / 单镜头返工 / 0 成本改字幕
继续上次没完成的猫咪短剧项目 / 只重新生成第 5 个镜头保持角色不变 / 把字幕改成仅中文暖金样式重新导出。
```

发送后，Antigravity 不会闷头乱消耗你的生图和视频额度，而是先带你走完 **3 道交互式导演确认关卡**：

![Figure 7](./images/figure-07.jpg)

- **第 1 关（立项规格）**：快速确认风格/题材/叙事组合、9:16 或 16:9、24/30 FPS、目标秒数、字幕样式（cinema 经典白 / warm_gold 暖金 / compact 小号）和是否加全片 BGM（所有选项均有推荐默认值，新手直接回“按推荐走”即可）。
- **第 2 关（剧本与角色拍板）**：如果你给的是宽泛主题，它会给出 2~3 个不同反转方向让你挑；敲定后写出 5 幕剧本和 character_bible.json，确认满意再进下一关。
- **第 3 关（分镜与出片拍板）**：自动生成每镜秒数表和本地 storyboard.html，让你核对台词、转场风格（hard_cut 硬切 / soft_dip 柔和黑场）与封面方案后，再正式批量生图！

**Step 3：Nano Banana 锁定角色定妆 + 逐镜生图（彻底告别变脸！）**

第 3 关拍板后，Antigravity 会自动调用内置的 **Nano Banana** 严格按两步走：

1. **先画角色定妆参考图**（存入 projects/<项目名>/characters/<CHAR_ID>_ref.jpg），并自动视觉质检；
2. **强制挂载定妆照路径生成每一镜的起始帧**（存入 projects/<项目名>/frames/shot_XX.jpg），再逐帧对照对应风格的 quality-rules.md 验收。

之所以这套流程能彻底终结“角色变脸、音画割裂、后期返工”三大死穴，靠的就是底层的三大硬核工程机制：

![Figure 8](./images/figure-08.jpg)

生图全部验收通过后，脚本会自动刷新一份颜值极高的**离线本地分镜工作台** projects/<项目名>/storyboard.html——里面按镜头排好了所有参考图、起始帧预览和 **一键 Copy Video Prompt** 按钮。

Step 4：用 Google Flow 稳定生成原生音视频（+ 可选配乐 & 自由外接配音）

双击打开 projects/<项目名>/storyboard.html，同时在浏览器打开 [Google Flow](https://flow.google.com/)，直接照抄这套实测 **100% 稳定且最省点数** 的参数设置：

Google Flow 参数项
	
实测推荐设置
	
说明


模式 (Mode)
	
视频 (Video)
	
开启原生音视频生成


视频类型 (Type)
	
帧 (Frames) → 仅挂载 开始 (Start)
	
把 frames/shot_XX.jpg 作为首帧，最忠实还原分镜构图


画幅 (Aspect Ratio)
	
9:16 或 16:9
	
与立项规格保持一致


模型 (Model)
	
Veo 3.1 - Lite
	
支持 720p、4s/6s/8s、48kHz 立体声原生音效，仅 5 点数/镜


输出数量 (Outputs)
	
x1
	
最省点数，不满意再单镜微调

两个零门槛进阶加分项（强烈推荐！）

1. **加一首电影级全片纯器乐 BGM（0 额外 API Key）**： 打开 storyboard.html 顶部的 **配乐 BGM** 卡片，一键复制为你故事量身定制的 60 秒纯器乐 Prompt，丢进 **Gemini（制作音乐 → 纯音乐）** / Flow Music / Suno 生成 MP3，保存到 projects/<项目名>/audio/bgm.mp3 即可。剪辑脚本会自动完成 EBU R128 响度平衡、淡入淡出，并在**有人说话的镜头自动把配乐压低到 0.55×**！
2. **想要中文配音 / 定制明星声线？（开放 BYO 外接配音插件）**： 对于 N2（旁白）和 N3（多角色对白）项目，工作台会自动导出标准化清单 prompts/narration_manifest.json / prompts/dialogue_manifest.json。你可以用 **ElevenLabs、Edge-TTS、CosyVoice、Fish Speech、Gemini TTS 甚至自己真人分角色录制**，把整条 audio/narration.mp3 或逐镜 audio/vo_shot_01.wav 丢进 audio/ 文件夹，导出时自动完成「人声 + 衰减后的 Flow 环境音效 + 自动闪避 BGM」**电影级三轨混音**！

**Step 5：一条命令一键剪辑、混音、烧录双语字幕并质检！**

所有视频片段存进 clips/ 后，直接告诉 Antigravity **“素材已放好，帮我验收并合成成片”**，或者自己终端敲一行命令：

```
# 1. 一键完整导出（剪辑 + 响度平衡 + BGM/配音三轨混音 + 双语字幕 + 封面 + 5关质检）
python skills/directing-cat-stories/scripts/export_project.py projects/<项目名>

# 2. 如果接入了自己的外部配音轨，覆盖 Flow 原有人声（0 Flow 点数）
python skills/directing-cat-stories/scripts/export_project.py projects/<项目名> --narration audio/narration.mp3 --mute-clip-audio

# 3. 导出后想改错别字、调字号或换暖金字幕样式？基于纯净母带秒级重烧（0 Flow 点数！）
python skills/directing-cat-stories/scripts/export_project.py projects/<项目名> --only-subtitles
```

喝口水的工夫，FFmpeg 流水线就会把一套可直接发布的“全平台交付全家桶”整整齐齐码在 projects/<项目名>/output/ 里：

- final_bilingual.mp4 —— 带烧录中英双语电影字幕的最终成品（直接发全平台）；
- final_clean.mp4 —— 无字幕纯净母带（方便二次剪辑、做纯中文/纯英文版本）；
- subtitles/*.srt & *.ass —— 独立中/英/双语时间轴字幕文件；
- cover.png —— 自动抽帧或 Nano Banana 精绘的高点击封面；
- publishing.md —— 自动写好的中英双语标题、简介、热门标签和制作质检报告！

## 五、实测踩坑避雷指南（血泪省钱经验，帮你省下上千点数！）

为了把 3 条不同画风的短剧全部真刀真枪跑通，我在开发和测试中踩了不少真坑，已经全部沉淀进了这个 Skill 的规则里，分享给你最值钱的 **5 条实战经验**：

1. **为什么 N2/N3 默认用英文旁白与对白？** 实测 Veo 3.1 - Lite 的 6 秒片段里，**8~10 个词的精炼英文**（落在 0.3s–4.2s 窗口内）能做到 **7/7 首遍逐词精准不吞字**；而密集的中文旁白容易出现吞音、误读和尾字截断。如果你主攻国内抖音想配地道中文，强烈推荐直接用内置的 voiceover_track 外部配音插件，Flow 只负责出画面和环境音效，三轨混音效果直接拉满！
2. **每条视频提示词必须死锁 STRICTLY NO background music** 如果不加这句死命令，Veo 很容易给第 1 镜配钢琴、第 2 镜配摇滚、第 3 镜配悬疑弦乐，拼在一起瞬间出戏。正确姿势是让 Flow 只出干净的物理环境音效和人声，后期用一整首 60 秒纯器乐 BGM 贯通全片，电影感立刻提升十个档次。
3. **善用断点续作、单镜返工与 --only-subtitles** 每一镜在 storyboard.json 里都有独立状态机，已经 approved 的镜头永不重跑；后期改字幕文案或把经典白字幕换成暖金样式，直接跑 --only-subtitles，**0 Flow 点数、5 秒出新片**。

## 六、写在最后 & 开源共建

AI 短视频的红利窗口，早就从“谁会抽卡”进化到了 **“谁有一套可复制、低成本、高一致性的工业化生产线”**。

**Cat Story Director** 现在已经完整开源（MIT 协议），零门槛免费用：

- **GitHub 仓库**：[https://github.com/ht426/cat-story-director](https://github.com/ht426/cat-story-director)
- 如果这篇教程帮到了你，欢迎去 GitHub 点一颗免费的小星星 **Star ⭐** 支持一下，或者直接 **Fork + 提 PR**，一起在 V0.4+ 扩展更多新画风（比如皮克斯 3D、赛博朋克、中国水墨）和新爆款题材！

**最后留个互动问题：** 这么多持续更新的画风 × 题材 × 叙事自由组合里，你最想先拿哪一组拍你的第一条爆款 AI 猫咪短剧？（比如「A2 定格黏土 + S3 职场吐槽 + N3 多角色对白」？）

**把你的脑洞写在评论区，顺手点赞 + 转发 + 收藏，我挑几个最有趣的点子做成下个版本的官方内置 Demo！**

---

## 第三部分：评论区总结内容

### 一、元信息与采样说明

- **原帖链接**：https://x.com/Smartpigai/status/2136356303966753210
- **原作者**：Smartpig（`@Smartpigai`）
- **采样视图**：`relevance(49) + recency(51)`
- **去重条数**：51 条（未触达 100 条上限）
- **时间跨度（UTC）**：`2026-12-25T07:21:31.000Z` → `2026-12-26T04:22:16.000Z`

### 二、总体概览与情绪分布

**精确分类统计（51 条）**：原作者回复 19 条 ｜ 实质人类讨论 16 条 ｜ 简短互动/打卡 16 条 ｜ AI Bot 召唤 0 条 ｜ 疑似引流广告 0 条。

```mermaid
flowchart LR
  Total["有效去重 (51条)"] --> Author["原作者回复 (19条)"]
  Total --> Human["实质人类讨论 (16条)"]
  Total --> Short["简短互动 (16条)"]
```

- **一句话核心结论**：读者对 MIT 开源且高度工程化的 Cat Story Director 反响热烈，讨论集中在**角色一致性解决**、**非猫动物扩展**、**Flow 对话/字幕表现与自动化能力**，以及**宠物赛道变现热度与起号流量差异**；已有读者当场晒图交作业。

### 三、原作者官方补充

- **后续路线与拓展性**：`@Smartpigai` 明确表示后续会持续更新新画风和模块（[原评 1](https://x.com/Smartpigai/status/2136368142557516149)、[原评 2](https://x.com/Smartpigai/status/2136388483908505937)）；针对动物扩展问题，回复称「可以拓展噢，改下提示词就行」（[原评](https://x.com/Smartpigai/status/2136363134554419403)）。
- **关于为何选拟人猫而非真人**：作者指出真人 AI 短剧「比较容易出戏」（[原评](https://x.com/Smartpigai/status/2136411636554510688)），且无需露脸（[原评](https://x.com/Smartpigai/status/2136362887761543602)）。
- **关于对话/旁白 vs 纯画面**：针对读者认为 Flow 对话效果一般，作者回应对话或旁白其实也都可用，并建议尝试不同画风、题材和叙事方式的组合（[原评 1](https://x.com/Smartpigai/status/2136391146784137670)、[原评 2](https://x.com/Smartpigai/status/2136388078055088570)）。

### 四、核心讨论主题归类

1. **角色一致性与跨工具实测对比**
   - `@Cqing999` 称赞「角色一致性这事终于有人认真搞了」（[原评](https://x.com/Cqing999/status/2136364438009823368)）；`@CharlesAITest` 分享用 Muse 一次生成 30 秒三镜头的实测经验，表示角色一致性比预期稳，但新号冷启动浏览量仍低（[原评](https://x.com/CharlesAITest/status/2136482793852981383)）。
   - `@haopei3` 晒图吐槽生成效果「猫咪大厨咋有点像大老虎了」（[原评](https://x.com/haopei3/status/2136362856308473944)），直观反映了模型对体型与物种特征仍可能漂移。
2. **叙事形态与 Flow 对话表现**
   - `@Mk_Flow` 当场晒图交作业（[原评](https://x.com/Mk_Flow/status/2136387000462868602)），同时反馈「flow 对话不好，应该做只要画面就能共鸣的」（[原评](https://x.com/Mk_Flow/status/2136389249977159966)）；`@Ethan__Fang` 关心字幕同步难度（[原评](https://x.com/Ethan__Fang/status/2136370816619340261)）。
3. **开源许可、组合玩法与二次扩展**
   - `@lsls55600` 关注 MIT 协议准备当晚 clone 实跑（[原评](https://x.com/lsls55600/status/2136362887295979930)）；`@lucas_builde` 点名先试「A2 + S3 + N3 黏土猫准时下班」（[原评](https://x.com/lucas_builde/status/2136367173665013805)）；`@Anewczs` 询问是否支持扩展其他动物（[原评](https://x.com/Anewczs/status/2136362515550568701)）。
4. **自动化程度与环境可用性门槛**
   - `@kakawwye` 追问能否直接让 Antigravity 全自动跑完（[原评](https://x.com/kakawwye/status/2136538550552367319)）；`@zw2867759575009` 反馈「反重力用不了」（[原评](https://x.com/zw2867759575009/status/2136363148185911639)），显示部分用户受限于区域/账号访问环境。
5. **赛道热度与商业化预期**
   - `@haozihan001`、`@W_Koiii`、`@Kevinmengtksg`、`@DarkMiracle_X` 等均提到宠物赛道流量旺、已有创作者做到数十万体量，并表示教程 SOP 完整可直接上手。

### 五、实操建议 / 共识提炼

- **新号起步优先做弱对白视觉反转（N1）**：结合评论区实测反馈，纯画面共鸣跨语言且最稳定，若担心 Flow 对话质感或体型漂移，可先从 N1 跑通再进阶 N2/N3。
- **做好物种/花纹强约束与单镜抽查**：避免猫变「老虎」等夸张漂移，严格依赖定妆照与逐镜视觉质检。
- **警惕「有成片 ≠ 有流量」**：技术门槛已被开源 Skill 大幅拉平，冷启动仍需关注前 3 秒钩子、选题差异化与多平台持续分发。
