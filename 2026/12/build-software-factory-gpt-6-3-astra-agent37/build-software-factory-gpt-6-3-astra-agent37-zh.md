# 如何用 GPT-6.3 Astra 和 Agent37 一夜搭起软件工厂（完整指南）（概要总结 · 全文翻译 · 评论洞察）

> **英文原标题**：How to Build a Software Factory with GPT-6.3 Astra and agent37 overnight ( Full-course )
> **作者**：Movez (`@0xMovez`)
> **发布时间**：2026-12-17T14:13:31.000Z
> **原文链接**：https://x.com/0xMovez/status/2133566261262995619
> **配套本地文件**：[英文原稿](./build-software-factory-gpt-6-3-astra-agent37.md) ｜ [独立评论区报告](./comments-summary.md)

![Cover](./images/cover.jpg)

---

## 第一部分：整篇文章概要总结

### 1.1 一句话定位

一篇面向个人开发者与小团队的“过夜无人值守软件工厂”实战手册：以 **GPT-6.3 Astra**（特别是 Persistent 模式）作为大脑，搭配 **Agent37**（云端常驻 Codex 沙盒）和一段**纯代码、不思考只计数的调度脚本 `night.js`**，把软件开发拆解为“晚间写工单 → 夜间自动执行与验收 → 早晨审 PR 合并”的闭环流水线。

### 1.2 核心观点

1. **软件工厂不是模型本身，而是三件“无聊”的基础设施**：一份写清楚边界的**工单队列（queue）**、一台合上笔记本也不休眠的**常驻机器（floor）**，以及不需要你在场就能说“不”的**硬性门禁（gates）**。
2. **同一个模型，成败全看“边界”**：Claire Vo 让 GPT-6.3 Astra 在 Persistent 模式下跑了 12 小时，依托明确目标与测试套件删掉 25 万行代码；而 Armin Ronacher 给同一个模型一个开放式单提示词、无队列、无门禁、无止损规则，连跑 35 小时、79 次提交、烧掉约 1,200 美元 API 却毫无产出。
3. **单一模型分工 + 哑脚本托底**：用 GPT-6.3 Astra 担任全部三个角色（工头 Persistent、执行员 medium、审查员 low），初期减少多模型故障点；所有硬性约束（并发数、时长、重试、diff 行数、退出码校验、停派时间）全部交由纯代码 `night.js` 执行——**凡是模型能靠嘴说服你绕过的门禁，都不是真正的门禁**。
4. **独立上下文审查与机械化选优**：审查员必须在**全新 fork** 上运行，只看工单与 diff，看不到执行员的推理过程，防止继承盲区；难题采用 `best-of-3`（fork 出三个副本，强制走不同实现路线），按“测试通过 → 净 diff 更小 → 测试耗时更短”机械决胜，绝不让 AI 凭“品味”打分。
5. **向 OpenAI 官方团队偷师提示词哲学**：删掉为旧模型写的“保姆式”指令，把 `AGENTS.md` 控制在约 100 行做成“地图”而非“说明书”；任务只写**结果、约束、验收方式**与**明确时间预算**；善用**中途转向（steer）**与**子 Agent 分治**。

### 1.3 方法论

```mermaid
flowchart TD
    Q["晚间：编写 night/queue.md<br/>（4 必填项：结果/约束/验收/预算）"] --> C1["22:30 Cron 唤醒<br/>或终端 /persistent 启动"]
    C1 --> F["工头 Foreman<br/>（Astra Persistent 模式）<br/>读队列 → 写简报 → 调脚本"]
    F --> N["调度器 night.js（纯代码）<br/>控制并发/时长/重试/diff/06:30 停派"]
    N --> W1["普通工单：单沙盒 Worker<br/>（Astra medium，预热快照 + 白名单网络）"]
    N --> W3["难题：best-of-3 Fork × 3<br/>（3 种不同路线；涉库则配 Neon 分支）"]
    W1 --> G1["门禁 1 & 2（代码 exec 执行）<br/>verify 退出码=0 + diff 预算与路径检查"]
    W3 --> S["机械选优：绿灯 → 最小 diff → 最快测试"]
    S --> G1
    G1 -- "失败超限（3次/90分/06:30）" --> P["挂起 Parked<br/>写入 NOTES.md & questions.md"]
    G1 -- "通过" --> R["门禁 3：独立 Fork 审查员<br/>（Astra low，仅看工单+diff）"]
    R -- "FAIL（≤2轮）" --> W1
    R -- "FAIL 超限" --> P
    R -- "PASS" --> PR["提 PR + 写入 ledger.jsonl<br/>销毁 Worker 沙盒"]
    P --> M["07:00 Cron 生成晨报（≤25行）<br/>07:30 推送至手机（Slack/Gmail/Notion）"]
    PR --> M
```

| 角色 / 组件 | 驱动方式 | 核心职责 | 关键约束 / 边界 |
| :--- | :--- | :--- | :--- |
| **工头（Foreman）** | GPT-6.3 Astra（Persistent / Cron） | 读队列、写任务简报、触发 `night.js`、汇总挂起问题、写晨报 | 绝不直接改业务代码、绝不改 `CAPS`、只信退出码与账本 |
| **执行员（Worker）** | GPT-6.3 Astra（`medium`） | 领 1 张工单，在独立沙盒的 `night/T-<id>` 分支循环修改与自测 | 最多 3 轮自修、卡住 20 分钟必须写 `NOTES.md` 停手 |
| **审查员（Reviewer）** | GPT-6.3 Astra（`low`） | 在已完工沙盒的**全新 fork** 上盲审 diff，输出 `PASS` / `FAIL` | 绝不看执行员聊天记录；最多 2 轮打回 |
| **调度脚本（`night.js`）** | 纯代码（Node.js） | 创建/唤醒沙盒、流式派单、外部 `exec` 验收、写 `ledger.jsonl` | 硬编码 `CAPS`（默认 6 并发、90 分钟、1500 行 diff、06:30 停派） |
| **厂房底座（Agent37）** | 云端托管 Codex + gVisor 沙盒 | 常驻实例、预热快照、定时 Cron、磁盘 fork、网络白名单 | 沙盒仅放行 GitHub / OpenAI / Agent37（HTTPS 443），零生产密钥 |

### 1.4 关键启示与实操避坑

1. **首夜只写 5 张小单，别写 20 张**：先手工把每条 `verify` 命令跑通一遍，第二天细读 5 个 PR 带来的经验远胜盲目拉满 20 个并发。
2. **注意模型 Token 账单，而非只看沙盒算力**：原文导言提到会给出“一晚的真实账单”，但正文实际并未列出 Token 明细，仅在结尾称平台账单“按美分计”。高并发跑 Astra（尤其 Persistent 模式和单票消耗翻三倍的 `best-of-3`）真正的大头在模型 Token——务必在 OpenAI 后台设硬性消费上限。
3. **Agent37 是方案示例而非唯一绑定**：全文带有较强的 Agent37 生态导流色彩，但其核心架构（工单队列 + 常驻主机 + 隔离容器/worktree + 外部 `exec` 门禁 + Cron）完全可迁移至自建 VPS、Mac mini 集群或 Docker 环境。
4. **原文两处小瑕疵提醒**：
   - 第 07 节原本展示 `exec` 外部验收命令的代码块，在原帖中疑似作者粘贴失误，重复贴入了本节标题与导语文字（译文已加译注标明，未自行编造命令）。
   - 第 08 节末尾残留了一处草稿占位符 `**Insert image: fig-morning.png**`。
5. **善用“中途停手写笔记”与“防呆熔断”**：在 `night.js` 顶部检查 `STOP` 文件，确保在手机上建一个文件就能一键关停整座工厂；同时把一个带着清晰 `NOTES.md` 主动挂起的工单视为胜利，而不是任由模型在凌晨 4 点篡改测试敷衍过关。

---

## 第二部分：文章中文全文翻译

# 如何用 GPT-6.3 Astra 和 Agent37 一夜搭起软件工厂（完整课程）

**GPT-6.3 Astra 是第一个你真的可以放心留它独自干一晚上的模型，但 99% 的人依然在聊天窗口里像看护婴儿一样盯着它直到凌晨两点**

- 其中一半人敲下一条提示词，盯着看了二十分钟后合上笔记本电脑，直接把运行掐断了
- 另一半人打开 Persistent 模式，丢给它一句“把我的应用改得更好”，醒来后收获一堆没人要的代码 diff

OpenAI 已于 12 月 11 日发布了该模型：

![方形资料图片](./images/figure-01.jpg)
*OpenAI
@OpenAI
·
12月12日
GPT-6.3 Astra 可以端到端地构建出此前任何模型都做不到的东西。

包括这段视频。

它在编程、视觉设计和专业工作领域都树立了前沿标杆——同时也是过程中更出色的协作者。

今日起陆续推送，Plus、Pro 和 Business 用户的用量提升至原来的 3 倍……
显示更多
3,777
1.6万
9.2万*

