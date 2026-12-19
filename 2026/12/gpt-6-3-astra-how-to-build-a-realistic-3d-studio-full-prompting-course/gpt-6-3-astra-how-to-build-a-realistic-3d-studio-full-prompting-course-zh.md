# GPT-6.3 Astra 实战教程：如何搭建写实 3D 工作室（完整提示词课程）（概要总结 · 全文翻译 · 评论洞察）

> **英文原标题**：GPT-6.3 Astra: how to build a realistic 3D Studio ( full prompting course)
> **作者**：Movez（`@0xMovez`）
> **发布时间**：2026-12-11T19:11:38.000Z
> **原文链接**：https://x.com/0xMovez/status/2133949526553567667
> **配套本地文件**：[英文原稿](./gpt-6-3-astra-how-to-build-a-realistic-3d-studio-full-prompting-course.md) ｜ [独立评论区报告](./comments-summary.md)

---

## 第一部分：整篇文章概要总结

### 1.1 一句话定位

这是一份基于 GPT-6.3 Astra 发布首周 30 多个真实爆款作品拆解而成的全栈 3D 工作室搭建与提示词手册——揭示了用 AI 做出电影级 3D 场景的核心并非“写更好的 Shader 代码”，而是给模型装上“渲染 → 截屏自检 → 导演式反馈修复”的闭环测试框架，并通过 MCP 与多子代理协同驱动 Three.js、Blender、Unreal Engine 5.9 乃至纯 C++ 光追器。

### 1.2 核心观点

- **Astra 做 3D 强的本质是视觉闭环，而非死背 Three.js API**：它被设计用来持续运行“搭建场景 → 渲染帧 → 审视像素 → 修正虚假感 → 重新渲染”的数小时循环；没有截屏自检工具链（Playwright + WebGPU + FFmpeg），模型就如同闭眼画画。
- **按镜头需求选 5 种技术栈，不要一把锤子敲到底**：浏览器即时可玩先用纯 Three.js 单文件；追求电影级全局光照则在 Three.js 外壳上接 C++ 路径追踪/自定义渲染器；复杂几何与离线成片走 Blender 5.2 MCP；开放世界与写实人类角色走 Unreal Engine 5.9 MCP；此外还有专为 Agent 打造的 Rust 引擎（如 Talos）或彻底抛开引擎的纯 C++ 渲染路径。
- **用“单一确定性时钟 `t`”打通评审与 4K 离线导出**：所有动画、运镜、粒子都从同一个确定性时间值 `t` 派生，确保同一 `t` 永远对应同一帧，方便改前改后精准对比、无视显卡算力离线逐帧导出 4K 与真实运动模糊。
- **像勘景师和导演一样写 Brief，而不是像程序员指定 Shader**：用建筑学、摄影学、植物学语言描述材质老化、光线反弹与机位，再按文件/图层拆分给 6–7 个互不冲突的子代理（Lead、几何、材质、灯光、动画、QA），让模型自己挑数学与技术方案。
- **给模型设定时间预算 + 引入第二模型做严苛批评家**：在 Persistent（∞）模式下显式声明“给你 3 小时打磨”，并在第 20 分钟和导出前做两次导演式检视，必要时把录屏交给 Gemini 4 Neon 挑出最破功的 10 个细节回灌修复。
- **混合资产供应链（MCP 化）**：纯代码擅长建筑、水体与光线，但人脸、布料和有机主体道具应交由 fal、Higgsfield、Tripo（如 H3.5 + Smart Mesh + Mixamo 自动绑定）经 MCP 供应，实现从参考图到网格再到引擎的全链路自动化。

### 1.3 方法论

```mermaid
flowchart TD
  S1["Step 1 · 搭建工作室底座\nCodex Persistent ∞ + Playwright/FFmpeg 渲染眼\n+ Blender 5.2 / UE 5.9 / fal / Higgsfield MCP"] --> S2["Step 2 · 选定场景技术栈\nThree.js 单文件 / Three.js+C++ / Blender / UE 5.9 / 纯 C++ 光追"]
  S2 --> S3["Step 3 · 建立确定性渲染闭环\n统一时钟 t + 固定时间点 6 帧截图 + 失败回滚机制"]
  S3 --> S4["Step 4 · 勘景式 Brief + 子代理分工\n按文件隔离：主控 / 几何 / 材质 / 灯光 / 动画 / 独立 QA"]
  S4 --> S5["Step 5 · 限时持久迭代与双模型评审\n设定 2–6h 预算 · 20 分钟看白模 · Gemini 4 Neon 挑刺 · 最终交付"]
```

### 1.4 关键启示与实操避坑

1. **先验收白模（Clay）和线框（Wireframe），再上材质和光追**：不要一开始就猛砸采样数，先锁死比例、透视与构图，避免后期返工浪费数小时算力与额度。
2. **明确文件所有权，防止多子代理互相覆盖**：给每个子代理限定独立文件（如 `geometry.js`、`materials.js`、`lighting.js`），并在开工前先统一尺寸单位、材质槽名和轴心命名。
3. **控制外部付费调用与偏航风险**：在调用 fal / Higgsfield / Tripo 等计费 MCP 时，务必在提示词里写死额度审批上限；长时 Persistent 运行务必在第 20 分钟人工验收一次粗模，防止模型沿着你讨厌的美术方向狂奔几小时。
4. **首晚即可跑通 2 小时最小闭环**：装好环境 → 拿测试立方体验证 6 帧截图和 MP4 导出 → 用 Gemini 写勘景 Brief → 贴入定时模板跑 2 小时 Persistent 模式 → 跑一轮“找 CG 破绽”专项修复。

---

## 第二部分：文章中文全文翻译

# GPT-6.3 Astra：如何搭建写实 3D 工作室（完整提示词课程）

GPT-6.3 Astra 已经能自己在 Blender 里建模、在 Unreal Engine 5.9 里搭世界，但 99% 的人依然在像做落地页一样给它写提示词：

- 一半人敲了一句“给我做个 3D 游戏”，拿到一个灰盒子加胶囊小人，然后就继续刷信息流去了；
- 另一半人看到那条 1300 万播放量的 Unreal 视频，断定那肯定是用现成素材库拼出来的。

OpenAI 在 12 月 11 日发布了这个模型：

![Figure 1](./images/figure-01.jpg)
*OpenAI
@OpenAI
·
12月11日
GPT-6.3 Astra 能够端到端构建前所未有的作品。

包括这段视频。

它在编程、视觉设计与专业工作领域树立了新前沿——同时在协作体验上也更胜一筹。

今日起陆续推送，Plus、Pro 和 Business 用户用量提升至 3 倍
显示更多
3,780
1.6万
9.2万*

