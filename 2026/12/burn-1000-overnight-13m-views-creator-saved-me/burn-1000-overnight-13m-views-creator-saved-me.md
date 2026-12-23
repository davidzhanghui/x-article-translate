# [译] 一晚烧掉$1000后，1300万播放大神救了我

- **Author:** 蛋黄堡 (@Hamburgerai)
- **Published:** 2026-12-23T04:22:53.000Z
- **Source:** https://x.com/Hamburgerai/status/2135591954138411440

![Cover](./images/cover.jpg)

---
原文作者：PJ Ace（[@PJaccetturo](https://x.com/@PJaccetturo)）｜[查看原文](https://x.com/PJaccetturo/status/2133321658165539088)

这周 X 直接炸开了锅。

[@xikhar](https://x.com/xikhar/status/2131710174582960467) 只花了 12 小时就用 AI 搭出一座游戏城市，演示视频一路狂飙，拿下了超过 **1300 万播放**。

如果说这周的 X 教会了我一件事，那就是：做出这种级别的游戏简单到离谱，花个 20 美元、敲一段提示词就能搞定。

于是，那天晚上换好睡衣、钻进被窝后，我给 Astra（注：主打自动开发游戏的 AI Agent）录了一段长达 20 分钟的语音，活脱脱像顶流主播 xQc 一样语无伦次。

我把想让它通宵造出来的神作一股脑全倒给了它。

整段语音里基本全是胡言乱语：《刺客信条》《宝可梦》、“别犯任何错”、“直接上蜂群给我猛干”。

我心想，既然 xQc 这套能跑通，换我也肯定行。

脑子一热，我顺手给 Astra 开了信用卡自动续费，然后美滋滋地闭眼睡觉，做梦都以为明早醒来就能喜提下一部年度 3A 大作。

结果，我错得离谱。

我一晚上白白烧掉了 **1000 美元**的 Astra 额度——因为我和 Astra 一样，压根他妈的不知道怎么做游戏。

![Figure 1](./images/figure-01.jpg)

跟家里人宣布今年圣诞节取消之后，我彻底慌了。

我一边问 Astra 怎么卖肾，一边求它帮我在 [@fal](https://x.com/@fal) 找个人牵线，把我介绍给那位 1300 万播放的大神 Shikhar，好歹讨几招救命。

结果他们比我想得还仗义：不仅直接送了我一大笔额度，还安排我跟这位“游戏界首席魔法师”Shikhar 开了一小时 Zoom 视频会。

那场通话简直像一场忏悔仪式。

我把自己在 Vibe Coding（氛围编程）里犯过的蠢事全盘托出，一心只想痛改前非，学到“12 小时手搓 3A”的真经。

他耐心听我吐完苦水——听我吐槽在 X 上刷到那些神仙游戏时有多焦虑，觉得这玩意对像我这样的菜鸟来说简直遥不可及。

然后，他把“圣杯”递到了我手里。

![Figure 2](./images/figure-02.png)

就像摩西捧着十诫从西奈山走下来一样，他甩给我一个 .md 文件，彻底改变了我的人生（外加一箩筐实战秘籍）。

现在，我把这些东西全部分享给你。

你可以自己慢慢看；如果想当个更彻底的“摆烂式 Vibe Coder”，也可以直接把这篇文章和那个 .md 文件一起喂给你的 Agent，然后躺平交给它。

两种用法都好使。

我花了整整三天，把这次通话的全部干货都补进了 Shikhar 给我的文件里。

👉 [点击下载 GAME.md](https://gist.githubusercontent.com/theatlas-hub/3b0c9acff4ae13ce65025151faa184ae/raw/d08f16f9e1491d1a69f64d19a771b845e0cf7c0e/GAME.md)

真正的猛料全在里面：我的通话笔记、参考文章、实操提示词，还有各路大神的真实代码链接，全部按“你最容易踩的坑”分门别类整理好了。

如果你的角色站着帅呆了、一走路就抽风，直接跳到对应章节就行。

其实看到这儿你就可以停了。

直接把这份文件、加上一张你梦寐以求的游戏画面丢给 Astra，或者告诉它哪里出了毛病，把下面这段提示词复制粘贴过去就行 👇

Read GAME.md. If I'm starting from scratch, build the smallest version of my idea I can actually play. If I already have a game, find the first thing that feels wrong when you play it. Show me what's causing it. Try the cheapest fix you can on my machine. Give me the controls and a way to test it twice. Spend $0 on generation. If you'd use fal next, tell me why and get me a price first.

> **中文意思**：阅读 GAME.md。如果我是从零开始，先把我的想法做成一个最小可玩版本。如果我已经有了一个半成品，找出试玩时第一个让人出戏的问题，指出根因，优先在我本机上用成本最低的办法修好它，并给我操作方式和两次复测方案。生成阶段花费必须为 0 美元；如果下一步需要调用 fal，先说明理由并给我报价。

如果你是活生生的人类、而且还在往下看，敬你是条汉子。下面这 **7 条铁律**，不管是你自己看还是喂给 Agent，都能瞬间吃透：

## 01｜先磨出一条街，再谈建整座城

> 先挑出玩家第一眼看到的那条街，把它打磨到极致。之后建的每一处场景，都拿它当及格线。

![Figure 3](./images/figure-03.jpg)

刚和 Shikhar 连上线时，听说那座复杂到离谱的城市竟然是在笔记本电脑上做出来的，我压根不信。

结果一问，他那台笔记本配的是 **RTX 5090 显卡 + 128G 内存** 😂

而且，200 美元的套餐只是他工具链里的冰山一角，他还同时用上了 [fal、Blender 和 Unreal 引擎](https://x.com/xikhar/status/2132653719141646577)。

我看那个爆款视频时，漏掉了一个最致命的真相：我盯着那条街的精细度，下意识在脑子里把它乘上了整座城市的面积。

![Figure 4](./images/figure-04.jpg)

其实，他那最初的 12 个小时，全都砸在了把市中心那一小块磨出理想效果上。视频也是在那儿录的。

至于更外围的区域，当时连条路都还没铺呢。

但这恰恰让他手里握住了一张王牌：他有了一段真实可看的标杆画面，可以直接甩给 Astra——“下一条街，最差也不准低于这个水准”。

到我们通话那天，他又多花了好几天，才把道路、建筑、桥梁和室内场景一点点补齐。

反观我之前干了什么？我净给 Astra 发整座城市的全景图。

而 Shikhar 要看的是同一栋建筑正面、从几个不同角度拍下来的样子——当你准备让角色往楼上爬时，这才是真正管用的参考。

## 02｜让 Agent 去找已经踩平过坑的人

> 派你的 Agent 去满网搜已经解决过同类难题的开发者。这是整场通话里我回味最多的一招。

我问 Shikhar，他写提示词到底会写多细。

他说，面对新模型时，他有时几乎什么都不给，先看看它自己能悟出多少。但你去看看他为另一款游戏 [Emberwick 分享的提示词](https://gist.github.com/xikhar/4ebdb9a8e5d01f2ada942dedaefcf525)（[试玩 Demo](https://xikhar.github.io/emberwick-demo/)），长到你滑屏幕都能滑到手酸。

举个例子：假设你超爱某款游戏里角色在屋顶跑酷的手感。

钻过遮阳棚时，镜头该怎么切？系统又怎么判断你想抓住哪一块屋檐？

别自己瞎琢磨，直接给 Agent 下指令：

Find a developer who's explained how a game decides whether to run under an awning or grab its edge. Link me to the part where they show it. Try it on one roof. I want to run underneath the awning and then climb on top of it.

> **中文意思**：找一位拆解过“游戏如何判断角色是钻过遮阳棚还是抓边缘爬上去”的开发者，把演示那一段的链接发我。然后先在一块屋顶上实装试试——我要先从棚底跑过去，再翻身爬到棚顶。

## 03｜先锁死角色设定，别一口气生成 40 个错人

> 先在纸上定好设计稿，再回头修正 Agent 写下的需求文档，最后一步才去生成 3D 模型。

读这一节之前，强烈建议你先看一眼 [Başak 做的这款游戏](https://x.com/basakzsy/status/2132285742458028227)。

她的起点是一个我爱惨了的脑洞：[“如果我们的机器不是造出来的，而是长出来的，会怎样？”](https://x.com/basakzsy/status/2132809887012819433)

我现在满脑子都在想：要是这栋楼的电梯生病了，该打哪个急救电话？

来看看她是怎么[制作游戏角色](https://x.com/basakzsy/status/2132809891873972561)的：

她先反复打磨设定，画出了完整的人物三视图（Character Sheets）；

接着通过 fal 调用 Tripo H3.5 和 Meshy 7.5，把平面设定转成带贴图的 3D 模型，再用 fal 上的 ElevenLabs 配上语音；

最后，由 Astra 接手在 Blender 和 Unreal 里完成骨骼绑定与动画制作。

但整套流程里，我最想抄作业的其实是[这一步](https://x.com/basakzsy/status/2132809894034022704)：

**她会回头检查并修正 Astra 根据对话自动整理的 Brief（需求简报）。**

> 试想一下，等你已经生成了 40 个长错样子的角色，才想起来去改他的夹克，那得多崩溃。

角色建好之后，建议去看看[这条演示视频](https://x.com/xingbugengming/status/2132675707956605370)的 **2 分 31 秒**。

对比一下同一个动作跑在标准假人和穿好衣服的角色身上有什么区别：如果俩人脚底都在打滑，那你就省事了——压根不是模型的问题，别傻乎乎地重新生成角色了。

还没用过 fal？可以按这份[官方 MCP 接入文档](https://fal.ai/docs/documentation/setting-up/mcp)把它连上你的 Agent。

连好之后，Agent 就能自己查图像、3D、视频和音效模型，先算好账再把素材拉回来。不过有一条底线我绝不松口：**花钱之前，必须先问过我。**

## 04｜灰盒没跑通之前，一分钱别花（54 美分的门）

> 先用灰色方块把交互逻辑彻底跑通，等要换精模时，先算清账再掏钱。

![Figure 5](./images/figure-05.jpg)

咱们拿游戏里最蠢、最基础的东西举个例子：**一扇门**。

我想要的效果很简单：走上前、推开门、穿过去、转过身、把门关上。

第一步，我只会让 Astra 用一个**纯灰色长方体**把这一整套动作全跑通。

花掉的 fal 额度：**0 美元**。

好，现在假设我想把它换成一扇饱经风霜的破旧金属门。我会先只画门板的草图（不带门框），然后这样精打细算：

- [**Seedream 5.5**](https://fal.ai/models/bytedance/seedream/v5.5/edit)：根据草图生成一张干净的正面视图，再拿正面图生一个侧面角度好看清门边厚度。两次单图输入的 2K 编辑，合计 **12.9 美分**。
- [**Tripo H3.5**](https://fal.ai/models/tripo3d/h3.5/image-to-3d)：喂入正面图，生成一个带标准几何结构与贴图的 3D 模型，**40 美分**。
- [**ElevenLabs**](https://fal.ai/models/elevenlabs/sound-effects/v3)：生成 5 秒老旧金属门关上、末尾带点轻微铁片晃动声的音效，**1 美分**。

按 2026 年 12 月 15 日的牌价，总计 **53.9 美分**。

当然，这是理想估价，前提是四次请求全都是一把过；电脑算力、Agent 额度、后期修模和返工成本另算。

接下来，保留游戏里那套已经跑通的灰盒门逻辑，只把外观替换成你的精致新门。

推开试试。

如果这扇门居然绕着正中间像电视猜价节目转盘一样原地自转——你觉得这时候多生成几张门的图片有用吗？😂

![Figure 6](./images/figure-06.jpg)

把轴心点（Pivot）挪到合页位置，门才应该绕着那儿转。

把挡住玩家穿模的隐形碰撞盒绑定到门板上，让它跟着一起动；门合上的瞬间触发落锁音效；再走到门另一侧复测一遍。

说实话，真到这一步，我大概率会让 Astra 直接在 Blender 里建这扇门，保留我喜欢的金属质感，连那 40 美分的模型费都省了。

接着让角色伸手去拉门把手。

如果手扑空了，立马把灰盒门换回去对比：两边都扑空，去查动作动画；只有新门扑空，去查模型把门把手放偏哪儿了。

这套流程的具体请求参数、模型间如何传参、请求超时怎么办，全写在 GAME.md 里了。

> 记住一点：一定要让 Agent 先确认上一次请求到底成没成功，千万别傻傻付两遍钱。

先把小处打磨到位，再去铺大场面。

![Figure 7](./images/figure-07.jpg)

## 05｜别喂整条长视频，精准甩给它“救命的 20 秒”

> 画面只要觉得不对劲，就去大神拆解里找专门修这个毛病的片段，只把精准时间戳甩给 Agent，别扔整个视频。

Kevin Ngo 只花 18 小时就做出了[一款炸裂的游戏](https://x.com/kevin_t_ngo/status/2132139799821820360)，Demo 狂揽约 **300 万播放**。

后来我又翻到他单独发的一条[港口技术拆解视频](https://x.com/kevin_t_ngo/status/2132492085748265166)——直接拉到 **第 49 秒**。

盯紧那艘船。

细碎的涟漪只负责让水面反光好看，真正该把船托起来的，是大浪。

Kevin 在船底采样了 119 个水深点，让船身带着一点微妙的延迟去贴合浪涌起伏。

再看看我们之前做的那艘渡船：全靠两个计时器在那儿机械地前后乱晃，经常出现底下的水正在往下退、船身却往上飘的离谱画面。

![Figure 8](./images/figure-08.jpg)

我要是不知道这招，估计能花一整天死磕怎么把水面材质调得更逼真，结果全是无用功。

我们照搬了 Kevin 的思路：沿船身纵向采 17 个点、横向采 7 个点，加上略超 0.1 秒的响应延迟。

测试时我们在 Unreal 里用脚本跑了一段 7 秒实录（可前往原文观看实机视频），盯着船体和水面交界处看：

跑完两个来回后，实测船体与大浪之间的穿帮缝隙，从大约 **18 毫米**直接压到了 **9 毫米**。

如果你心想“视频里哪看得清 9 毫米的差距”——放心，我也看不清，所以我们才靠数据硬测。

想抄这套水体浮力算法，数学公式我都放进 GAME.md 了。

## 06｜做好心理准备：前六个版本你大概率都会嫌丑

> 不管一个合格资产的单价是多少，做预算时都按“返工好几遍”来算。

打开 Kevin 的 [Space Hoops](https://kevintngo.github.io/space-hoops/)，先别急着开玩，点进「How It Was Made（制作揭秘）」。

点开 Mesh（网格）一栏：角色最初高达 **4,989,868 个三角面**，最后真正跑在游戏里的版本被压到了 **30,000 面**。

再点开 Sound（音效）一栏：为了挑出 **37 条**能用的音效，他一共发起了 **167 次**生成请求。

我太喜欢他把这些真实废稿数据晒出来了。

回头看看我前面那扇 54 美分的门——想象一下，如果每个环节你都要抽到第 4 版才满意，账单会翻几倍。

这里有他公开的 [提示词](https://github.com/kevintngo/space-hoops/blob/main/PROMPTS.md) 和 [fal 用法拆解](https://github.com/kevintngo/space-hoops#how-fal-was-used)。虽然他这款是用 Fable（注：另一款 AI 游戏创作工具）做的，我还是照单全收全喂给了 Astra。

顺便分享一个血泪教训：我之前有一段录屏，游戏日志里清清楚楚写着钟声在几分几秒敲响。

结果点开视频一听，**全程静音**。

> 从那以后，我定下死规矩：Agent 交付视频之前，必须自己先打开文件亲耳听一遍。

## 07｜时刻追问：这画面里，到底有多少是我真能玩的？

> 要求你的 Agent 给它展示的每一段画面都打上标签：**可实机游玩（Playable）**、**脚本录屏（Scripted）**，还是**纯生成视频（Video）**。

我自己就是靠做 AI 视频吃饭的，但照样得盯着自己的 Agent 问这个问题。

我最喜欢的几个高光镜头，有的其实是 Seedance（注：AI 视频生成模型）生成的片段，有的是拿脚本写死操作的引擎录屏，只有一部分是能随时接管手柄自己玩的。

![Figure 9](./images/figure-09.jpg)

[Lovis Odin](https://x.com/OdinLovis/status/2115526967802110284) 用生成式视频的思路就贼聪明：他先用视频摸清楚游戏该有的氛围和手感，再用 Claude 和 Three.js 搭出浏览器小游戏，最后用 fal 补齐美术和音效。

Shikhar 在早前的[技术复盘](https://x.com/xikhar/status/2117776297913106657)里也专门致谢了 Lovis，你可以顺着那条线索，完整围观一个项目怎么从一段参考视频落地成可玩游戏。

现在去打开 Lovis 用 Astra 和 fal 做的 [Low Sun](https://low-sun-five.vercel.app/)（[查看原帖](https://x.com/OdinLovis/status/2132738320530919862)）。

主菜单上直接给了两个选项：**看演示（Watch demo）**，或者 **亲自开一局（Drive）**。

从今往后，我做的每一个东西都想要这个设计。

[Ricker 关于如何给 Astra 写需求的指南](https://x.com/0xRicker/status/2131775609281949913)，也让我冒出一个恨不得第一天就想明白的问题：

> 哪怕这玩意看起来炫酷到爆，出现什么情况我还是会把它打回重做？

拿前面那扇门来说，我现在会在提示词里死死加上这句验收标准：

Put me ten feet from the door. The first time, I'll walk through it. The second time, I'm going to walk right past it. If the camera goes inside without me, we're not done.

> **中文意思**：把我放在离门十英尺的地方。第一次我穿门而过，第二次我径直从门边走过去。如果人没进去、镜头却自己穿进屋里了，这活就没干完。

## 顺手帮你省掉翻找的 4 个宝藏标签页

**1. 游戏看着总觉得“假”，却说不清假在哪？**

去看看 KIRI Engine 做的[宾夕法尼亚车站复刻](https://x.com/KIRI_Engine_App/status/2132748675768320300)（[细节对比](https://x.com/KIRI_Engine_App/status/2132748696932544760)），简直笑死人。拿真实拱门和模型一比，中间那个拱门本来该更高；结果为了追求逼真，他们一路卷到了行李牌上的小字，大拱门的比例却依然是错的。

![Figure 10](./images/figure-10.jpg)

**2. 怎么让游戏世界显得“活起来”？**

fal 的 Gökay Aydoğan 开源了 [1000 个动态着色器（Shader）](https://x.com/gokayfem/status/2132155118778757339)（[GitHub 代码库](https://github.com/gokayfem/glsl-studies)）。选一个哪怕你放下手柄、画面里依然在动的细节——比如窗外汽车驶过时，扫过天花板的一道车灯光影。他做的短片 [《Winter Mail》](https://x.com/gokayfem/status/2132417399152668779) 把光影玩到了极致。

**3. 想提前预览成品光影长什么样？**

fal 分享过一个[把粗模布局直接转成渲染视频](https://x.com/fal/status/2132937115855958126)的案例（使用 [LTX 2.5 Layout-to-Render](https://fal.ai/models/lightricks/ltx-2.5/layout-to-render)）。我的用法是：录 5 秒实机画面，跑一遍视觉渲染，挑出一个最惊艳的光影改动搬回 Unreal 里实装——同时留好原始录屏，方便对照还原度。

**4. 想让它在我睡觉时自己干活？**

[Nana 的分享](https://x.com/nana_ai_diary/status/2132830535768560055)让我又翻出了 [Codez 的通宵挂机指南](https://x.com/0xCodez/status/2131667061084446925)。我现在会明确要求它：明早醒来我要看到一个能打开、会输、而且第二把能通关的游戏。另外，**务必把存档保存成电脑重启也能直接打开的版本**——别问我是怎么知道这一条的。

## 我以后用得最多的一条万能提示词

录一段你游戏里最拉胯的片段，然后精确标出“你在第几秒彻底出戏”。

直接甩给它这段话：

Watch this clip at the time I marked. Find the closest example in GAME.md. Tell me what that person did differently. Save my current version, try one change locally and show me both takes with the same camera and controls. If you need to spend money, stop and tell me how much first.

> **中文意思**：盯着我标出的时间点看这段视频，去 GAME.md 里找最接近的案例，告诉我别人做对了什么。先备份我当前的版本，在本地只做一处改动，然后用完全相同的镜头和操作方式把前后两版并排给我看。只要涉及花钱，立刻停手先报价。

![Figure 11](./images/figure-11.jpg)

如果改完第二版反而更烂了，我要一键切回第一版。

你绝对想不到，我是踩了多少坑才终于想起来要加上这一句的。

## 为什么我对这件事如此上头？

Apek 发过一款[直接在浏览器里就能玩的小游戏](https://x.com/apekshik/status/2118847014071120179)。

他说，上线不到 **36 小时**，就有 **3.5 万人**在里面玩掉了整整 **9,600 个小时**（[数据复盘](https://x.com/apekshik/status/2119517930300076261)）。

我脑子里一直反复浮现着那样一个画面：

这 3.5 万人里，肯定有某个人最初点开链接只是想看看“AI 到底能做出啥”；

结果接下来的 20 分钟里，他把 AI 忘得一干二净，满脑子只想着怎么通关。

> 那，才是我真正想做出来的东西。

再来领一次 [GAME.md](https://gist.githubusercontent.com/theatlas-hub/3b0c9acff4ae13ce65025151faa184ae/raw/d08f16f9e1491d1a69f64d19a771b845e0cf7c0e/GAME.md)（完整分类书签列表也可以[点这里直达](https://gist.github.com/theatlas-hub/3b0c9acff4ae13ce65025151faa184ae#the-bookmarks-sorted-by-what-broke)）。我剩下的所有收藏也都按“游戏哪里坏了”整理进去了，直接整份喂给 Astra 就行。

如果你也做出什么好玩的，把试玩链接甩给我，顺便用一句话告诉我怎么玩。

要是我最后真把那部庞大的 3A 大作肝出来了，一定第一时间通知你们！

我最大的忠告就一句：**从小处切入，先把游戏的一小块做扎实！**

愿你们从我的惨痛教训里少走弯路！

——PJ

（免责声明：[@fal](https://x.com/@fal) 后来确实送了我额度，但这绝不是一篇恰饭文。我只是真心感激，顺便把学到的东西全盘托出，帮大家省钱又省命。）

如果有人需要中文版，你可以把这个内容发给他。

我是蛋黄堡（[@Hamburgerai](https://x.com/@Hamburgerai)），谢谢支持。 持续分享：高质量 AI 提示词与视觉美学拆解｜实用开源 AI Skill 与自动化工作流｜自媒体与 𝕏 提效工具一线实测。