> **在进入正题之前，欢迎关注我的 Substack 获取更多干货：** [**substack.com/@0xmovez**](https://substack.com/@0xmovez)

如果你觉得“软件工厂”是那种只有世界 500 强、配着平台工程团队、背着巨额 Kubernetes 账单才玩得起的东西，你并不孤单。我以前也是这么想的。

但实际上，软件工厂不过是三件无聊的东西：**一个写得清清楚楚的工单队列、一台在你合上笔记本后依然开着机的电脑，以及不需要你在场就能说“不”的门禁。**

模型这一环在本周被彻底解决了。Claire Vo 让 GPT-6.3 Astra 搭配 Codex Persistent 模式连续运行了 12 个小时，直接从她的代码库里削掉了 25 万行代码。

OpenAI 自家团队也在零手写代码的情况下交付了约 100 万行代码和 1,500 个已合并的 PR，依靠的正是 Codex 运行——其中有些单个任务就连续干了六个多小时。

真正依然会出岔子的，是**模型之外的一切**。

Armin Ronacher 用单条提示词跑了一个 Astra 工厂整整 35 个小时：79 次提交、大约 1,200 美元的 API 费用，用他自己的话说，**没有任何有价值的产出**。同一个模型。没有队列，没有门禁，没有止损规则。

在这篇文章里，我将向你精确展示如何搭建真正行得通的版本：

- 哪些工作适合交给夜班，哪些工作只会在黑夜里白烧钱
- 搭建在 [Agent37](https://www.agent37.com/solutions/codex-hosting) 上的厂房：一名工头、一个预热好的执行员模板、每张工单一个全新沙盒
- 能让 Astra 老实做完、而不是跑偏的工单格式
- 为工头开启 Persistent 模式，再配一个无需你动手就能准时开班的 cron
- 针对难题的 best-of-3（三选一），让你早晨在三个都能跑通的方案里挑最好的
- 用代码写死的门禁，把“35 小时灾难”扼杀在萌芽里
- 来自 OpenAI 团队关于 Astra、`AGENTS.md` 和 Agent 团队的 8 条提示词
- 早上 07:30 推送到你手机上的报告、12 条可直接复制粘贴的工厂提示词，以及跑一晚上的真实账单

只需一个晚上的搭建时间。先收藏好，你肯定会回来翻看。

### 工厂是如何运转的

一个模型，三种岗位，中间夹着一段**从不思考、只负责计数**的笨脚本。

![Figure 2](./images/figure-02.jpg)

- **GPT-6.3 Astra，Persistent 模式 —— 工头（foreman）**：读取队列、撰写任务简报、决定哪些任务跑三套方案、撰写晨报。
- **GPT-6.3 Astra，medium 强度 —— 执行员（workers）**：每人一张工单、每人一个沙盒，循环修改直到自己的测试全部通过。
- **GPT-6.3 Astra，low 强度 —— 审查员（reviewer）**：一个从未看过执行员推理过程的全新会话，专门想办法挑出 diff 的毛病。
- **`night.js` —— 纯代码**：硬性上限、通过 `exec` 跑测试、diff 预算、流水账本（ledger）、停班时间。
- **[Agent37](https://www.agent37.com/docs/agents-api/codex.md) —— 厂房底座（the floor）**：运行在常驻实例上的 Codex、能唤醒休眠机器的 cron、用于 best-of-3 的实例 fork。

为什么要让同一个模型坐满所有席位？因为 Astra 终于在每个位置上都扛得住了。Shinsuke Kagawa 把他原本的“廉价模型路由”全面换成了 Astra——设计用 `medium`，日常任务和审查用 `low`。

Theo 把“编排能力（Orchestration）”也放进了它“世界级水准”的清单里：

![Figure 3](./images/figure-03.jpg)
*Theo - t3.gg
@theo
·
12月12日
GPT-6.3 Astra 在以下方面达到世界级水准：
- 连贯性（Coherence）
- 设计（Design）
- 3D
- 架构（Architecture）
- 游戏开发（Game dev）
- 编排（Orchestration）
- 协作体验极佳

我真不知道他们是怎么在这么短时间内实现如此疯狂的飞跃的，但我向各位保证，他们做到了。

现在唯一用 Neon 的理由就是追求极致性能
显示更多
引用
Theo - t3.gg
@theo
·
12月12日
GPT-6.3 Astra 是迄今为止最强的模型。它修好了我之前所有的槽点，也把我的大脑干宕机了。
161
197
4,398*

你当然依然可以把 Opus 5.5 或 Gemini 4 Neon 放到审查员的位置上提供第二意见。但起步阶段先用一个模型——凌晨 3 点的时候，活动部件越少越好。

### **01. 挑选适合夜班的工作**

工厂的产出上限，完全取决于你喂给它的工单质量。夜班工作只有一条铁律：**范围清晰、耗时够长、且机器能自动验证结果。**

OpenAI 在发布帖里说得很直白：用 Persistent 模式来迁移大型代码库、模拟数千种用户使用你应用的方式，或者接手那些你平时得熬通宵去写提示词的项目。

![Figure 4](./images/figure-04.jpg)

> **优质的夜班工单：**

- 带有测试套件的迁移任务：JS 迁往严格模式 TypeScript、ORM 升级、框架大版本升级
- 在测试套件通过的保护下删除死代码和第三方供应商依赖（Claire 的 25 万行代码，以及她大约 6 小时替换掉 1.6 万美元 SaaS 的案例）
- 为单个模块补齐测试，并给出明确要达到的覆盖率数字
- 每条 Bug 都附带可复现步骤的缺陷队列
- 依照成文规范进行的文档修剪与小型重构——也就是 OpenAI 在后台运行的“垃圾回收（garbage collection）”Agent

> **糟糕的夜班工单：**

- “优化新手引导”：没有终点线，模型就会自己编造一条
- 任何做到一半需要做产品决策的任务
- 任何触及生产数据、支付或密钥的任务

Claire Vo 的那次运行就是优质夜班工单的典范：一个清晰的目标、一套用来验收的测试、12 个小时。

![Figure 5](./images/figure-05.jpg)
*claire vo 🖤
@clairevo
·
12月12日
回复 
@clairevo
是的，我当然也干了*真正*的工程活，包括让 gpt-6.3 + codex persistent 模式连跑 12 小时，从我的代码库里削掉了 25 万行代码
4
79*

Armin 的运行则是这里的反面教材。一个开放式目标连跑 35 小时，模型之所以一直干下去，仅仅因为没有任何东西叫它停下来。

任务名称逐渐漂移成了类似 `8b2c2b2b checkpoint1` 这样的字符串。它失败不是因为 Astra 弱，而是因为这项工作没有边界。

![Figure 6](./images/figure-06.jpg)

> **你的时间窗口：**

- **22:30**：夜班开始，由 cron 触发，而不是由你的笔记本触发
- **06:30**：停止派发新任务，正在运行的工单完成或挂起
- **07:00**：生成晨报
- **07:30**：送到你的手机上

开发者们其实早就在这样工作了。在 Theo 自己公布的 T3 Code 遥测数据中，他的请求高峰出现在太平洋时间午夜到凌晨 4 点之间，6,786 个委派给 Agent 的任务中有 97.5% 成功完成。

夜晚，本就是 Agent 干活的时间。

### **02. 在 Agent37 上搭建工厂**

夜班需要一台不会跟着你一起睡着的电脑。你的笔记本不是好地方：一合上盖子，运行就跟着挂了。

[Agent37](https://www.agent37.com/solutions/codex-hosting) 在独立的常驻实例上运行 Codex，登录的是你自己的 OpenAI 账号。每个实例都有自己独立的磁盘、独立的 URL 和浏览器内终端，并且按分钟计费。

![Figure 7](./images/figure-07.jpg)

![Figure 8](./images/figure-08.png)

> **机器 1 · 工头（the foreman）：**

一个可以连续存活数周的 `agent37-codex` 实例。它上面存放着任务队列、流水账本和调度脚本。

```bash
# 工头：使用你自己的 OpenAI Key 运行 Codex
curl -X POST https://api.agent37.com/v1/instances \
  -H "Authorization: Bearer $AGENT37_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "template": "agent37-codex", "name": "foreman",
        "env": { "OPENAI_API_KEY": "sk-...", "AGENT37_API_KEY": "sk_live_...",
                 "GH_TOKEN": "ghp_..." } }'
```

为模型付费有两种方式。传入 `OPENAI_API_KEY`，每一个 token 都按 API 计费。

或者打开 7681 端口的终端，运行 `codex login --device-auth` 使用你的 ChatGPT 订阅套餐——目前 Plus、Pro 和 Business 套餐给到的 Astra 用量是 6.2 的 3 倍。

每个实例只能二选一：设备登录会自动注销 API key。

> **机器 2 · 执行员模板（the worker template）：**

执行员应该“预热”启动：仓库已克隆、依赖已安装、测试套件已提前跑过一遍。由于 Agent37 不能直接给它自带的 Agent 模板打快照，你可以在 Codex 基础镜像之上构建一个属于自己的小镜像：

```dockerfile
# Dockerfile.worker
FROM ghcr.io/agent37-platform/codex-base:latest
RUN git clone https://github.com/you/app /workspace/app \
 && cd /workspace/app && npm ci && npm test -- --passWithNoTests || true
COPY AGENTS.md /workspace/app/AGENTS.md
```

将其注册为工作区模板（workspace template），启动一个实例，等它完成首次安装，然后给这个实例打快照。这样你今晚创建的每一个执行员，一开机磁盘里就什么都准备好了：

```bash
# 将预热好的执行员打快照存为模板
curl -X POST https://api.agent37.com/v1/instances/$WARM_ID/snapshot \
  -H "Authorization: Bearer $AGENT37_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "name": "night-worker", "description": "app cloned, deps installed, tests green" }'
```

![Figure 9](./images/figure-09.jpg)

每当 `main` 分支变动较大时，用同一个名字重新打一次快照即可。模板会生成新的修订版本，而旧版本依然可以通过 `night-worker@3` 固定引用。

> **限制网络访问：**

每个标准实例都运行在 gVisor 之下，拥有独立的文件系统，你可以把它的外网访问收紧到一个白名单里。执行员只需要访问 GitHub、OpenAI 和 Agent37 自己的 API，其余一概不需要。

![Figure 10](./images/figure-10.jpg)

```bash
# 每个执行员：只允许访问 GitHub、模型 API 和 Agent37，其余一律禁止
curl -X PATCH https://api.agent37.com/v1/instances/$WORKER \
  -H "Authorization: Bearer $AGENT37_API_KEY" -H "Content-Type: application/json" \
  -d '{ "network": { "allow": ["github.com", "api.openai.com", "api.agent37.com"] } }'
```

白名单覆盖 443 端口的 HTTPS 流量，最多支持 100 条。务必在列表里保留 [api.agent37.com](https://api.agent37.com/)，否则执行员无法回报状态。

这座厂房里绝对不要放任何生产环境密钥。**连不上生产环境的执行员，凌晨 3 点也就搞不坏生产环境。**

### **03. 编写工单与 `AGENTS.md`**

当一个目标由三部分组成时，Astra 的表现最好。OpenAI 官方的 Persistent 模式指南使用的也是同样的结构：**结果（outcome）、约束（constraints）、验收（verification）**。

因此，`night/queue.md` 里的每张工单都包含四个必填字段，缺少任何一个都会被调度器拒收：

```markdown
## T-14 · Migrate billing/ to strict TypeScript
outcome:      every file in src/billing is .ts, "strict": true passes
constraints:  no `any`, no `@ts-ignore`, don't touch src/api or migrations/
verify:       npm run typecheck && npm test -- billing
budget:       90 min · 1 attempt · diff ≤ 1,500 lines
mode:         single            # 难题可改为 best-of-3
```

![Figure 11](./images/figure-11.jpg)

> **为什么这四个字段如此重要：**

- **`outcome`（结果）**：告诉执行员“完成”长什么样，避免它自己编造终点线
- **`constraints`（约束）**：画好围栏——哪些文件绝不能碰、哪些写法绝不能用
- **`verify`（验收）**：是一条命令，而不是一句主观评价。由代码来跑它，而不是让模型自己说
- **`budget`（预算）**：限定时间、尝试次数和 diff 大小。正是它阻止了“35 小时跑飞”

> **`AGENTS.md` 是地图，不是操作手册：**

OpenAI 的 harness 团队把他们的 `AGENTS.md` 控制在 100 行左右，指向一个作为真正事实来源（system of record）的 `docs/` 文件夹。

他们的原话是：**给 Codex 一张地图，而不是一本 1,000 页的说明书。**

```markdown
# AGENTS.md（夜班部分）
- Run `npm run verify` before you say done. It must exit 0.
- One ticket = one branch = one PR. Branch name: night/T-<id>.
- Never edit files listed under constraints. Ask in NOTES.md instead.
- If you're stuck for 20 minutes, write what you tried to NOTES.md and stop.
- Architecture: docs/architecture.md · Conventions: docs/style.md
```

> **译文参考**：
> - 声明完成前必须运行 `npm run verify`，且退出码必须为 0。
> - 一张工单 = 一个分支 = 一个 PR，分支名：`night/T-<id>`。
> - 绝不要修改 `constraints` 中列出的文件，有需要请在 `NOTES.md` 中提问。
> - 如果卡住超过 20 分钟，把你尝试过的方法写进 `NOTES.md` 并停止。
> - 架构文档：`docs/architecture.md` · 编码规范：`docs/style.md`。

“停手并写笔记”这一行比看上去重要得多。**一个带着清晰笔记把工单挂起的执行员，是一场胜利；一个凌晨 4 点靠投机取巧绕过测试的执行员，只会换来一次回滚（revert）。**

第一晚写五张工单就行，别写二十张。仔细读完五个 PR，你能学到更多东西。

### **04. 用 Persistent 模式启动工头**

Persistent 模式正是让 GPT-6.3 Astra 成为“工头”而不是“聊天机器人”的关键。它可以针对同一个请求连续工作数小时甚至超过一天，而且**在两次检查之间等待的时间不消耗任何模型 token**。

![方形资料图片](./images/figure-12.jpg)
*OpenAI Developers
@OpenAIDevs
·
12月12日
回复 
@OpenAIDevs
借助 Codex 和 API 中全新的 persistent 模式，你可以设定截止时间，或者让 GPT-6.3 Astra 不间断地工作直到任务完成。

用它来迁移大型代码库、模拟数千种用户使用你应用的方式，或者接手那些你平时得熬通宵去干的项目……
显示更多
51
74
748*

> **方案 A · 在工头终端里开启 Persistent 模式**

从 Agent37 打开工头的终端（指向 7681 端口的签名 URL），在 `tmux` 里启动 Codex，选择 GPT-6.3 Astra 并输入 `/persistent`。然后把整个夜班作为一个单一目标交给它。

![Figure 13](./images/figure-13.jpg)

OpenAI Codex 团队的 Eric Provencher 在发布日说得很简明：Persistent 模式取代了 goal 模式，而且面对开放式任务时，它可以无限期地一直工作下去。

这正是为什么工单必须有边界。

![Figure 14](./images/figure-14.jpg)
*eric provencher
@pvncher
·
12月12日
在用 Astra 6.3 尝试 persistent 模式之前，先读一下这篇！它是一种取代 goal 模式的全新工作方式，面对开放式任务时它可以无限期地持续运行！

把它用在你最有野心或最有创意的任务上吧！
Long-running work | ChatGPT Learn
来自 learn.chatgpt.com
36
104
1,104*

关掉浏览器标签页去睡觉吧。会话活在云端实例里，而不是你的笔记本里——这就是“厂房”的全部意义。

Persistent 模式开启期间，推理强度（reasoning effort）会保持固定，而且一次 persistent 运行消耗的 token 可能远高于普通对话轮次。

把它留给工头。执行员用 `medium` 即可。

> **方案 B · 用 cron 定时启动夜班：**

Agent37 的 cron 会按计划向实例发送一条消息，如果实例处于休眠状态会自动唤醒它，并在一个全新会话中执行这一轮任务。

这样无论你记不记得，每个工作日晚上 22:30 夜班都会准时开工。

```bash
# 周一至周五 22:30（基辅时间）：启动夜班
curl -X POST https://api.agent37.com/v1/instances/$FOREMAN/crons \
  -H "Authorization: Bearer $AGENT37_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "name": "night shift", "agent": "codex",
        "schedule": "30 22 * * 1-5", "timezone": "Europe/Kyiv",
        "prompt": "Start the night shift. Read night/FOREMAN.md and follow it until 06:30." }'
```

![Figure 15](./images/figure-15.jpg)

cron 触发的轮次会按你设定的推理强度运行，而不是 Persistent 模式。对于常规夜班这完全够用：工头的工作只是启动执行员并盯着它们，真正负责计数的是 `night.js`。

> **在 Agent37 上 · 工头还能自己给自己排期：**

每个 Agent37 的 Agent 镜像都内置了 `agent37 cron` CLI，直接使用实例自身的凭据。只要让工头把明天的晨报加进定时任务，它就会自己办妥：

```bash
agent37 cron add --schedule "0 7 * * 1-5" --timezone Europe/Kyiv \
  --prompt "Write the morning report from night/ledger.jsonl. Follow night/REPORT.md."
```

错过的时间窗口会被直接跳过，绝不会补跑；已停止的实例也会保持停止状态。因此“停掉工厂”只需要一次调用，定时任务绝不会把它擅自撤销。

一次走对路的 persistent 运行能做出什么？Thomas Ricouard 几乎凭单次 persistent 运行就一次性（one shot）做出了一个接入实时数据的 1:1 巴黎地铁模拟器：

![Figure 16](./images/figure-16.jpg)
*Thomas Ricouard
@Dimillian
·
12月12日
我最喜欢的 GPT-6.3 Astra 新 persistent 模式演示大概是 Paris Métro——一个接入实时数据的 1:1 巴黎地铁模拟器！你既可以当乘客，也可以亲自开列车！这几乎是靠一次 persistent 运行直接做出来的。

…
https://metro-paris-simulator.openai.chatgpt.site
68
188
1,466*

### **05. 给每张工单一个独立沙盒**

**一张工单、一个沙盒、一个分支。**执行员之间绝不共享磁盘，所以两张工单绝不会踩坏彼此的 `node_modules`，也不会撞上对方写了一半的文件。

调度器只是跑在工头机器上的一段纯代码。模型决定**派什么**，代码负责**怎么派**。

```javascript
// night.js · 派发单张工单
const A37 = "https://api.agent37.com/v1";
const H = { Authorization: `Bearer ${process.env.AGENT37_API_KEY}`, "Content-Type": "application/json" };

async function startWorker(t) {
  const box = await (await fetch(`${A37}/instances`, { method: "POST", headers: H,
    body: JSON.stringify({ template: "night-worker", name: `night ${t.id}`,
      env: { OPENAI_API_KEY: process.env.OPENAI_API_KEY, GH_TOKEN: process.env.GH_TOKEN },
      metadata: { ticket: t.id, night: today() } }) })).json();

  await waitHealthy(box.id);                       // GET /v1/health?agent=codex
  const res = await fetch(`https://${box.id}.agent37.app/v1/responses`, { method: "POST",
    headers: { "X-Agent37-Key": process.env.AGENT37_API_KEY, "Content-Type": "application/json" },
    body: JSON.stringify({ input: brief(t), model: "gpt-6.3-astra",
      reasoning_effort: "medium", stream: true }) });
  return { box: box.id, session: await firstSessionId(res) }; // 读到 response.created 后即可关闭流
}
```

调度器关闭流连接后，这一轮任务依然会在执行员上继续运行。通过 `GET /v1/sessions/{id}` 跟踪进度：只要 `active_response_id` 还有值，说明执行员正在忙。

当它变成 `null` 时，最后一条消息就是它的回复结果。

![Figure 17](./images/figure-17.jpg)

> **把上限写死在代码里：**

```javascript
const CAPS = {
  parallel: 6,              // 同时运行的执行员数量
  ticketMinutes: 90,        // 单次尝试的挂钟超时（分钟）
  tries: 3,                 // 挂起前的“测试-修复”循环次数
  diffLines: 1500,          // 每个 PR 的净增减行数上限
  reviewRounds: 2,          // 审查 FAIL → 修复 → FAIL → 挂起
  stopAt: "06:30",          // 此时间后不再派发新工单
};
```

Davis7 同时跑着几百个 Astra 实例，不得不为家里的机器自己写了一个负载均衡器。

你不需要几百个。一个夜班队列配六个并发执行员就绰绰有余，机器管理全部交给厂房平台就行：

![Figure 18](./images/figure-18.jpg)
*Ben Davis
@davis7
·
12月12日
回复 
@davis7
一套用来给家里服务器上所有机器做负载均衡的系统，好让我能在同时跑着几百个 6.3 实例的情况下，把所有 3D 渲染都顺利用完

7/7
16
10
535*

> **在 Agent37 上 · 不唤醒任何东西也能查看执行员：**

每个实例在 8080 端口都有文件浏览器，在 7681 端口都有终端，各自对应独立 URL。

你还可以配置 webhook，每当实例状态变化时向你的服务器发起 POST，这样调度器可以直接收到崩溃通知，而不用傻傻轮询。

![Figure 19](./images/figure-19.jpg)

### **06. 难题用三种方案并行跑**

有些工单不止一个合理答案：棘手的迁移、性能优化、数据库 schema 变更。遇到这种工单，别在晚上硬选路线——**同时跑三种，早晨起来再挑。**

Agent37 的 `fork` 会把一个实例的整块磁盘复制成新实例，拥有独立的 ID、URL 和预算。趁预热执行员空闲时把它 fork 三次，每次尝试都会从完全相同的文件状态出发。

```bash
# 从一个预热执行员 fork 出三次尝试
for n in 1 2 3; do
  curl -X POST https://api.agent37.com/v1/instances/$WORKER/fork \
    -H "Authorization: Bearer $AGENT37_API_KEY" \
    -H "Content-Type: application/json" \
    -d "{ \"name\": \"T-21 attempt $n\", \"auto_sleep\": true, \"idle_timeout_seconds\": 3600 }"
done
```

然后把同一张工单配上不同指令发给三个 fork。尝试 1 走最显而易见的路线；尝试 2 和 3 则被要求避开这条路线。同一份简报，三个真正不同的备选方案。

![Figure 20](./images/figure-20.jpg)

> **当工单涉及数据库时：**

fork 会复制磁盘，但 `DATABASE_URL` 依然指向同一个数据库。Agent37 的指南把每个 fork 都配对一个 Neon branch（数据的即时写时复制副本），这样三次尝试就能同时在三份副本上跑迁移，而你的真实数据丝毫不受影响。

三次 fork 加上三个数据库分支，大约只需要半分钟。

> **如何选出胜者：**

- `verify` 必须以 0 退出。跑红的尝试直接淘汰，写得再漂亮也没用
- 打平时，**净 diff 更小**者胜出。Earendil 的 SlopCodeBench 发现，行数膨胀是识别“AI 垃圾代码（slop）”的廉价信号
- 最后再靠**更快的测试耗时**打破平局
- 审查员只读胜出者，所以你只需付一次审查的钱，而不是三次

**千万别让模型凭“品味”选胜者。**在 Armin 那次运行的复盘文章所引用的 Earendil 测试中，AI 裁判的表现跟随机数生成器差不多。测试结果和 diff 大小听起来很无聊，但凌晨 4 点你要的就是无聊。

`best-of-3` 每晚留给一两张工单就够了，它会让那张工单的 token 账单直接翻三倍。

### **07. 用代码验收成果**

**凡是模型能靠嘴皮子说服你绕过的门禁，都不是你真正拥有的门禁。**所以工厂从不问执行员“测试全绿了吗？”，而是自己亲自跑测试。

> **在 Agent37 上 · 从执行员外部运行 `verify`：**

```text
# **07. Check the work with code**

Every gate the model can talk its way past is a gate you don't have. So the factory never asks a worker "are the tests green?". It runs the tests itself.

> **On Agent37 · run verify from outside the worker:**
>
```

> *（译注：原文此处代码块疑似作者发帖时粘贴失误，重复贴入了本节标题与导语，缺少通过 Agent37 `exec` 接口从外部执行验收命令的示例代码。）*

执行员在聊天框里想怎么说都行。**唯一算数的是 `exit_code`。**

![Figure 21](./images/figure-21.jpg)

> **四道门禁：**

1. **`verify`（验收）**：工单里的验收命令，由代码通过 `exec` 执行，必须以 0 退出
2. **`diff budget`（diff 预算）**：`git diff --shortstat main` 必须低于工单的行数预算，且 `constraints` 下的任何文件均不得变动
3. **`review`（审查）**：一个以 `low` 强度运行的全新 Astra 会话，只拿到工单和 diff，绝不给它看执行员的聊天记录，只能回答 `PASS` 或附带文件名与行号的 `FAIL`
4. **`stop rules`（止损规则）**：90 分钟、3 次尝试、2 轮审查，或到达 06:30——以先到者为准，立即带着笔记挂起工单

> **为什么要让审查员跑在 fork 上：**

把完工的执行员 fork 出来，在 fork 上开启一个新会话。审查员能看到一模一样的代码检出状态，也能运行任何命令，但它从未读过执行员的推理过程，因此不会继承执行员的盲区。审查完成后，直接删掉这个 fork。

Kagawa 发现，只要审查提示词问的是“读者在依赖这段改动时会把什么实现错”，`low` 强度的 Astra 和 `medium` 强度的 Opus 5.5 就能抓出完全相同的文档冲突。

这个提问框架已经写进了下文的审查员提示词里。

> **急停开关（kill switch）：**

```bash
# 一条调用即可停止执行员并保留其文件
curl -X POST https://api.agent37.com/v1/instances/$WORKER/stop \
  -H "Authorization: Bearer $AGENT37_API_KEY"
```

已停止的实例只收取磁盘费用，cron 也会以 `instance_stopped` 跳过它。同时在 `night.js` 顶部也加上对 `STOP` 文件的检查，这样你在手机上新建一个文件就能叫停整座工厂。

OpenAI 的系统卡（system card）对“为什么这很重要”非常坦诚：在某些评测中，6.3 更有可能无视警告继续前进，或做出超出要求范围的操作。

**门禁，就是你用来把一个持久型模型的旺盛精力牢牢锁死在工单上的方法。**

### **08. 阅读晨报**

整晚的产出是一本流水账本（ledger）：每个事件占一行，完全由代码写入。晨报是唯一由模型撰写的部分，而且它是**照着账本写，而不是凭记忆写**。

```json
{"t":"23:14","ticket":"T-14","event":"verify","exit":0,"diff":"+612 −1,880"}
{"t":"23:20","ticket":"T-14","event":"review","verdict":"PASS"}
{"t":"23:21","ticket":"T-14","event":"pr","url":"github.com/you/app/pull/412"}
{"t":"02:47","ticket":"T-19","event":"parked","reason":"tries","notes":"NOTES.md"}
```

> **在 Agent37 上 · 07:00 的 cron 负责写，你的手机负责收：**

早上的 cron 会触发一个全新的 Codex 会话，读取账本并发布一份简短报告。

通过 Agent37 的应用集成将 Slack、Gmail 或 Notion 连接到工头，平台会自动在 `~/.codex/config.toml` 中为你向 Codex 注册 Composio MCP 服务器。

![Figure 22](./images/figure-22.jpg)

按这个顺序阅读晨报：**先看挂起（parked）的工单**，因为里面装着只有你能回答的问题；**再看 diff 最大的 PR**；**最后合并那些通过验证的小型 PR**，它们是最安全的。

> **然后把机器关掉：**

- **执行员（workers）**：PR 一旦打开就删除。它们的成果现在已经躺在 git 里了
- **分叉副本（forks）**：删掉每次 `best-of-3` 中落败的那两个
- **工头（foreman）**：开启 `auto-sleep`（自动休眠），在 22:30 的 cron 唤醒它之前只付磁盘费 *（译注：原文此处末尾残留草稿占位符 `Insert image: fig-morning.png`。）*

这个闭环就是工厂。你晚上写工单，早上合代码，中间的厂房在等待期间几乎不花一分钱。

![Figure 23](./images/figure-23.jpg)

Agent37 自己的客户正在大得多的规模上运行这种模式。Freebuff 在一周内把几乎全部云端编程沙盒迁到了 Agent37；Perflo 则在没有招 DevOps 工程师的情况下，为每位客户运行一个常驻 Agent。

### 来自 OpenAI 团队的 8 条实战提示词

在你动手写自己的工厂提示词之前，先向**打造这个模型的人**偷师。在发布后的两天里，OpenAI 团队分享了他们自己究竟是如何提示 GPT-6.3 Astra 的。

该从 `AGENTS.md` 里砍掉什么、Codex 自身在遵循哪些规则、如何给它分配时间，以及如何把单次运行拆成一个 Agent 团队。

下面每一条旁边都附有来源。凡是直接引用的提示词，我都逐字保留；凡是我把技巧改写成提示词的，我也会注明。

> **1. 为 Astra 清理你的 `AGENTS.md`**

OpenAI 应用团队的 Eric 在发布日发了四条建议。第一条是大多数人都会跳过的：你的 `AGENTS.md` 里塞满了你为旧模型写的规则，而 Astra 根本不需要它们。

![Figure 24](./images/figure-24.jpg)
*eric
@ericlim
·
12月12日
充分发挥 6.3 Astra 实力的几条建议：

- 重新审视你的 AGENTS.md 和现有提示词。删除为旧模型积累的不必要指令，同时保留重要的架构约定和安全边界。

- 聚焦于期望的结果、相关……
显示更多
Using GPT-6.3 | OpenAI API
来自 developers.openai.com
27
58
744*

我把他的四条建议改写成了一条每个仓库只需运行一次的提示词：

```text
Read AGENTS.md and every prompt file in this repo (prompts/, .codex/, docs/agents/).
They were written for older models. Clean them up for GPT-6.3 Astra:

1. Remove instructions that only exist to babysit a model: step-by-step recipes,
   "think carefully", repeated warnings, rules that say the same thing twice.
2. Keep architecture conventions and security boundaries exactly as they are.
3. Rewrite each task section as: outcome, constraints, acceptance criteria.
   Leave the implementation to the agent.
4. Add one line: "Challenge my assumptions, investigate failures,
   and try another approach within scope before you stop."

Show me a diff with one reason per removed line. Don't commit.
```

> **中文译文参考**：
> 阅读本仓库中的 `AGENTS.md` 及所有提示词文件（`prompts/`、`.codex/`、`docs/agents/`）。它们是为旧模型编写的，请针对 GPT-6.3 Astra 进行清理：
> 1. 删除仅用于“看护”旧模型的指令：手把手的步骤配方、“请仔细思考”、反复强调的警告、换个说法重复的规则。
> 2. 原封不动保留架构约定与安全边界。
> 3. 将每个任务章节重写为：结果（outcome）、约束（constraints）、验收标准（acceptance criteria），把具体实现交给 Agent。
> 4. 新增一行：“在停止前，请质疑我的假设、调查失败原因，并在任务范围内尝试另一种方案。”
>
> 给我展示 diff，并为每一条被删除的行附上一条理由。不要提交（commit）。

> **2. 加入来自 Codex 自身系统提示词的 3 条规则**

OpenAI 的 GPT-6.3 Astra 指南直接引用了 Codex 系统提示词中的三条规则。

它们专门解决长时运行死掉的三种方式：被你质疑时立刻妥协、遇到第一个阻碍就停住，或者沉默一小时毫无音讯。Vox 把它们摘录出来发了一篇帖子，收获了 700+ 收藏：

![Figure 25](./images/figure-25.jpg)
*Vox
@Voxyz_ai
·
12月12日
强烈建议把这 3 条来自 OpenAI 自家 Codex 系统提示词的规则加进你的 AGENTS.md。

OpenAI 刚刚在新的 GPT-6.3 Astra 指南里分享了它们，专治运行中途妥协、卡壳或失联的 Agent。

关于面对质疑（On pushback）：
"当用户质疑你的工作时，请就事论事地评估反馈……
显示更多
28
53
801*

一字不差地把它们粘贴到 `AGENTS.md` 里。你工厂里的每一个执行员和工头都会读到它们：

```text
## Working rules (from the Codex system prompt)

On pushback:
When the user challenges your work, evaluate the feedback on its merits.
If your reasoning still holds, defend it. If you're unsure, investigate further.
If you were wrong, acknowledge the specific mistake and correct it.

On blockers:
If your chosen approach creates an obstacle causing you to stop or pause work,
change your approach within the task scope and continue unless the user's
instructions, an applicable policy, or a genuine technical dependency
independently requires that condition.

On long runs:
During ongoing work, aim to send a brief commentary update roughly every
60 seconds. Send the update at a natural time after the step you are
working on. Then carry on with the task.
```

> **中文译文参考**：
> **工作规则（摘自 Codex 系统提示词）**
> - **面对质疑**：当用户质疑你的工作时，请就事论事地评估反馈。如果你的推理依然站得住脚，请捍卫它；如果不确定，请进一步调查；如果你确实错了，请承认具体错误并加以改正。
> - **面对阻碍**：如果你选择的方案制造了导致工作停止或暂停的障碍，请在任务范围内更换方案并继续推进——除非用户的明确指令、适用策略或真实的技术依赖独立要求满足该条件。
> - **长时运行**：在持续工作期间，尽量大约每 60 秒发送一次简短的进度说明，选在当前正在执行步骤完成后的自然时机发送，然后继续推进任务。

在工厂里，“面对阻碍”那一条最值钱。没有它，执行员凌晨 1 点遇到一次依赖安装失败，就会干等到早上 7 点等你来救它。

> **3. 一条命令把项目迁移到 Astra**

OpenAI 在 Codex 中内置了一个文档 skill，可以替你完成迁移：模型 ID、已移除的参数设置以及提示词调整。下面就是他们指南里的命令：

```text
$openai-docs migrate this project to gpt-6.3-astra
```

在第一个夜班前，先在工头的仓库上跑一遍。它还能揪出 6.3 上已不再存在的 API 设置，比如旧版的 Pro 推理模式和 `ultrafast` 服务等级。

> **4. 写出 Persistent 模式能够完成的目标**

OpenAI 的 Persistent 模式指南把每个目标分成三部分：结果、约束、验收。他们自己的例子是把 JavaScript 迁移到严格模式 TypeScript，写成这种格式就是：

```text
/persistent
Outcome: every file in src/ is TypeScript and "strict": true is on.
Constraints: no `any`, no @ts-ignore. Don't change runtime behaviour
or public APIs.
Verification: `npm run typecheck` exits 0 and the full test suite passes.
```

> **中文译文参考**：
> `/persistent`
> 结果：`src/` 下的每个文件都是 TypeScript，且开启了 `"strict": true`。
> 约束：禁止 `any`，禁止 `@ts-ignore`。不要改变运行时行为或公共 API。
> 验收：`npm run typecheck` 以 0 退出，且完整测试套件全部通过。

这与第 03 步里的工单格式完全一致。如果一个目标没有验收行，Persistent 模式就没有终点线。

> **5. 告诉它有多少时间**

OpenAI Codex 团队的 Tibo 发了本次发布中最简单的提示词技巧，直接拿到 200 万浏览。**Astra 听得懂时间：**

![Figure 26](./images/figure-26.jpg)
*Tibo
@thsottiaux
·
12月12日
GPT-6.3 Astra 对基于时间的约束响应非常好。

试着告诉它：“快点，我 2 分钟后就要”或者“这件事你可以花 20 分钟，不着急，我希望打磨得非常精致”。
1,363
1,365
2.4万*

```text
Quick, I need this in 2 mins.

You can take 20 mins on this, no problem it's not urgent
and I prefer it to be very polished.
```

> **中文译文参考**：“快点，我 2 分钟后就要。” / “这件事你可以花 20 分钟，不着急，我希望打磨得非常精致。”

在工厂里，这就变成了每张工单上的 `budget` 字段。“Budget: 90 min”不仅是给 `night.js` 用的硬上限，也是在告诉执行员该往多深处打磨。

> **6. 一条提示词、六小时、从零写出一个渲染器**

Dominik Kundel 在 OpenAI 负责 Codex 开发者体验。

他在 Persistent 模式下给了 Astra 一条带 6 小时预算的提示词，Astra 从零构建了一个 GPU 渲染器来生成这段视频片段。以下是他的完整提示词：

![Figure 27](./images/figure-27.jpg)
*dominik kundel
@dkundel
·
12月12日
这是用 GPT-6.3 Astra 开启 Persistent 模式并给 6 小时预算，仅靠单条提示词跑出来的。整个渲染器都是从零构建的。

👇 完整提示词 👇

Can you render a 40 second clip of driving through a sparse forest it was shot from the inside of a car from the POV of the driver. The sun is
显示更多
68
157
1,454*

```text
Can you render a 40 second clip of driving through a sparse forest it was
shot from the inside of a car from the POV of the driver. The sun is low at
sunset from the left side. The scene should be photorealistic and cinematic
with proper reflects and light artifacts created by the anamorphic lens.
Make the scenery as awe inspiring as possible. Create your own custom
renderer in C++ or Rust to render on GPUs. Work on this for 6h to get the
best possible result you can achieve.
```

> **中文译文参考**：
> 能否渲染一段 40 秒的视频片段，内容是开车穿过一片稀疏的森林，镜头从车内以驾驶员第一人称视角拍摄。夕阳低垂在左侧。画面需要具备照片级真实感和电影质感，带有恰当的反射以及变形镜头（anamorphic lens）产生的光学伪影。尽可能让景色令人震撼。请用 C++ 或 Rust 编写你自己的定制渲染器并在 GPU 上渲染。为此工作 6 小时，以获得你能达到的最佳效果。

看最后一行。结果是一幅画面，但时间预算写得清清楚楚：“Work on this for 6h（为此工作 6 小时）”。正是这一行阻止了 persistent 运行在画出第一帧“还算过得去”的画面后就草草收工。

> **7. 睡前批量发反馈，让子 Agent 分工拆解**

这是 OpenAI 团队写过的最接近“软件工厂”的实践。Dominik 在同一个 Codex 对话线程里（大部分时间开着 Persistent 模式）做出了 Astra 的发布视频，并记录下了他是怎么运作的：

![Figure 28](./images/figure-28.jpg)
*dominik kundel
@dkundel
·
12月12日
 文章
用 GPT-6.3 Astra 执导一支发布视频是什么体验
今年早些时候我开始探索在 Codex 里做小动画。每个新模型我都能看到一点小进步。但 GPT-6.3 Astra 给我的最初几组视觉画面简直像魔法一样。于是我想……
38
259
1,357*

他的夜间习惯是：下班前把所有反馈一次性全发过去，然后让 Astra 带着一个共享的截止时间，把任务拆给一组子 Agent（subagents）。

有天晚上他在八分钟内连发了五条消息，最后以这一句收尾：

```text
You can use subagents to divide and conquer. In total for all things you have 6.5h
```

> **中文译文参考**：“你可以用子 Agent 分而治之。所有事情加起来你一共有 6.5 小时。”

- 45 分钟后，他又用手机对同一个正在运行的任务做了一次中途转向（steer）：

```text
For the robot arm in the studio at the end of the 3D demo use imagegen if you
need to create a more realistic reference to then implement perfectly. Also
consider a more realistic depth of field
```

> **中文译文参考**：“对于 3D 演示结尾工作室里的机械臂，如果需要，可以使用 imagegen 生成一张更逼真的参考图，然后再完美实现。另外也考虑把景深做得更真实一些。”

五个半小时后，两个剪辑版本以及所有其他修改全部就绪。用他的话说，“全都准时完成”。

> **他的 Agent 团队长这样：**

- 一个开启 Persistent 模式的主线程，负责整支视频和截止时间
- 该运行内部的子 Agent，分别处理不同的反馈条目
- 用于快速实验的旁路聊天（side chats），避免把主 Agent 搞糊涂
- 运行在其他机器上的并行任务，用来做备选场景和最终 4K 渲染
- 一个独立的音乐线程，从主线程里 `@` 提及它，这样剪辑一落地两边就能互相沟通

这就是一个工头、各自跑在独立机器上的执行员，以及一块共享的时钟。和本指南的结构一模一样，只不过是手动运作的。而 Agent37，就是让你无需自己买机器就能获得“其他机器”的那一环。

> **8. 一场 24 小时重写，中间插了一个问题**

OpenAI 的 Jason 给了 Astra 24 小时，让它重写他的结构化输出库 Instructor。

要求只有一句话：让 v2.0.0 速度提升 100 倍，代码量减半。最终 SDK 从 31,378 行 Python 代码缩减到了 15,683 行。

![Figure 29](./images/figure-29.jpg)
*jason
@jxnlco
·
12月12日
回复 
@jxnlco
24 小时重写 Instructor

我要求 Instructor v2.0.0 速度提升 100 倍、代码量减半。SDK 从 31,378 行 Python 缩减到了 15,683 行。

重写到一半时，我问它我们在各个 provider 之间反复修复过哪些 Bug。Codex 检查了旧 PR，然后立刻回去继续干活了。
显示更多
4
1
27*

真正有用的部分是那次中途转向。重写进行到一半时，他问模型：我们在各个 provider 之间反复修复过哪些 Bug？

Codex 翻看了旧 PR，给出回答，然后立刻回去继续干活。写成提示词形式就是：

```text
Goal: rewrite this library as v2.0.0. 100x faster, half the code.
Keep the public API. The full test suite is the finish line.
You have 24 hours.

(mid-run steer)
Before you go on: which bugs did we keep fixing across providers?
Check the old PRs, list them, make sure v2 can't have them, then carry on.
```

> **中文译文参考**：
> 目标：将这个库重写为 v2.0.0。速度提升 100 倍，代码量减半。保持公共 API 不变。完整测试套件全部通过即为终点线。你有 24 小时。
>
> （中途转向）
> 在继续之前：我们在各个 provider 之间反复修复过哪些 Bug？去查一下旧 PR，列出来，确保 v2 不会再出现这些问题，然后继续。

这个问题是让长时运行变得更聪明的最廉价办法：**在它重蹈覆辙之前，让它先看一眼自己的历史。**

> **OpenAI 团队提示词的共同点：**

- 一份简短的 `AGENTS.md`，只写约定和边界，不写操作菜谱
- 给出结果和验证方式，而不是一串步骤清单
- 把时间预算直接写进提示词里
- 用子 Agent 并行分治，所有人共享同一个截止时间
- 在运行中途引导转向，而不是直接叫停

下面的工厂，就是把这五条规则改造成**无需你在场也能自动运转**的系统。

### **给你的工厂准备的 12 条提示词**

现在来看我用来运转工厂的提示词。它们完全遵循上面 OpenAI 团队的规则。

前三条你每晚都会用到，其余的按需取用。

**1 · 工头（Persistent 模式，`night/FOREMAN.md`）**

```text
You are the foreman of a night shift. It is now {time}. Hard stop: 06:30.

Read night/queue.md. For each ticket with all four fields (outcome, constraints, verify, budget):
1. Write a brief to night/briefs/T-<id>.md: the outcome, the files likely involved, the verify command, what not to touch.
2. Run `node night.js start T-<id>` (or `bestof3` if mode says so). Never start more than CAPS.parallel at once.
3. Every 10 minutes run `node night.js status`. Do not read workers' code. Trust only exit codes and the ledger.
4. When a ticket is parked, read its NOTES.md and add one line to night/questions.md: what a human must decide.

Never edit application code yourself. Never change CAPS. At 06:30 stop dispatching, wait for running tickets, then stop.
```

> **中文译文参考**：你是夜班工头。现在是 `{time}`。硬停止时间：06:30。读取 `night/queue.md`。对每一张具备全部四个字段（`outcome`、`constraints`、`verify`、`budget`）的工单：1. 将简报写入 `night/briefs/T-<id>.md`：结果、可能涉及的文件、`verify` 命令、不要碰什么。2. 运行 `node night.js start T-<id>`（若模式要求则用 `bestof3`）。同时启动的数量绝不超过 `CAPS.parallel`。3. 每 10 分钟运行一次 `node night.js status`。不要阅读执行员的代码，只相信退出码和账本。4. 当某张工单被挂起时，阅读其 `NOTES.md`，并在 `night/questions.md` 追加一行：人类必须做什么决定。绝不要亲自修改应用代码，绝不要修改 `CAPS`。06:30 停止派单，等待正在运行的工单结束，然后停止。

**2 · 执行员任务简报（由 `night.js` 发送，`medium` 强度）**

```text
Ticket {id}: {title}
Outcome: {outcome}
Constraints: {constraints}
Verify: {verify}   ← this must exit 0. Code will run it, not you.
Budget: {minutes} min, diff ≤ {lines} lines.

Work on branch night/{id}. Read AGENTS.md first.
Loop: change → run verify → fix. If verify still fails after 3 loops, or you need a decision that isn't in this brief, write what you tried and what you need to NOTES.md and stop.
When green: commit, push, and reply with one paragraph: what changed and what a reviewer should look at first.
```

> **中文译文参考**：工单 `{id}`：`{title}`。结果：`{outcome}`。约束：`{constraints}`。验收：`{verify}` ← 必须以 0 退出，将由代码运行而不是你。预算：`{minutes}` 分钟，diff ≤ `{lines}` 行。在分支 `night/{id}` 上工作，先阅读 `AGENTS.md`。循环：修改 → 运行 `verify` → 修复。若 3 轮后 `verify` 仍失败，或需要本简报未包含的决策，请将尝试过的内容和所需决策写入 `NOTES.md` 并停止。通过后：提交、推送，并用一段话回复：改了什么，以及审查员应该最先看哪里。

**3 · 审查员（全新 fork 上的独立会话，`low` 强度）**

```text
You are reviewing one pull request. You did not write it.
Ticket: {ticket}
Run: git diff main...night/{id}

Answer one question: what would someone relying on this change implement or test wrongly?
Check: constraints respected, no tests weakened or deleted, no new `any` or skipped tests, no unrelated files.
Reply exactly:
PASS
or
FAIL
- file:line · what is wrong · what to do instead (max 5 items)
```

> **中文译文参考**：你正在审查一个 PR，它不是你写的。工单：`{ticket}`。运行：`git diff main...night/{id}`。回答一个问题：依赖这项改动的人会把什么实现错或测错？检查项：是否遵守约束、没有削弱或删除测试、没有新增 `any` 或跳过测试、没有改动无关文件。严格按以下格式回复：`PASS`，或 `FAIL` 并附 `- 文件:行号 · 错在哪里 · 应该怎么改`（最多 5 条）。

**4 · 工单撰写器（晚上根据你的笔记运行）**

```text
Turn my notes below into night-shift tickets for night/queue.md.
Each ticket needs: outcome (a state, not an activity), constraints (paths not to touch), verify (one shell command that exits 0 only when done), budget (minutes, attempts, max diff lines), mode (single or best-of-3).
Reject anything without a verify command: list it under "needs a human" with the question to answer.
Max 8 tickets. Notes:
{notes}
```

> **中文译文参考**：将下方我的笔记转换为 `night/queue.md` 的夜班工单。每张工单需包含：`outcome`（状态而非动作）、`constraints`（不可触碰的路径）、`verify`（仅在完成时以 0 退出的单条 shell 命令）、`budget`（分钟数、尝试次数、最大 diff 行数）、`mode`（`single` 或 `best-of-3`）。拒绝任何没有 `verify` 命令的条目：将其列在“needs a human（需要人工介入）”下并附上待回答的问题。最多 8 张工单。笔记：`{notes}`。

**5 · Best-of-3 分流指令（发给 fork 2 和 fork 3）**

```text
You are attempt {n} of 3 on this ticket. Attempt 1 is taking the most obvious approach.
Take a genuinely different one: different library, different data flow, or a smaller change that solves the same outcome.
Same verify, same constraints, same budget. Say in your final reply which approach you took and why it might beat the obvious one.
```

> **中文译文参考**：你是这张工单 3 次尝试中的第 `{n}` 次。尝试 1 正在采用最显而易见的方案。请采用一种真正不同的方案：不同的库、不同的数据流，或以更小的改动达成相同结果。相同的验收、约束和预算。在最终回复中说明你采用了哪种方案，以及它为什么可能胜过显而易见的方案。

**6 · 晨报（07:00 cron）**

```text
Write the morning report from night/ledger.jsonl and night/questions.md. Max 25 lines.
Order: 1) decisions I must make (from questions.md), 2) PRs ready, biggest diff first, with links, 3) best-of-3 winners and why they won (verify, diff, runtime), 4) parked tickets, one line each, 5) totals: tickets, PRs, parked, tokens, compute minutes.
Facts only from the ledger. If a number isn't in the ledger, write "not logged". Post it to #night-shift.
```

> **中文译文参考**：根据 `night/ledger.jsonl` 和 `night/questions.md` 撰写晨报，最多 25 行。顺序：1) 我必须做的决定（来自 `questions.md`）；2) 就绪的 PR，按 diff 从大到小排列并附链接；3) best-of-3 胜出者及胜出原因（verify、diff、耗时）；4) 挂起工单，每条一行；5) 汇总：工单数、PR 数、挂起数、token、计算分钟数。事实仅限账本内容，若某数字未记录则写 `not logged`。发布到 `#night-shift`。