> 在进入干货前，欢迎关注我的 Substack 获取更多内容：[substack.com/@0xmovez](https://substack.com/@0xmovez)

如果你以为 Astra 能做 3D 是因为它“懂 Three.js”，你并不孤单——我一开始也是这么想的。

但它并不是为了敲 Shader 代码而生的。它是为了跑一个闭环而生的：搭建场景、渲染画面、盯着自己画出来的像素审视、把看起来假的地方修掉、再渲染一遍。如此持续好几个小时。

正是这个闭环，让一位开发者仅靠两条提示词、耗时 1 小时 2 分钟、消耗 100 美元套餐的 3.6% 额度，就做出了一个 9.99 MB 的可玩城市；也让另一位开发者经过 23 小时、68 条提示词打磨出的游戏吸引了 70,000 名玩家。

在这篇文章里，我将手把手展示完整做法：

- **全套工作室配置**：Codex + Persistent（持久）模式、基于 MCP 的 Blender 5.2、Unreal Engine 5.9 全新推出的 Unreal MCP、带 WebGPU 的 Three.js r187，以及负责资产生成的 fal、Higgsfield 和 Tripo
- **如何以 Agent 团队方式运转**：一个主控 Astra、每个引擎配一个子代理，再加一个负责挑刺的评审模型
- **不同镜头该选哪个引擎**：基于过去 5 天 30 多个真实构建案例总结的选型指南
- **渲染 → 审视 → 修复（render-look-fix）测试框架**：信息流里所有惊艳作品都在悄悄使用的底层脚手架
- **如何像外景勘景师一样写 Brief**，附带多个爆款场景的真实原版提示词
- **如何给 Astra 设定倒计时时钟**、在运行中途进行导演式纠偏，以及引入第二个模型担任评审
- **真实开销到底是多少**：从周额度的 0.25% 到“几乎刷爆整个周额度”的实测范围
- **我的游戏 Highwater 完整构建日志**：36 个 Agent 任务、一个通宵、最终上线公开站点
- **如何彻底跳过游戏引擎，让 Astra 直接用 C++ 写渲染器**：从 630 套风格库到自研 Metal 光线追踪器
- **12 套直接复制粘贴即可使用的提示词**

只需一个晚上就能搭好整套环境。建议先收藏，后面你会反复翻回来查阅。

## 全景图：一个主控 Agent 与它的 3D 团队

用 Astra 搭建写实 3D 工作室并不是靠某一个软件，而是四张协同工作台——Astra 坐在第一张主控桌前，在其余三张工作台之间来回调度：

- **GPT-6.3 Astra（Codex，Persistent ∞ 模式）**：负责编写场景、脚本与测试框架，渲染测试帧，自我评审并持续迭代
- **Three.js r187 + WebGPU + TSL**：适合实时渲染场景，可直接打包成单个 HTML 文件或静态站点发布
- **Blender 5.2（bpy 脚本 + MCP）**：负责重型几何体、骨骼绑定、路径追踪烘焙以及 Cycles 电影级渲染
- **Unreal Engine 5.9（Unreal MCP）**：负责开放世界、MetaHuman 数字人、Nanite 几何体与 Lumen 级别光照
- **fal、Tripo、Imagegen**：负责参考图、纹理贴图、核心主角网格（hero meshes）、绑骨角色与音效
- **Gemini 4 Neon**：负责前期头脑风暴场景 Brief，以及作为“第二双眼睛”试玩成品挑刺

01. 安装工作室套件——Codex、Blender MCP、Unreal MCP

下面列出的所有工具要么免费，要么已包含在你现有的订阅里，唯一需要额外付出的是 Unreal 的硬盘空间以及你在 fal 或 Tripo 上消耗的积分。

> Codex + Persistent（持久）模式：

将 ChatGPT 桌面端或 Codex CLI 更新至最新版，然后前往 `Settings → General → Persistent mode`。开启后，模型选择器旁边会出现一个 `∞` 按钮。

选择 GPT-6.3 Astra，按下 `∞`，单次请求最长可持续运行 24 小时。在 CLI 中，输入 `/persistent` 或 `/goal` 效果相同。

> 本地渲染套件（Astra 用来“看见自己作品”的眼睛）：

```python
# macOS
brew install node ffmpeg uv
npx playwright install chromium

# Windows
winget install OpenJS.NodeJS Gyan.FFmpeg astral-sh.uv
npx playwright install chromium

# check
node -v && ffmpeg -version | head -1 && uv --version
```

Node 负责运行场景，Playwright 为 Astra 提供带 WebGPU 的无头 Chromium 来截屏，FFmpeg 把帧序列合成为视频。这就是 [@teddyaisi](https://x.com/@teddyaisi) 制作 4K 场景所用的整套“眼睛”工具栈。

> Blender 5.2 LTS + MCP：

```python
# install Blender 5.2 LTS from blender.org, then:
codex mcp add blender -- uvx mcp-for-blender
uvx mcp-for-blender install-addon

# or the one-line setup that finds Codex for you
curl -LsSf https://www.mcp-for-blender.com/install.sh | sh
```

打开 Blender 时插件会自动启动服务端，Codex 随即获得 `get_scene_info` 和 `execute_blender_code` 等工具。

这会在你正在运行的 Blender 实例里直接执行 Python 代码。长时运行前记得先保存文件，或者设置 `BLENDER_MCP_SAFE_MODE=1` 拦截高风险脚本。

> Unreal Engine 5.9 + Unreal MCP：

UE 5.9 已于 12 月 10 日发布，内置随编辑器一同启动的实验性 Unreal MCP。具体配置方法见第 08 步。

> fal（一个账号打通图像、视频、3D 与音频）：

```python
codex mcp add fal --url https://mcp.fal.ai/mcp-relay
codex mcp login fal
# or inside the Codex CLI: /plugins → fal
```

> Higgsfield（图像、视频与 3D 模型）：

```python
codex mcp add higgsfield --url https://mcp.higgsfield.ai/mcp
codex mcp login higgsfield
# or: /plugins → Higgsfield (it's in OpenAI's plugin marketplace)
```

Higgsfield 是 OpenAI 自家插件市场中的官方插件之一（v1.2.1），它的 MCP 为 Astra 在 fal 之外提供了第二张资产工作台。

> 或者直接跳过繁琐连线：从我的 Astra 3D Studio 起步

我把自己做游戏背后的整套方法打包成了一个开源仓库：[github.com/0xCodez/astra-3d-studio](https://github.com/0xCodez/astra-3d-studio)，在线演示站点在[这里](https://0xcodez.github.io/astra-3d-studio.)。

这是一个面向 Agent 就绪的 3D 工坊：用一句话下达场景 Brief，研究光影、材质与物理特性，然后在 Three.js、Blender 或 Unreal Engine 中构建并渲染出来。

仓库里的所有东西全由代码生成：几何体、程序化材质、光照、运动和音效，没有任何生成图，也没有下载来的现成美术素材。它内置了 5 个完整可运行且文档齐全的研究案例：

- **Meridian No. 7 野外透镜**：光学与材质研究，Blender Cycles → GLB
- **Vesper 乳白玻璃灯**：光照研究，Three.js
- **Valley Station 车站铜钟**：物理与声学研究，Three.js + Web Audio
- **Meridian 丝绸旗帜**：布料与运动研究，Three.js（即 Highwater 竞技场中的旗帜）
- **黄铜画廊（Brass gallery）**：场景装配研究，Unreal Engine 5 → GLB

```python
git clone https://github.com/0xCodez/astra-3d-studio.git
cd astra-3d-studio
npm ci
npm run doctor        # 检查本机已发现的工具：Node、Three.js、截图浏览器、Blender、Unreal
npm run dev           # 查看 5 个研究案例：Final / Clay / Wireframe，支持在 3D 中打开
```

- 接着，把一个想法变成场景：

```python
npm run brief -- "A brass tide dial with a blue enamel face and a turning moon" --slug tide-dial
npm run dev           # open /work/tide-dial/
npm run render -- work/tide-dial --out ../tide-dial-proof
```

`npm run brief` 会生成 `work/tide-dial/BRIEF.md`，里面附带一个校准陀螺仪和评审清单。它本身不调用任何大模型：你可以把这份 Brief 交给 Codex、T3 Code、Claude Code 或任意编程 Agent。

仓库中每个 Three.js 场景都是完全确定性的，因此 `?t=1.5` 永远渲染同一帧，而 `?pass=clay` 或 `?pass=wire` 则可以切换渲染通道。

`npm run render` 会在同一时间码下同时导出全部三个通道。这正是第 03 步要讲的“眼睛”机制，已经开箱即用。仅强制依赖 Node，Blender 和 Unreal 都是可选项。

> 第一天就值得安装的 Skills：

```python
# OpenAI's Game Studio plugin (Three.js, R3F, Rapier, glTF, playtest)
/plugins → Game Studio

# Amir Mušić's skills
git clone https://github.com/amirmushichge/anime-game-builder.git .agents/skills/anime-game-builder
# blender-cinematic-loops: unzip the release into .agents/skills/

# Meng To's character pipeline (Tripo → rig → three.js)
npx skills add https://github.com/MengTo/Skills --skill image-to-rigged-character
```

在提示词里直接按名称调用技能，例如 `Use $blender-cinematic-loops to…`。安装完成后记得开启一个新会话，否则 Codex 不会识别到新安装的 Skill。

![Figure 2](./images/figure-02.jpg)
*AmirMušić
@AmirMushich
·
12月15日
GPT Astra 6.3 现在就是你的免费动态设计师：

https://github.com/amirmushichge/blender-cinematic-loops
…
16
32
393*

02. 按镜头选择 Three.js、Blender、Unreal 还是自研引擎

发布首周几乎所有刷屏级作品都落在下面五种技术栈之中。一旦选错技术栈，你就会把大把时间浪费在跟工具较劲，而不是打磨场景本身。

> 技术栈 1 · 纯 Three.js，单个 HTML 文件：

最适合你想让任何人点开链接就能玩的浏览器游戏与可漫游场景。[@TokenGremlin](https://x.com/@TokenGremlin) 的赛车城市只有 9.99 MB，[@Avenoxai](https://x.com/@Avenoxai) 的悬浮滑板游戏只花了 19 分钟，[@ish_creative](https://x.com/@ish_creative) 的照片级泳池漫游更是只有 124 KB。

![Figure 3](./images/figure-03.jpg)
*Token Gremlin
@TokenGremlin
·
12月13日
我只给了 GPT-6.3 Astra 两条提示词。整个项目仅耗时 1 小时 2 分钟，只用了我 200 美元 Pro 套餐额度的 3.6%。

第一条让它做一个受《极限竞速：地平线》启发的开放世界赛车游戏；第二条让它把这个世界改造成反乌托邦赛博朋克风格
显示更多
475
712
8,167*

他发布当天的首个作品耗时 1 小时 11 分钟，把一整个 3D 世界塞进不到 15 MB 的单个 HTML 文件，零外部素材。那条帖子拿了 1 万赞。

![Figure 4](./images/figure-04.jpg)
*Token Gremlin
@TokenGremlin
·
12月12日
GPT-6.3 Astra 已经彻底攻克了游戏开发。

我仅用 1 小时 11 分钟就做出了这个作品：一整个直接在浏览器里运行的 3D 世界，装在不到 15 MB 的单个 HTML 文件里，没有任何外部素材。

到了这个地步，唯一的上限就是我的想象力。

试玩链接在评论区。
730
1,068
1.1万*

而且这绝不只是小玩具。[@norio](https://x.com/@norio) 做的东京街头已经在线运行在 [norio.github.io/tokyo-platform](https://norio.github.io/tokyo-platform/)，而 [@diegocabezas01](https://x.com/@diegocabezas01) 用 Persistent 模式在 Three.js 里做了一段战斗机起飞场景，引擎声浪直接驱动镜头震动。

![Figure 5](./images/figure-05.jpg)
*norio
@norio
·
12月12日
翻译自 日语
显示原文
已经做成可以在浏览器里实际运行的版本了。

https://norio.github.io/tokyo-platform/

优化得还不够，所以可能需要一定的机器配置。
#threejs
引用
norio
@norio
·
12月12日
翻译自 日语
GPT-6.3 Astra (max) 不到40分钟就做出来的东西……刚才晚饭前先给了初步指示，吃完饭一看，一次就出了这个。还体贴地准备了视频。太厉害了，简直让人害怕。

不过，招牌的朝向有点怪，而且照例还是有Z-fighting，但这么大的体量和细节，居然能在40分钟左右从零做出来，也太离谱了吧 #threejs
40
559
4,859*

> 技术栈 2 · Three.js 做底层管线，上面套自定义渲染引擎：

那些让人忍不住惊呼“这不会是实拍吧？”的场景大多出自这里。[@Dimillian](https://x.com/@Dimillian) 的《Afterlight》只用 Three.js 处理相机与 GPU 缓冲，然后用 C++ 实现多次反弹全局光照（multi-bounce GI），用 GLSL 写材质，并自研 HDR 与体积光。

![Figure 6](./images/figure-06.jpg)
*Thomas Ricouard
@Dimillian
·
12月12日
这大概是你能直接在浏览器里体验到的最震撼的 Demo，完全由 GPT-6.3 Astra 打造。我最初只是想让它从零洁净室实现一套全局光照，但我们一路推得远超预期。欢迎来到 Afterlight！

…
https://afterlight-piscine-des-ormes.openai.chatgpt.site
453
1,387
1.2万*

[@ish_creative](https://x.com/@ish_creative) 也发现了同样的规律：一旦让 Astra 动用 C++，画面质感立刻跃升一个台阶，而最终可漫游的照片级场景打包出来依然只有 124 KB 的 HTML。

[@pradeepXkapoor](https://x.com/@pradeepXkapoor) 则干脆跳过浏览器：直接用 C# 和 Direct3D Shader 写了一款骑龙游戏，在 Windows 上 1080p 跑到约 54 fps。

![Figure 7](./images/figure-07.jpg)
*Pradeep Kapoor
@pradeepXkapoor
·
12月15日
我想在 Windows 上做一个简单的 Demo 游戏，测试图形表现以及能把上限推到多高。

我用 GPT Astra 6.3 做了一款骑龙游戏，仅支持 Windows（因为用了 C# 和 Direct3D 着色器），1080p 下大约能跑到 54 fps。

GitHub 链接放在下面
显示更多
72
76
1,040*

> 技术栈 3 · Blender，按电影成片渲染：

当你需要的是“一个镜头”而不是“一款游戏”时选它。[@mizugame_22](https://x.com/@mizugame_22) 在 Cycles 中重建了 1987 年的九龙城寨：50 秒成片、14 个分镜切镜头、102 个人物，全部由脚本生成。

> 技术栈 4 · Unreal Engine 5.9：

适合带写实角色的开放世界。[@xikhar](https://x.com/@xikhar)（12 小时）、[@kevin_t_ngo](https://x.com/@kevin_t_ngo)（18 小时）和 [@echtzeittokyo](https://x.com/@echtzeittokyo)（约 4 天）全部采用了 Unreal + Blender + 生成式资产的混合工作流。

> 技术栈 5 · 专为 Agent 设计的引擎：

[@SeanPinnock](https://x.com/@SeanPinnock) 发布了 Talos——一款用 Rust 编写、具备确定性仿真与亚秒级启动速度的游戏引擎。他给出的正面对比结论是：

Agent 完成相同任务的速度快了 2–3 倍，而 Token 消耗只有原来的二分之一到三分之一。

![Figure 8](./images/figure-08.jpg)
*Sean Pinnock
@SeanPinnock
·
12月15日
今天我非常激动地宣布发布 Talos Engine。

一款用 Rust 编写、专门为“Vibe Coding（氛围编程）”做游戏而生的引擎。

我之所以从头打造这个引擎，是因为尽管 AI 已经如此强大，但我一直纳闷：为什么在 Unreal 里氛围编程做游戏要花这么久，而我可以瞬间……
显示更多
812
1,604
1.8万*

**经验法则**：默认从 Three.js 起步；当几何体变得极其庞大复杂时转向 Blender；当你需要动作像真人的角色时转向 Unreal。

03. 用 Playwright 和 FFmpeg 搭建“渲染 → 截屏 → 修复”闭环

Astra 只能修复它“看得见”的东西。时间线上每一份惊艳作品背后，都藏着同一个第一步：先搭一套能够自动渲染画面、保存截图并让模型自行评审的测试框架（harness）。

[@teddyaisi](https://x.com/@teddyaisi) 一语道破：当整个世界都活在纯文本文件里时，Astra 就能在无人碰鼠标的情况下跑通完整闭环。

> 让闭环跑起来的诀窍：单一时钟

让每一朵浪花、每一辆车和每一次镜头移动，全部由同一个确定性时间值 `t` 驱动。这样一来，无头 Chromium 就能逐帧步进 `t`，在固定时刻截取静帧，并且无论你的笔记本多慢，都能离线导出带真实运动模糊的 4K 视频。

这同时意味着每一次“修复”都可被客观验证：同一个 `t`、同一帧画面，改前改后直接对照。

```python
Before building any scene, set up the render harness in this folder.

1. A dev server with a local link I can open.
2. A headless snapshot command (Playwright, Chromium with WebGPU) that
   captures 6 stills at fixed times t = 0, 5, 12, 20, 30, 40s and saves
   them to /proof/<pass-number>/.
3. Every moving thing reads from one deterministic time value t.
   Same t must give the same frame.
4. An offline 4K export: step t frame by frame, accumulate several
   samples per frame for motion blur, mux audio with FFmpeg.
5. Keep the last good pass. If a pass looks worse, roll back.

Run it once on a test cube, show me the 6 stills and the export command.
```

> 录制输入，精准回放同一个镜头：

对于游戏项目，锁定相机轨迹并录制玩家输入。[@max7dev](https://x.com/@max7dev) 的秘诀是：改完一盏灯，重放完全相同的操作录像，前后对比。他的原版提示词已收录在文末合集中。

[@Avenoxai](https://x.com/@Avenoxai) 的 [subway-game](https://github.com/avenoxai/subway-game) 仓库展示了更成熟的工业化版本：120 Hz 仿真频率，`npm test` 自动校验确定性回放以及 41 个释放时机点。

> 动态设计（Motion Design）也是同一套思路：

用 Python 绘制每一帧，用一个小巧的 C++ 渲染器为摄影棚着色，用 FFmpeg 导出 1080p。执行 `python film.py --preview 36 201 326 442 565 710` 只渲染指定的 6 帧，Agent 只需检查 6 张静帧而不必重渲整条片子。

04. 撰写场景 Brief 并拆分给 7 个子代理

写 3D 长提示词时最致命的错误，就是自作主张规定技术细节。像“加一个 bloom 通道和平面反射（planar reflections）”这种写法，只会把 Astra 框死在你自己的技术假设里。

你应该用建筑师、摄影指导或植物学家的语言去描述这个地方，把数学和实现留给 Astra 去选。

> 一份真实的 Brief：[@teddyaisi](https://x.com/@teddyaisi) 的森林大教堂：

```python
Build a 60-second 4K cinematic walkthrough of a colossal European Gothic
cathedral abandoned for over a century deep inside an old-growth temperate
forest, as a complete, believable 3D world filmable from any camera angle.
Research medieval Gothic structural mechanics, stone carving craft,
stained-glass leading, temperate forest plant succession, and architectural
weathering patterns first. Reconstruct 40-meter ribbed vaults, carved Gothic
piers, partially collapsed roof bays, and a massive ancient oak bursting out
of the central nave floor as nature reclaims the building.

Leave dense physical evidence of time: shattered stained glass, thick roots
splitting floor tiles and wrapping stone shafts, erosion, moss and lichen on
limestone, collapsed pews, rusted iron, and puddles mirroring the vaults
above. Focus on volumetric light shafts, colored light through glass onto
damp stone, drifting pollen, wind in the vines, and physical reflection,
refraction, and subsurface scattering.

Everything must exist in true 3D space with no single-camera forced
perspective or flat 2D cutouts. Use sub-agents to research, build, render,
and harshly critique each pass across architecture, botany, weathering
patina, lighting, and cinematography until every CG giveaway is gone.
```

里面连一个 Blender 节点名或多边形预算都没提。Astra 在放下第一块石头之前，先自己做起了中世纪哥特建筑承重路径的研究笔记。

Teddy
@teddyaisi
·
12月14日
文章
How to Make Realistic 3D Scenes with GPT-6.3 Astra (A Crash Course)
过去三天我用 GPT-6.3 Astra 纯靠代码打造了四个 4K 3D 场景：九龙霓虹招牌背后的雨夜六楼天桥、曼谷运河的薄雾午后、100,000……
17
101
1,073

> [@norio](https://x.com/@norio) 的提示词结构（译自日语）：

他的提示词在 Astra (max) 上 30–40 分钟就能一次性出惊艳成品。结构分为四个带标签的模块：场景与主题、光影氛围、镜头与体验、工作流与质量门槛。

```python
Using Three.js, build the most photorealistic, striking 3D scene possible
that runs in real time in the browser, with HDR global illumination
(indirect and bounce light). Full code.

[SETTING] A narrow residential lane in Japan just after rain. Old two-storey
houses with tile roofs, mortar and board walls, block fences, house-number
plates, potted plants, AC units, gutters, U-shaped drains. Concrete poles
and tangled overhead wires. A car with headlights on at the far curve.
Cracked asphalt, rain streaks on walls, moss on fences. Stress the contrast
between mirror-like puddles and matte drying surfaces.

[LIGHT] Magic hour after rain, golden to blue. Sunlit cumulus in orange,
pink and violet. Cool sky light vs warm streetlamps and windows, all
stretched across the wet road.

[CAMERA] First-person walk like a body camera: eye height, subtle head bob,
wide-angle perspective, auto exposure, slight lens distortion, film grain.

[WORKFLOW]
- Fetch the reference images you need and use visual understanding tools.
- Don't stop at code. Launch the scene, walk it, screenshot several angles,
  and fix scale errors, blown or crushed lighting, floating objects and
  anything that looks CG. Iterate until it matches the references.
- Use as many sub-agents as you like: renderer + HDR/GI + sky shaders;
  houses, road and drains; poles, wires, lamps, props, car; original
  textures and roughness maps for wet asphalt and weathered walls.
```

[@norio](https://x.com/@norio) 用同样的 Brief 结构搭配一张实景参考照片做出了镰仓铁路道口：GPT-6.3 Astra (max)，仅用 38 分钟。

![Figure 9](./images/figure-09.jpg)
*norio
@norio
·
12月14日
翻译自 日语
显示原文
GPT-6.3 Astra (max) 38分钟

> 提示词（本次还使用了参考照片）：

请使用最新版 Three.js，采用支持 HDR 的全局光照（间接光、反弹光），以完整代码在浏览器中实现一个尽可能逼真、令人印象深刻、可实时运行的 3D 场景。请同时参考所附照片。

【场景与主题】
显示更多
35
226
1,944*

> 再回头细看那份 Brief 的最后一段——那其实就是一张组织架构图。

“想用多少子代理就用多少”再加上一份图层清单，就是把单个 Astra 变成一支专业团队的开关。主控 Agent 拆解场景，每个子代理独占一个图层，谁也不碰别人的文件。

[@Dimillian](https://x.com/@Dimillian) 的《Afterlight》跑完时，共有 7 个子代理完成了交付。

> 我自己的团队拆分方式：

在我的 Astra 3D Studio 里，分工严格按文件隔离，并行工作的 Agent 绝不会改到同一个文件。`docs/brief.md` 为每个场景分配了 6 位负责人：

- **Lead（主控）**：`BRIEF.md`、`main.js`、`stage.js`。负责集成模型，保证相机、构图与截图管线正常运转
- **Model（建模）**：`geometry.js`。统一分组、米制单位、`+Y` 朝上、`+Z` 朝前、桌面在 `y = 0`
- **Finish（材质）**：`materials.js`。开工前先与建模负责人约定好全部材质名称
- **Light（灯光）**：`lighting.js`。返回相机目标点、视点位置与视场角（FOV）
- **Motion（动画）**：`motion.js`。`pose(subject, seconds)` 无论在拖动进度条、重播还是全新加载后，都输出完全一致的变换
- **Review（评审）**：`qa.js`、`QA.md`。在签收放行前测量物体尺寸并检查真实渲染帧

我给主控 Agent 的交接指令是：“在拆分任务前先统一好尺寸、材质槽名称和轴心名称。检查三个渲染通道以及窄屏手机视图。将验收证据记录在 `QA.md` 中。”

我在 T3 Code 里运行这支团队。后文展示了用这种方式构建游戏的完整实践。

```python
You are the lead. Don't build anything yourself in the first 10 minutes.
Split [scene] into subagents, one per layer: renderer + light, architecture,
props, textures, camera. Add one QA agent that only walks the scene and
writes issues to /proof/qa.md, never fixes. Each subagent owns its own
files and must hand back a still from /proof/, not just code. Merge every
30 minutes, render the same five angles, and route fixes to the owner.
```

05. 在 Persistent 模式中设定 3 小时倒计时，并用导演笔记纠偏

Astra 是第一个会根据你给的时间预算自动调节节奏的模型。OpenAI 的 Codex 负责人 Tibo 在发布当天就点明了这一点：

Tibo
@thsottiaux
·
12月12日
GPT-6.3 Astra 对基于时间的约束响应非常好。

试着告诉它“快点，我 2 分钟内就要”或者“这件事你可以花 20 分钟来做，不着急，我希望成品非常精致”。
1,360
1,366
2.4万

把时间预算写在 Brief 的最后一行。[@teddyaisi](https://x.com/@teddyaisi) 的九龙天桥提示词就是这样收尾的：

```python
Critique every pass harshly for anything that gives away CG, and keep
improving until it looks filmed on a modern cinema camera. Deliver the
final 4K video in 3 hours, and push visual quality as high as you possibly
can inside that window.
```

给它 3 小时，它在最终渲染前完整跑了 6 轮自检挑刺；在曼谷运河场景上给了 5 小时，它跑了将近 20 轮。

更长的时间预算换来的是肉眼可见的细节。[@EHuanglu](https://x.com/@EHuanglu) 的动漫村庄耗时 7 小时，而 [@LexnLin](https://x.com/@LexnLin) 的特写镜头展示了回报所在：镜头贴近时，微小细节依然经得起推敲。

![Figure 10](./images/figure-10.jpg)
*el.cine
@EHuanglu
·
12月13日
Astra 6.3 用 7 小时建出了整座火影忍者村庄
由 AI 生成
342
931
1万*

![Figure 11](./images/figure-11.jpg)
*Leon Lin
@LexnLin
·
12月12日
GPT-Astra 6.3 做 3D 简直太疯狂了，光看这些细节就知道了
106
206
3,361*

> 一场真实的 3 小时 Persistent 运行是怎样的：

> 只需中途检查两次，不要一直盯着微操：

- **第 15–20 分钟**：打开本地链接，在着色器变重之前先确认粗模（blockout）构图
- **最终导出前**：逐张拉大检视 4K 特写静帧

直白的导演笔记远胜过技术指令。下面几条是来自 [@Dimillian](https://x.com/@Dimillian) 和 [@teddyaisi](https://x.com/@teddyaisi) 的真实中途纠偏指令：

```python
Keep the camera and exposure fixed. Change the sunlit floor from blue to
red and recompute the bounced light. Show me the shaded wall with the floor
out of frame.

Can we make it feel more visceral, like I'm actually wearing a body cam?
Give the lens a slight curve at the edges, with slightly colder, more
exaggerated colors.

Run one more pass. The stone columns still aren't good enough and the
material feels fake. Do a dedicated refinement pass targeting every stone
pier in the cathedral.
```

Thomas Ricouard
@Dimillian
·
12月13日
分享一下我是如何用 GPT-6.3 Astra 在自定义引擎中启动照片级写实项目的 🧵
35
67
1,155

[@n1stal](https://x.com/@n1stal) 在复刻官方发布视频后给出了一条忠告：目标可以宏大且留白，但一定要让它频繁汇报进度，因为 Astra 的执行力太强，一不小心就能沿着你并不喜欢的方向狂奔出很远。

> 引入第二个模型担任严苛批评家：

[@oguzsai](https://x.com/@oguzsai) 只用了 3 个多小时就做出了一款 3D 无尽跑酷游戏：5 轮迭代、18 种机制。Gemini 负责试玩版本并挑毛病，Astra 负责逐项修复。

![Figure 12](./images/figure-12.jpg)
*Oguz 🪼
@oguzsai
·
12月14日
从灵感到一款可玩的 3D 无尽跑酷游戏，仅用了 3 个多小时。🐙

使用 Astra 6.3 和 Three.js 构建。

5 轮迭代。18 种玩法机制。

Gemini 评审了游戏体验。最后 18 分钟精细打磨。

全部装在单个 HTML 文件里。

#AI #GameDev #VibeCoding #ThreeJS #Astra63 #Astra
126
141
1,428*

```python
(Gemini 4 Neon, attach a screen recording of the build)
You are a harsh playtester and cinematographer. Watch this 60-second
capture. List the 10 things that most break the illusion, in order of how
much they hurt. For each: timestamp, what you see, what a real camera or
real place would show instead. No code, no shader names.
```

把这份清单直接贴回正在运行的 Astra 对话里作为纠偏反馈。同时说句大实话，也要认清边界：[@earthtojake](https://x.com/@earthtojake) 那款蛛丝摆荡游戏绝不是“一句出片”——他前后花了 23 小时、发了 68 条提示词，中途还推倒重来了两次。

![Figure 13](./images/figure-13.jpg)
*Jake Fitzgerald
@earthtojake
·
12月13日
蜘蛛侠是我小时候最爱的游戏，在纽约街头荡蛛丝太让人上瘾了

我也超爱新版《蜘蛛侠：平行宇宙》电影那种 2.5D 手绘动画风格

于是我让 Astra 6.3 按那种电影风格做一款蜘蛛侠游戏

结果太惊艳了
409
516
5,665*

06. 通过 MCP 用 Python 脚本在 Blender 5.2 中构建场景

Astra 并不靠鼠标拖拽顶点，而是编写 Python 脚本来生成场景、渲染画面、审视渲染图，然后再修改脚本。

这也是为什么 Blender 具备极强的扩展性：一整个街区本质上就是一份 Astra 可以随时重跑的脚本文件。

> 规模化落地的真实效果：

[@dhruvalgolakiya](https://x.com/@dhruvalgolakiya) 用 Astra、Blender 和 fal 在 2 小时内就拿到了整片悬崖场景的 V1 版本：先出白模（clay），再打光和加云层。

![Figure 14](./images/figure-14.jpg)
*Dhruval
@dhruvalgolakiya
·
12月13日
Astra 6.3 + Blender + @fal 已经强得离谱

用 Astra 6.3 花 2 小时做出来的整个场景 V1 版
30
50
731*

> 我推荐的 Blender 起步提示词：

```python
Use the Blender MCP. Build [scene] as Python scripts in /blender/,
one script per layer: terrain, architecture, props, people, lights, camera.
Every script must be re-runnable from an empty file.

After each layer, render three views at 960px in Eevee: wide, eye-level,
close-up. Save them to /proof/. Show me clay (no materials) before you
texture anything, then wireframe + clay + final for the same frame.

Scale is real meters. Nothing floats, nothing intersects. When the look is
locked, export hero assets as GLB for Three.js and render the film pass in
Cycles. You have 4 hours in Persistent mode. Send me the clay stills first.
```

> 制作无缝循环镜头与线框揭秘（reveals）：

Amir 的 [blender-cinematic-loops](https://github.com/amirmushichge/blender-cinematic-loops) 技能专门在 Blender 5.2 中执导单个循环镜头：先出低分辨率动态测试，再渲染 73 帧，比对首尾帧，导出 72 帧实现无缝循环，最后再加一段线框揭秘画面。

```python
Use $blender-cinematic-loops to make a six-second vertical loop at 24 fps.
A chrome beetle unfolds its wings on a spinning vinyl record. Follow the
needle at groove level, rise with the beetle and return to the opening
reflection. Show me a low-resolution motion test before the final render.
Deliver the editable Blender scene, clean MP4 and a wireframe reveal.
```

重度 Cycles 渲染会把笔记本拖垮。[@earthtojake](https://x.com/@earthtojake) 这一步选择在 [renderboy.dev](https://renderboy.dev/) 按需租用云端 GPU。

07. 用 fal、Higgsfield 和 Tripo 生成角色、道具与特效（VFX）

纯代码能搞定建筑、水面和光线，但面对人脸、布料以及有机的核心道具就会力不从心。

因此顶尖创作者都会让 Astra 通过 MCP 调用其他生成模型，把它们当作外包供应商来调度。

> [@xikhar](https://x.com/@xikhar) 的 Agent 游戏原型资产清单：

- **图像模型**：用于生成视觉参考图与材质贴图
- **视频模型**：用于动作参考与动画指导
- **3D 生成模型**：用于高度复杂、精细的核心资产
- **音频模型**：用于配乐与环境音效

他用一个 API Key 或 MCP 通过 fal 统管上述全部能力。在他的 GTA 风格测试项目里，他在 fal 上花了略超 150 美元，其中一部分用于视频转动画（video-to-animation）实验。下面这段演示中的角色来自 Tripo，其余部分来自 Blender。

![Figure 15](./images/figure-15.jpg)
*Shikhar
@xikhar
·
12月12日
GPT 6.3 Astra。12 小时工作成果。

Unreal × fal × Blender

旧时代落幕，新时代开启。

早期预览：
1,674
4,031
4.4万*

> 角色制作：Tripo 一气呵成完成建模与绑骨

[@MengTo](https://x.com/@MengTo) 让 Astra 在 Persistent 模式下连续跑了 30 小时，打造了一座《艾尔登法环》主题乐园，所有角色均通过 Tripo 的 MCP 和 H3.5 模型生成并完成骨骼绑定。

![Figure 16](./images/figure-16.jpg)
*Meng To
@MengTo
·
12月14日
Astra 6.3 在 Persistent 模式下配 Blender 跑 30 小时的成果简直疯了。

我让它做一个《艾尔登法环》主题乐园，它生成了所有角色、3D 场景，甚至用 Tripo3D 完成了骨骼绑定。
94
105
1,211*

他的开源 Skill 把整条管线写得清清楚楚：先用 H3.5 获取最贴近原画的外观，用 Smart Mesh P2.0 整理出干净的四边面拓扑，按 65 根骨骼的 Mixamo 人形骨架绑定（消耗 20 积分），勾选 “Animation stay in Place” 导出 GLB，最后在 Three.js 中预览。每到付费步骤前，它都会先请你确认批准。

> 单件资产、四款工具、端到端交付：

[@kevin_t_ngo](https://x.com/@kevin_t_ngo) 对《Signal Nine》的拆解，是最直观的资产工作台协同范例：那架飞机最初是一张 fal 生成图，经 Tripo H3.5 变成 168,518 个三角面的

3D 研究模型，随后在 Blender 中重构为 26 个网格对象，最终在 Unreal 5.9 里沿着 Codex 编写脚本驱动的相机轨道起飞。

> 从一张图生成道具：

[@echtzeittokyo](https://x.com/@echtzeittokyo) 复刻的《银翼杀手》公寓：Astra 先数清墙砖数量、反推出电影机位参数，再通过 MCP 在 Blender 里建模；道具走 Seedream → Tripo 管线；最终全部在 Unreal 5.9 中实时运行。

> 或者直接把 3D 步骤交给 Higgsfield：

如果你在第 01 步安装了 Higgsfield，同样的“图片 → 3D 网格”只需一次工具调用。

Astra 将参考图发给 `generate_3d`，或者在 Scene Builder 3D 里搭出布景粗模，再把 `.blend` 文件拉进本地 Blender 继续加工。

```python
Use the Higgsfield MCP as the asset agent. For each prop in /refs/props/:
generate a clean product-style reference image first, then generate_3d from
it. Reject any mesh with melted details, open holes or baked-in lighting
and retry once with a cleaner reference. Download the GLB, place it in
Blender at real scale, render clay + final at 960px and add both stills to
/proof/assets/. Stop and ask me before spending more than [N] credits.
```

> 用 4 秒视频素材做实时 VFX：

Amir 用 LTX-2.5 在纯黑背景上生成了一段爆炸视频（拍两条大概花 1 美元），让 Agent 将其切分成序列帧图集（sprite sheet），并根据每一帧的亮度实时驱动场景里的真实光源。

08. 用 Unreal Engine 5.9 与 Unreal MCP 构建开放世界

Unreal 5.9 在 12 月 10 日（比 Astra 早一天）落地，天生为 Agent 而造。Unreal MCP 随编辑器一同启动，并在重启后仍保持会话连接。

> 连接 Codex：

1. `Edit → Plugins`：启用 `Unreal MCP`（默认已开启）以及 `All Toolsets`，重启编辑器
2. `Edit → Editor Preferences → Agentic Workflows → Model Context Protocol`：开启 `Auto Start Server`，端口 `8000`，路径 `/mcp`
3. 在 `MCP Client` 下选择 `Codex` 并点击 `Generate Client Config`，或在控制台运行下方命令
4. 在项目目录下启动 Codex，试着问一句：“What actors do I have selected?（我当前选中了哪些 Actor？）”

```python
# Unreal console
ModelContextProtocol.GenerateClientConfig Codex
# writes [mcp_servers.unreal-mcp] to .codex/config.toml (write-once)

# or add it by hand from your terminal
codex mcp add unreal-mcp --url http://127.0.0.1:8000/mcp
```

工具集覆盖了 Actor、蓝图（Blueprints）、材质、MetaSounds、PCG、Niagara、Sequencer、性能剖析和自动化测试，而且 Astra 能直接看到视口截图。

当前限制：处于实验阶段（Experimental）、仅限本地回环访问且无鉴权、所有工具调用在游戏线程（game thread）上串行逐一执行。

> 这些 Unreal 爆款作品的共同点：

- [@xikhar](https://x.com/@xikhar)：MetaHuman + GASP 负责走跑移动，其余动画全部自定义，他的 GTA 风格测试中未用任何外部 3D 资产
- [@kevin_t_ngo](https://x.com/@kevin_t_ngo)：耗时 18 小时，Astra + Unreal + Blender + fal，其中雨景花的时间最长，因为雨滴必须真实渗入手套织物
- [@echtzeittokyo](https://x.com/@echtzeittokyo)：耗时约 4 个整天，在 4090 上流畅运行，几乎耗尽了 200 美元套餐的整周额度

![Figure 17](./images/figure-17.jpg)
*echtzeittokyo エヒトツァイト
@echtzeittokyo
·
12月15日
拆解：一砖一瓦重建《银翼杀手》里戴克（Deckard）的公寓。

Astra 6.3 数清了墙块、反推出电影镜头参数，并通过 MCP 在 Blender 中建模。道具经 Seedream → @tripoai 生成。

全部在 @UnrealEngine 5.9 中实时运行
246
896
5,851*

![Figure 18](./images/figure-18.jpg)
*Kevin Ngo
@kevin_t_ngo
·
12月13日
GPT 6.3 Astra + Unreal + Blender + fal，18 小时制作完成
749
1,113
1万*

[@xikhar](https://x.com/@xikhar) 在完成第二次 Unreal 测试后的自述：他是用 200 美元套餐加上 fal 和 Unreal“偷懒式提示（lazy-prompted）”做出来的，同样没有任何外部 3D 资产。

![Figure 19](./images/figure-19.jpg)
*Shikhar
@xikhar
·
12月15日
6.3 Astra 已经拉高了游戏开发的地板。

Daniel 说得没错。几个月内，只要 Token 和硬件足够，你在画质和玩法上就能非常接近 GTA 6。

这是我用 200 美元套餐 + fal + Unreal Engine 随手偷懒提示做出来的。零外部 3D 资产。
引用
Daniel Vogel
@EpicVogel
·
12月13日
回复 @TLoCam 和 @marlonmisra
GTA 是可拆解功能模块的杰作，但其中没有任何一块超出 AI 的能力范围。

沿着当前的指数曲线，构建这款游戏的机械性层面（世界规模、内容、交互、系统）在那个时间窗口内都会变得直截了当且飞快。

我留下一个
78
64
823*

> 不用打开编辑器也能玩转 Unreal：黄铜画廊（the brass gallery）

我的 Astra 3D Studio 里的 Unreal 研究案例特意做得很克制：石拱门下一座一米高的黄铜时钟、三盏可移动矩形面光和一个 30 mm 电影机位，全部由 Unreal 内置的立方体、圆柱体和球体拼成。

真正厉害的是构建方式：先用一个 Python 桥接脚本在完全不启动 Unreal 的情况下规划好整张地图，再通过编辑器命令行工具（commandlet）在一个全新纯内容项目里一键生成：

```python
python3 -B adapters/unreal/bridge.py plan --full   # every actor and finish, read-only
python3 -B adapters/unreal/bridge.py discover      # finds your editor, no launch
python3 -B adapters/unreal/bridge.py build --out "$(mktemp -d)/map" --run --glb
```

> Unreal 项目启动提示词：

```python
You're connected to my Unreal 5.9 editor through unreal-mcp, Blender
through blender MCP and fal. Build [place, time, one event] as a playable
level.

Blockout first with simple meshes, then take viewport screenshots from
the player start, a high wide and a close-up. Wait for my notes.
Hero props: generate reference with fal, mesh with Tripo, clean in Blender,
import as Nanite. Characters: MetaHuman with GASP locomotion.
Use PCG for scatter, Sequencer for a 30-second flythrough.
After every pass: screenshots + stat unit numbers. You have 6 hours.
```

坦白说一个现实短板：UE 5.9 的 Web 导出仍处于实验阶段，需要源码编译且走移动端渲染器。如果是面向浏览器交付，Three.js 依然是更短的路径。

09. 干脆跳过引擎：让 Astra 直接用 C++ 写渲染器

前面第 06 到 08 步都依赖 Blender 和 Unreal。但还有第三条路，发布周最让人惊呼“这绝对不可能是纯代码写的”的几条片子正是出自这里：根本不用任何游戏引擎。

Astra 直接用 C++ 编写几何体、灯光、相机以及渲染器本身，离线渲染每一帧、审视画面并修正瑕疵。因为整座场景全都是代码，你可以微调某一个动作的节奏，同时让镜头里的其余一切纹丝不动。

以下情况非常适合走这条路：

- 你要做的是短片或过场动画，而不是给玩家交互游玩的项目
- 你希望彻底零版权焦虑：每一个网格、贴图与声音都由代码现场生成
- 你能接受每帧耗时数分钟的离线渲染，无需跑满实时 60 fps

如果观众需要亲自在场景里走动，那还是回到 Three.js 或 Unreal。我的 Highwater 就同时结合了两者。

> 从风格库起步，不要对着空白文件硬写

Peter Gostev 为 Astra 开源发布了 630 套可复用的 C++ 视觉风格。每一套都包含一段 6 秒样片、简短的视觉配方以及生成它的 C++ 源码。该仓库还附带一份 `Code to Video (C++)` 技能和 15 部更长的短片，全部采用 MIT 协议。

![Figure 20](./images/figure-20.jpg)
*Peter Gostev
@petergostev
·
12月11日
我为用 GPT-6.3-Astra 制作 C++ 视频创建了 630 套可复用风格，你可以浏览设计并直接让你的 Agent 指向这个仓库

站点：https://cpp-3d-styles.petergostev.chatgpt.site

仓库：https://github.com/petergpt/cpp-3d-styles
…
引用
Peter Gostev
@petergostev
·
12月11日
我用 GPT-6.3-Astra 写 C++ 制作出来的短片 x.com/OpenAI/status/…
27
124
1,364*

下面这部是他自称最满意的作品：一位 90 岁的老奶奶带着自己 7 岁时画的地图重返香港，却发现沧海桑田、海岸线早已推移。20 个镜头、全部运镜与配乐，统统出自 C++ 代码。

![Figure 21](./images/figure-21.jpg)
*Peter Gostev
@petergostev
·
12月12日
这是我用 Astra 6.3 做的最喜欢的一部 C++ 短片。整个故事呈现得美极了
69
165
1,971*

该仓库的 `AGENTS.md` 只给 Astra 暴露了三条命令，从而避免把整本庞大目录全塞进上下文：

```python
git clone https://github.com/petergpt/cpp-3d-styles.git
cd cpp-3d-styles
python3 styles.py find "rain soaked neon reflections"   # 最多查找 3 套匹配风格
python3 styles.py code 503                              # 定位核心技法所在代码
python3 styles.py extract 503 ./study-503               # 提取一份可编辑副本
```

随后由 Skill 接管全流程：先在运动状态下测试最难的节拍镜头，再渲染、评审，最后交付成品 MP4 和可编辑的 C++ 源码。

其中有一条规矩值得任何工作室直接抄走：成片必须由搭载 Video Tool 插件的 GPT-6.3 Astra 进行独立的画面与声音评审，任何未能完成评审的环节都会被强制标红。

> Peter 自己的起手提示词：

```python
Open https://github.com/petergpt/cpp-3d-styles
Read AGENTS.md and follow the Code to Video (C++) skill.

Make a 12-second film. The last ferry has just left. We see its
lights receding in a puddle on the pier. A bicycle wheel rolls
up and stops. Hold for a beat. The lights come back.

Suggest up to three styles and recommend one. Once I choose,
adapt its C++ to this story. Test the reflection in motion,
render and review the film, then give me the MP4 and editable C++.
```

如果心里已经有中意的视觉风格，只需在[风格浏览器](https://cpp-3d-styles.petergostev.chatgpt.site/)中点击某条样片的 `Copy recipe`，替换掉提示词里的“suggest up to three styles”即可。

> 更进一步：在 Mac 上自研专属光线追踪器

[@teddyaisi](https://x.com/@teddyaisi) 用纯 C++ 搭配自研 Metal 光线追踪器搭出了一整座海港，完全没用游戏引擎——船只通过升降桥爬升 20 米进入高架运河。

![Figure 22](./images/figure-22.jpg)
*Teddy
@teddyaisi
·
12月17日
用 GPT-6.3-Astra 尝试一些新玩法。

我在 Mac 上用纯 C++ 代码和自研 Metal 光线追踪器构建并打磨了整座海港。（无游戏引擎）

海滨小镇的午后，船只升上 20 米高空驶入架空运河。

4K。请开声音 🔉
16
27
324*

从他在原帖下的回复中可以看到硬核参数：

- **2,060 万个三角面**，零导入模型、零导入贴图
- 在 Metal 中以 **4K 离线光追**渲染，每帧每像素 48 次采样（48 spp）
- 每一帧独立渲染，再通过一个由深度与法线引导的 36-tap 空间滤波器对间接光、粗糙反射和薄雾进行降噪
- **14 轨音效图层**全部用 Python 合成

一天之后，他又把镜头推进同一座世界里的山坡小镇：总面数达到 **3,660 万个三角面**，依旧零导入 3D 模型，总耗时约 8 小时。

![Figure 23](./images/figure-23.jpg)
*Teddy
@teddyaisi
·
21小时
用 GPT-6.3-Astra 重返同一座 C++ 海港世界，这一次从山坡小镇内部视角出发。

在 Mac 上用纯 C++ 代码与自研 Metal 光线追踪器构建并打磨。（无游戏引擎、无导入 3D 模型）

4K。请开声音 🔉
22
37
418*

留意他拆解视频中的展示顺序：先线框（wireframe），再白模（clay），最后成片（final）。这就是第 03 步的闭环多加了一个检查点。

在让 Astra 往材质上砸任何采样数之前，务必先让它渲染白模通道并确认形体过关。

> 提示词：无引擎纯 C++ 电影短片

```python
Build a [SECONDS]-second film of [SCENE] in plain C++17 with no game
engine and no imported models or textures. Everything is code.

- Write the renderer yourself: a path tracer with a BVH, [SPP] samples
  per pixel, a depth+normal-guided denoise on indirect light only.
- Render in three passes and stop after each to look at the frames:
  wireframe (layout and scale), clay (shapes and light), final.
- Keep every timing in one TIMELINE struct, every look parameter in
  one place, and seed all randomness so one t always gives one frame.
- Render [W]x[H] frames to /renders, encode with FFmpeg, then review
  picture and sound frame by frame as a separate critic. Fix and re-render
  only the shots that fail.
- Report: triangle count, seconds per frame, the 3 frames you're least
  sure about, and the build + render commands.
```

12 套可直接复用的 Blender、Unreal 与 Three.js 场景提示词

前 6 套是上述一线创作者的真实原版提示词，后 6 套是我提炼他们成功规律后整理的模板。

**1 · 开放世界赛车（两步提示词之第一步）**

```python
Build a photorealistic AAA open-world racing game inspired by Forza
Horizon, using Blender, Three.js and WebGPU. Create a densely detailed
Japanese metropolis with realistic architecture, animated crowds, dynamic
traffic, Japanese storefronts, and fully modeled, drivable sports cars.
Implement realistic vehicle physics, drifting, suspension, collisions,
engine audio, racing AI, dynamic weather, wet asphalt, physically accurate
reflections, volumetric clouds, cinematic lighting, and rain particles.
Include a smooth third-person chase camera, minimap, speedometer, racing
objectives, and free-roam exploration. Prioritize breathtaking visual
fidelity, immersive environmental detail, responsive controls, and smooth
60+ FPS performance. Build everything from scratch without external assets,
and continuously test and refine until it looks and feels like a genuine
AAA racing game.
```

**2 · AAA 级精细打磨通道（两步提示词之第二步）**

```python
Perform an extensive AAA-quality polishing pass. Replace every placeholder
with highly detailed, custom-built Blender models, including vehicles,
animated characters, buildings, and environmental props.

Transform the world into a breathtaking dystopian cyberpunk metropolis where
advanced technology merges seamlessly with lush nature. Introduce massive
robotic dragons flying above the city, autonomous robots, wildlife,
waterfalls, rivers, dense vegetation, and spectacular natural landscapes.

Leverage the most sophisticated capabilities of Blender, Three.js, WebGPU,
procedural generation, PBR materials, volumetric effects, advanced lighting,
reflections, physics, and animation.

Build everything from scratch without external assets. Take as much time as
necessary, even several hours, continuously testing, iterating, and refining
every detail. Prioritize photorealism, environmental density, immersion,
cinematic visual fidelity, and smooth performance. Do not settle for
shortcuts or unfinished placeholders.
```

**3 · 带 C++ 路径追踪器的自研渲染引擎**

```python
Build a photorealistic, playable first-person browser experience from
scratch in an empty repository. Work entirely clean-room, without inspecting
other projects.

## Art Direction
Create a hauntingly beautiful, abandoned railway terminal reclaimed by
nature years after humanity disappeared. Capture the loneliness of I Am
Legend. Golden morning sunlight through broken glass, overgrown vegetation,
rusted trains, wet surfaces, suspended dust and subtle traces of former
human life. Prioritize photographic realism, environmental storytelling and
cinematic composition from every walkable angle.

## Technical Architecture
- Three.js r185 and WebGL 2 as the foundation for a custom rendering engine.
- Seeded procedural geometry, spatial batching, collision and worker-based
  debris distribution.
- Original image-generated photorealistic textures, custom GLSL materials,
  micro-normals, roughness, weathering and wetness.
- Implement a custom offline C++ path tracer with BVH acceleration, 768
  samples per texel and 5 diffuse bounces. Generate irradiance lightmaps and
  directional volumetric probes from the same scene definition used by the
  renderer.
- Combine baked GI with real-time sunlight, filtered soft shadows, SSAO,
  ray-marched volumetric lighting and planar reflections.
- Temporal accumulation, adaptive exposure, bloom, cinematic color grading
  and optional WebGPU HDR output.
- Physically grounded first-person movement with subtle bodycam inertia,
  head motion and lens distortion.

## Production
Generate an original visual target first. Build the environment in modular
layers, capture actual gameplay at eye height, compare against the target
and iterate aggressively. Target native 4K rendering and 60 FPS at 1080p on
Apple Silicon. Measure real performance. Deliver a clean, documented
repository with reproducible lighting and asset pipelines, offline tests and
a 20-second cinematic 4K gameplay trailer. No pre-rendered backgrounds, fake
gameplay or flashlight-dependent lighting. Let the world itself be the
spectacle.
```

![Figure 24](./images/figure-24.jpg)
*Max7
@max7dev
·
12月12日
等着看 Astra 6.3 在车站里留下悬在半空的惊艳细节吧

用 Devin + Astra 6.3 在 Three.js 上搭了我自己的渲染引擎。
在我的 M5 Pro 上，Chrome 里 1080p 高画质能稳跑 60 fps。
37
98
2,531*

**4 · 引爆这波浪潮的可漫游废弃泳池**

```python
Build me the most photorealistic first-person experience you can get
running in a browser. I want to see how far we can push a custom global
illumination system with HDR in a custom made engine that run in the
browser.

I'm imagining an abandoned municipal swimming pool. It's been empty for
years. Broken tiles, graffiti, a little water left in the deep end, traces
of people who've been living there. It's filthy. But outside it's a
beautiful sunny day, late in the afternoon. Low sunlight comes through the
broken windows and holes in the roof. I want to see it hit the wet tiles
and light up a wall the sun never touches.

I want to feel like I'm walking through this place with a body camera. Let
me walk right up to things, look down at my feet and turn around. The view
back into the room should be just as convincing as the opening shot.

Study real photos for scale, materials and light. Build the scene in code.
Work out what you can bake ahead of time and what needs to react as I move.

Start with one room. Give me a local link as soon as I can walk around.
```

**5 · 回放锁定光照对照测试**

```python
Build a playable Three.js scene where a zombie grabs my shoulder. Run the
simulation at 120 Hz. Save the initial state and seed. Log inputs, camera
pose and FOV per tick.

Replay from the same state in daylight and on a rainy night. Give rain its
own random stream. Find the first tick his hand touches my shoulder in
daylight. Pause both takes there and show them side by side.
```

**6 · 一气呵成交付游戏 + 宣传预告片**

```python
Run the game and export the completed replay yourself. Capture exactly
2,400 frames at a fixed 60 fps for 40 seconds at 1920 × 1080. Include
original synchronized sound design. Keep the video free of menus, cursors
and browser chrome. Encode a high-quality H.264 MP4 with yuv420p, AAC audio
and fast start using FFmpeg. Check the duration, frame count and audio with
ffprobe. Watch the rail catch, shortcut and finish at full speed. Fix any
clipping, missed cues or unreadable action and render again if needed.
Report the verified MP4 path and how to play.
```

**7 · 场景 Brief 撰写助手**（打开 Codex 前先发给 Gemini 4 Neon）

```python
I'm about to brief a 3D coding agent on a multi-hour scene. Brainstorm five
visually striking real places that play to procedural 3D: dense physical
texture, one strong light source, something that moves. When I pick one,
write a 150-word brief in the vocabulary of an architect, a cinematographer
and a naturalist who have stood there: materials, wear, light direction and
color temperature, where the camera person stands, what happens in front of
them. No shader names, no code, no polygon counts.
```

**8 · 限时持久场景构建模板**

```python
Build a 45-second native 4K continuous-shot 3D scene in Three.js + WebGPU +
TSL, pure procedural code, no imported models. [2–3 sentences: exact place,
time of day, where the camera person stands, the physical event and its
aftermath, in real domain vocabulary.] Everything lives in true meter-scale
3D driven by deterministic time t, with stereo sound synthesized from the
scene's motion. Research references, model, light, render multi-timestamp
stills, harshly critique anything that looks CG, fix it, repeat. You have 3
hours in Persistent mode. Share blockout stills as soon as the scene runs.
```

**9 · 猎杀 CG 破绽专项检查**

```python
Pause new features. Render the 6 proof stills at 4K and list every CG
giveaway you can find: floating objects, repeating textures, perfect edges,
uniform roughness, light with no second bounce, scale errors. Rank them by
how much they break the illusion, fix the top five, re-render the same
frames and show me before and after side by side.
```

**10 · 构图优先于 Shader**

```python
Keep every asset and light. Move the camera to where a real person would
stand: eye height 1.6 m, something dark and close in the foreground, the
subject in the middle distance. Pull back half a step and trace where light
lands on a second surface. Give me three framings as stills before you
change any material.
```

**11 · 用 Skill 打造动漫小镇**（Amir 的 README 示范 Brief）

```python
Use $anime-game-builder in my existing Unity project.
Make a five-minute mystery set at a hillside laundromat after a summer
storm. A school uniform in the dryer is still getting wetter.
Let me walk from a bus stop to the shop, investigate the dryer and
change something I can spot on the walk back.
Show me the first playable shot before expanding the neighborhood.
```

**12 · 打包发布**（任意浏览器项目的最后一轮指令）

```python
Package the build as one offline HTML file under 15 MB plus a static-site
folder. Add a 20-second trailer rendered from a recorded run, a README with
controls, GPU requirements and how to rebuild, and a tests folder that
checks deterministic replay. Measure fps at 1080p on this machine and write
the number in the README. Don't claim anything you didn't measure.
```

你的第一个晚上：2 小时跑通一个 Persistent 场景

1. 按第 01 步装好工具套件并开启 Persistent 模式（20 分钟）
2. 在测试立方体上跑一遍第 03 步的测试框架提示词，确认能产出 6 张静帧和 1 个 MP4（15 分钟）
3. 用提示词 7 让 Gemini 4 Neon 构思 5 个实景地点，挑出你最喜欢的一个（10 分钟）
4. 把限时模板（提示词 8）改成“2 hours”粘贴进 Codex，按下 `∞`（5 分钟）
5. 第 20 分钟时打开本地链接，发一条关于构图的导演笔记（5 分钟）
6. 去吃顿饭。回来后跑一次提示词 9 查杀 CG 破绽，再让它收尾完成
7. 下个周末：把核心主角道具迁进 Blender（第 06 步），或者把整套场景搬进 Unreal（第 08 步）

结语：

瓶颈已经从“手”转移到了“眼睛”。

一周之前，做一个写实场景意味着数月建模加上昂贵的付费资产包。现在，它变成了一个装着纯文本文件的目录、一套会自动截屏的测试框架，以及一个在画面看起来像实拍之前绝不停手的模型。

信息流里跑赢所有人的创作者，靠的并不是写了多高深的 Shader 代码。他们只是写了更好的外景勘景笔记、设定好倒计时时钟，并像电影导演一样按节点检视纠偏。

Astra 负责构建世界。Blender 和 Unreal 负责扛起重型管线。而你，决定什么才算“真实”。

---

## 第三部分：评论区总结内容

### 1. 元信息与采样说明

- **原帖链接**：https://x.com/0xMovez/status/2133949526553567667
- **作者**：Movez（`@0xMovez`）
- **采样视图**：相关（Relevance）0 条 + 最近（Recency）0 条
- **去重有效评论数**：0 条（未触达 100 条上限）
- **评论时间跨度（UTC）**：暂无

### 2. 总体概览与情绪分布

截至抓取时，原帖评论区暂无公开评论（0 条实质讨论、0 条简短互动、0 条 AI Bot 召唤、0 条原作者回复、0 条广告引流）。

```mermaid
flowchart LR
  Total["抓取去重总计: 0 条"] --> Human["实质讨论: 0"]
  Total --> Short["简短互动: 0"]
  Total --> Author["原作者回复: 0"]
  Total --> Bot["AI Bot 召唤: 0"]
  Total --> Spam["已剔除广告: 0"]
```

> **一句话核心结论**：抓取时原帖评论区暂无公开讨论，文章本身已系统汇编了 GPT-6.3 Astra 发布周 30 余个一线创作者的实测案例、工具栈与 12 套可直接复用的提示词。