**7 · 挂起工单救援（早晨与你协作运行）**

```text
Ticket {id} was parked overnight. Read night/briefs/{id}.md, the branch night/{id} and its NOTES.md.
Tell me in 5 lines: what was tried, where it got stuck, the one decision I need to make, and the smallest ticket that would finish it tonight.
```

> **中文译文参考**：工单 `{id}` 昨晚被挂起了。阅读 `night/briefs/{id}.md`、分支 `night/{id}` 及其 `NOTES.md`。用 5 行告诉我：尝试了什么、卡在哪里、我需要做的那一个决定，以及今晚能完成它的最小工单。

**8 · 每周代码园艺（周日 cron）**

```text
Scan the repo against docs/style.md and docs/architecture.md.
Find up to 5 small drifts: dead exports, duplicated helpers, stale docs, inconsistent names.
For each, write a night-shift ticket with outcome, constraints, verify and a budget of 30 minutes and 300 lines. Append them to night/queue.md under "gardening". Do not change code.
```

> **中文译文参考**：对照 `docs/style.md` 和 `docs/architecture.md` 扫描仓库。找出最多 5 处轻微漂移：无用导出、重复工具函数、过时文档、命名不一致。为每一处编写一张夜班工单（含 outcome、constraints、verify，预算 30 分钟和 300 行），追加到 `night/queue.md` 的 `gardening` 分类下。不要修改代码。

**9 · 工厂专用 `AGENTS.md`（每个仓库运行一次）**

```text
Write the night-shift section of AGENTS.md for this repo. Max 40 lines. It is a map, not a manual.
Include:
- the one command that proves a change is done (find it in package.json / Makefile / CI config)
- branch and PR rules: one ticket = one branch night/T-<id> = one PR
- paths no agent may touch (migrations, infra, secrets, generated code)
- the 3 working rules from the Codex system prompt (pushback, blockers, long runs), word for word
- "If you're stuck for 20 minutes, write what you tried to NOTES.md and stop."
- links to docs/architecture.md and docs/style.md instead of copying them
Then list anything in the current AGENTS.md that only exists to babysit older models, and propose deleting it.
```

> **中文译文参考**：为本仓库撰写 `AGENTS.md` 的夜班章节，最多 40 行。它是地图，不是手册。内容包括：能证明改动完成的唯一命令（从 `package.json` / `Makefile` / CI 配置中找）；分支与 PR 规则（`one ticket = one branch night/T-<id> = one PR`）；任何 Agent 不得触碰的路径（migrations、infra、secrets、生成代码）；逐字收入 Codex 系统提示词的 3 条工作规则（质疑、阻碍、长时运行）；“卡住 20 分钟就写 `NOTES.md` 并停止”；指向 `docs/architecture.md` 和 `docs/style.md` 的链接而非复制全文。最后列出当前 `AGENTS.md` 中仅为看护旧模型而存在的内容并建议删除。

**10 · 单 Codex 线程内的 Agent 团队（白天用，无需工厂）**

```text
/persistent
You lead a small team of subagents on this task. You have {hours}h in total.
Task: {outcome}
Done when: {verify command} exits 0.

Split the work: one subagent maps the code and writes a plan to PLAN.md, two subagents build
separate parts of the plan on separate branches, one fresh subagent reviews each diff and tries to break it.
You don't write code. You assign, merge the branches, run the verify command and decide.
Every 30 minutes, post one line: what's done, what's left, time left.
If two subagents need the same file, finish one first. Stop 15 minutes before the deadline and report.
```

> **中文译文参考**：`/persistent` 你带领一个子 Agent 小队完成此任务，总共拥有 `{hours}` 小时。任务：`{outcome}`。完成条件：`{verify command}` 以 0 退出。分工：1 名子 Agent 摸排代码并将计划写入 `PLAN.md`，2 名子 Agent 在不同分支上实现计划的不同部分，1 名全新子 Agent 审查每个 diff 并试图找出漏洞。你不写代码，只负责分配、合并分支、运行验收命令和拍板。每 30 分钟发一行进度：已完成、剩余、剩余时间。若两名子 Agent 需要改同一个文件，先完成一个再做另一个。在截止时间前 15 分钟停止并汇报。

**11 · 睡前批量反馈（下线前发送）**

```text
Here is all my feedback from today. Don't start yet, read all of it first.
{feedback 1}
{feedback 2}
{feedback 3}
Group it into independent tasks. Use subagents to divide and conquer.
In total for all things you have {hours}h. Finish the smallest tasks first,
so something is done even if a big one runs out of time.
At the end, leave one list: done, not done, and what you need me to decide.
```

> **中文译文参考**：这是我今天的所有反馈，先别急着动手，全部读完。`{feedback 1}` / `{feedback 2}` / `{feedback 3}`。将它们分组为独立任务，用子 Agent 分而治之。所有事情加起来一共 `{hours}` 小时。先完成最小的任务，这样即使大任务超时也至少有所产出。最后留下一份清单：已完成、未完成、以及需要我决定的事项。

**12 · 中途转向（用手机抽查时发送）**

```text
Don't stop, just adjust.
1. How much time is left, and what will be done by then?
2. Which problem have you fixed more than once tonight? Check the ledger and old PRs.
   Make sure the next tickets can't hit it again.
3. {one new instruction, if any}
Then carry on.
```

> **中文译文参考**：别停，只需调整。1. 还剩多少时间？届时能完成什么？2. 今晚有哪些问题你修了不止一次？检查账本和旧 PR，确保后续工单不会再踩同一个坑。3. `{一条新指令，如有}`。然后继续。

### 今晚就动手：77 分钟上线清单

1. **15 分钟**：注册 [Agent37](https://www.agent37.com/)，基于 `agent37-codex` 创建工头实例，绑定你的 OpenAI key 或 ChatGPT 登录
2. **20 分钟**：编写 `Dockerfile.worker`，注册它，预热一个实例并打快照保存为 `night-worker`
3. **15 分钟**：复制 `night.js` 和 `CAPS`，将网络白名单设为 GitHub、OpenAI 和 Agent37
4. **20 分钟**：用提示词 4 写出五张工单，手工把每一条 `verify` 命令都跑一遍确认无误
5. **5 分钟**：添加 22:30 的夜班 cron 和 07:00 的晨报 cron
6. **2 分钟**：或者直接打开终端，输入 `/persistent` 并粘贴提示词 1
7. **次日早晨**：先看挂起工单，再看 PR，然后合并

**结语：**

软件工厂不是一个模型，而是一个**队列、一座厂房和一套门禁**。

GPT-6.3 Astra 补齐了一个月前你花钱也买不到的那一块拼图：一个能通宵干活、且写出的代码依然能让人类放心合并的模型。Persistent 模式赋予了工头耐心，工单赋予了它边界。

[Agent37](https://www.agent37.com/docs/agents-api/crons.md) 补齐了让它成为“工厂”而不是“演示 Demo”的部件：每个执行员一台常驻机器、唤醒休眠厂房的 cron、用于 best-of-3 的 fork、用于门禁的 `exec`，以及按美分计算的账单。

Armin 的 35 小时和 Claire 的 12 小时跑的是同一个模型。唯一的区别，就是**边界**。

今晚写五张工单。明早读五个 PR。

如果这篇指南帮你省下了整个周末的折腾，欢迎关注我，我们下一篇见。

---

## 第三部分：评论区总结内容

### 1. 元信息与采样说明

- **原帖链接**：https://x.com/0xMovez/status/2133566261262995619
- **原帖作者**：Movez (`@0xMovez`)
- **原帖发布时间**：2026-12-17T14:13:31.000Z（UTC）
- **采样视图**：相关（Relevance，20 条）+ 最近（Recency，22 条）
- **去重后有效总数**：22 条（**未触达** 100 条采集上限）
- **评论时间跨度（UTC）**：`2026-12-17T14:15:55.000Z` → `2026-12-17T17:25:24.000Z`（约发布后前 3 小时 12 分钟）
- **人工复核说明**：全部 22 条评论均晚于原帖发布时间且与主题相关，**已剔除的疑似引流广告/X 底部推荐流无关推文为 0 条**。另注：2 条长回复（`#8`、`#12`）在页面抓取时带 `[trunc]` 截断标记，下文仅基于已完整抓取的文本归纳，不做脑补。

---

### 2. 总体概览与情绪分布

- **脚本规则预分类原始计数**（22 条）：原作者回复 **9** ｜ 实质人类讨论 **13** ｜ 简短互动 **0** ｜ AI Bot 召唤 **0** ｜ 疑似广告 **0**
- **人工复核精分计数**（22 条）：将规则预分类中纯致谢/收藏类回复归入简短互动后——
  - 原作者回复：**9 条**（40.9%）
  - 实质技术/经验讨论：**5 条**（22.7%，来自 4 位独立用户）
  - 简短赞叹 / 收藏 / 打卡：**8 条**（36.4%）
  - AI Bot / 工具召唤指令：**0 条**（0%）
  - 已剔除疑似引流广告 / 无关推文：**0 条**（0%）

```mermaid
flowchart LR
    A["去重有效评论<br/>共 22 条（未达 100 上限）"] --> B["原作者回复<br/>9 条 · 40.9%"]
    A --> C["实质技术讨论<br/>5 条 · 22.7%"]
    A --> D["简短赞叹与收藏<br/>8 条 · 36.4%"]
    A --> E["AI Bot / 广告剔除<br/>0 条 · 0%"]
    C --> C1["架构认同与实测<br/>2 条"]
    C --> C2["自建经验与多机编排<br/>2 条"]
    C --> C3["订阅成本/额度质疑<br/>1 条"]
```

- **一句话核心结论**：帖子发布初期整体情绪高度正向（收藏与“准备今晚上手”意愿强烈），真正有含金量的讨论集中在**独立 fork 审查消盲区、止损规则最易被忽视、真实多机过夜发布实践（Mac mini 集群）**以及**对高昂 Token/订阅额度的现实担忧**。

---

### 3. 原作者官方补充

作者 `@0xMovez` 在评论区互动非常活跃（9 条回复，占总量四成），除礼貌致谢与反问读者是否已尝试搭建工厂外，包含 **2 条有价值的补充信息**：

1. **懒人一键搭建思路**：回复收藏读者时建议，可以直接把整篇文章发给 GPT-6.3 Astra，让模型自己完成后续工厂搭建（[`@0xMovez`](https://x.com/0xMovez/status/2133572373102117079)，♥2）。
2. **个人日常工具栈透露**：在与自建多机系统的读者交流时表示，自己目前是 **T3 Code** 用户，并期待对方后续公开分享自己的方案（[`@0xMovez`](https://x.com/0xMovez/status/2133580548459110682)）。
3. **追问多模型串联方案**：针对读者“用高级 PM 模型（Opus 5.5 等）下发工单、Astra 6.3 执行”的做法，作者追问了具体用什么工具串联多个模型（[`@0xMovez`](https://x.com/0xMovez/status/2133573660912869630)，♥1）。

*(其余 6 条作者回复 [`#3`](https://x.com/0xMovez/status/2133581757790199961)、[`#6`](https://x.com/0xMovez/status/2133577453247561832)、[`#11`](https://x.com/0xMovez/status/2133573403646849211)、[`#13`](https://x.com/0xMovez/status/2133572639264256371)、[`#19`](https://x.com/0xMovez/status/2133567488826724360)、[`#21`](https://x.com/0xMovez/status/2133567021077954849) 均为常规感谢与引导互动。)*

---

### 4. 核心讨论主题归类

#### 4.1 关键机制认同：独立 Fork 审查与止损规则
- **隔离上下文审查（Reviewer on a fresh fork）最受青睐**：`@NotEnoughDash` 专门为了“在全新 fork 上运行审查员”这一技巧收藏全文，认为不让审查员看到执行员（worker）的推理过程，能直接消除大量盲区（[原评](https://x.com/NotEnoughDash/status/2133614551065055586)）。
- **止损规则（Stop rule）是多数人的短板**：`@coolerwave` 一针见血地指出，“止损规则正是大多数人会跳过的部分”，呼应了原文中 Armin 跑飞 35 小时的教训（[原评](https://x.com/coolerwave/status/2133599256392900736)）。

#### 4.2 真实生产实测：Mac mini 集群与跨模型编排
- **本地多机已跑通过夜发版**：`@cooksbayouboy` 分享了自己正在运行的生产方案——同样以 Astra 6.3（跑在 Codex 上）作为核心构建者，部署在多台 Mac mini 上，**“确实能在我睡觉时持续交付，第 264 版（Release 264）就是一夜之间推送到全部 7 台机器上的”**。他同时印证了原文观点：真正的核心工作其实是**工单队列**，他的工单是以指令性任务形式由“资深项目经理”模型（提及 Opus 5.5 或……，原文在此处截断）下发的（[原评](https://x.com/cooksbayouboy/status/2133572861642043459)，♥1）。
- **自建调度器 vs. 现成工具**：在追问回复中，`@cooksbayouboy` 补充称，自己是在既有的机群管理器（fleet manager）上逐步叠加了 harness 启动与管理功能，并额外写了 Apple 端应用统一控制；如果早知道 T3 Code 可能会直接用它，但目前这套自建系统已经完全顺手（[原评](https://x.com/cooksbayouboy/status/2133574822521184604)）。

#### 4.3 成本与额度质疑
- **对订阅门槛的现实担忧**：`@CY160909` 用中文直言：“想做好这一切，至少需要 500X 的订阅套餐”（[原评](https://x.com/CY160909/status/2133570902994354334)，♥1）。这一观点精准点出了读者对文章“账单按美分计”结论的潜在怀疑——文中重点强调了 Agent37 沙盒算力的低廉，但对整夜并发跑 GPT-6.3 Astra（含 Persistent 模式与 best-of-3）的实际模型 Token 消耗（及导言提到的“真实一晚账单”未在正文完整展开）并未给出具体美元明细。

#### 4.4 收藏、工具好评与情绪反馈（8 条）
- 多位读者表示将收藏或当晚尝试落地，如 `@0xCodez` 表示当天就要动手搭建 Astra 软件工厂（[原评](https://x.com/0xCodez/status/2133573880270692421)），`@Mahaximus_` 计划当晚细读（[原评](https://x.com/Mahaximus_/status/2133568662791442780)，♥4），`@ludoonchart`（[原评](https://x.com/ludoonchart/status/2133572375467917510)，♥3）与 `@rewind02`（[原评](https://x.com/rewind02/status/2133571296533303685)）标记收藏。
- `@0xCarnagee`（[原评](https://x.com/0xCarnagee/status/2133581591427649635)，♥3）、`@eng_khairallah1`（[原评](https://x.com/eng_khairallah1/status/2133576699145334889)，♥2）、`@kepochnik`（[原评](https://x.com/kepochnik/status/2133567264532382059)，♥2）给出好评；`@Av1dlive` 则称赞 Agent37 是目前最强同类产品（[原评](https://x.com/Av1dlive/status/2133566866077646937)，♥4）。

---

### 5. 实操建议与共识提炼

1. **先把“工单队列 + 止损规则”写死，再谈扩并发**：无论是原文作者还是已跑通 7 台 Mac mini 过夜发版的 `@cooksbayouboy`，都把**工单质量**视为真正瓶颈；而 `@coolerwave` 提醒的止损规则（硬时间上限、最大重试次数、diff 上限、固定停派时间）必须最先落地，绝不能省。
2. **审查员务必与执行员上下文隔离**：优先采用“全新 fork + 低推理强度（low）+ 仅看工单与 diff”的审查模式，避免审查员继承执行员的思维盲区。
3. **跨模型分工是可行进阶路线**：虽然原文建议初期全员用 GPT-6.3 Astra 减少故障点，但已有实战者验证了“Opus 5.5 等做 PM 拆单 + Astra 6.3 做执行”的组合，团队可根据自身订阅额度灵活搭配。
4. **严格盯紧模型 Token 账单**：Agent37 沙盒本身按分钟计费较便宜，但大头永远在模型 Token 上。首次试跑务必控制在 5 张以内小工单、谨慎开启 `best-of-3`（单票 Token 直接翻三倍），并在 OpenAI 后台设置硬性消费上限。
5. **快速启动小技巧**：不想从零敲脚本的读者，可参考作者建议，先将本文与仓库的 `AGENTS.md` 一起喂给 GPT-6.3 Astra 生成脚手架，再人工逐条核验 `verify` 命令与网络白名单。
