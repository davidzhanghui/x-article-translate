# DeepSeek 推理框架第一步：从提示词到引擎入口（概要总结 · 原文归档 · 评论洞察）

> **原稿语言**：中文（跳过翻译，完整收录原文）
> **作者**：纳米AI (@antiAIvo)
> **发布时间**：2026-12-23T11:55:14.000Z
> **原文链接**：https://x.com/antiAIvo/status/2135705788593406025
> **配套本地文件**：[原始抓稿](./deepseek-inference-step1-prompt-to-engine.md) ｜ [独立评论区报告](./comments-summary.md)

![Cover](./images/cover.jpg)

---

## 第一部分：整篇文章概要总结

### 1.1 一句话定位

这是 DeepSeek 开源生产级推理框架 **DeepInfer** 源码解读系列的第 1 篇，从仓库语言取舍与 200 行总入口 `llm.py` 出发，用算法题视角把 **Byte-level BPE**（词表冻结、两两自底向上合并以及 `O(N²) -> O(N log N)` 工业优化）一次讲透。

### 1.2 核心观点

- **DeepInfer 的“混合语言”折中取舍**：总仓约 344 MB（`.git/` 174 MB + `vendor/` 164 MB，其中 DeepGEMM 占 153 MB），真正主干 `deepinfer/` 仅 **2.7 MB / 241 个 Python 文件**；热路径（Scheduler、BlockManager）下沉 C++（41 文件），协议层 `deepseek-recipe` 用 Rust，其余保留 Python 便于快速迭代 V4/MLA/Engram 并借助异步调度隐藏 CPU 开销。
- **架构谱系同源**：源于 **vLLM**，借鉴 **SGLang** 与 **TensorRT-LLM**，掌握 DeepInfer 主线即可贯通主流开源推理引擎。
- **对外入口 `llm.py` 只有 200 行、4 件事**：① 初始化 `LLMEngine`；② `tokenizer.encode()` 将提示词转为 `np.int32` token_id 入队；③ `while True` 调 `step()` 并在队列空后再执行 `flush_inflight_reqs()`（异步调度特征）；④ `tokenizer.decode()` 还原文本。
- **Byte-level BPE 两大核心概念辨析**：
  1. 汉字「猫」占 3 个 UTF-8 字节 `[231, 140, 171]`，但 BPE 每轮只能两两合并，所以需要两轮（`3 -> 2 -> 1`）；
  2. 频率统计只发生在**训练大模型之前**，生成 `vocab` 与 `merges` 后彻底冻结为 `tokenizer.json`，线上推理只查表、不统计。
- **算法本质与复杂度演进**：放弃从上往下组合搜索（`2^(N-1)` 爆炸），改为从下往上按 `merges` 优先级两两合并；工业实现（Rust `tokenizers`、`tiktoken`）结合正则预分词缓存 + 双向链表 + 最小堆，将朴素 `O(N²)` 压至 `O(N log N)`。

### 1.3 方法论

```mermaid
flowchart LR
  A["提示词 (Prompt)"] --> B["llm.py: _add_request()"]
  B --> C["tokenizer.encode() (冻结 tokenizer.json)"]
  C --> D["Byte-level BPE (UTF-8 单字节 -> 链表+最小堆合并)"]
  D --> E["np.int32 token_id 入队 LLMEngine"]
  E --> F["while True: step() + flush_inflight_reqs()"]
  F --> G["tokenizer.decode() -> 返回文本"]
```

| 层级 | 核心文件 | 行数 / 体量 | 核心职责 |
| :--- | :--- | :--- | :--- |
| 调用示例 | `examples/offline_inference.py` | 110 行 | 组装参数并调 `create_llm()` / `llm.generate()` |
| 对外入口 | `deepinfer/entrypoints/llm.py` | 200 行 | 接提示词、编码入队、循环驱动、解码返回 |
| 分词封装 | `deepinfer/hugging_face/tokenizer.py` | 121 行 | 加载 `tokenizer.json`、校验特殊 Token 布局 |
| 调度引擎 | `deepinfer/engine/llm_engine.py` | 1050 行 | 请求队列、Batch 调度、KV 块管理、派发 |
| 热路径与算子 | `csrc/` & `vendor/DeepGEMM` | 41 文件 / 153 MB | C++ 调度/显存块管理与底层矩阵乘 |

### 1.4 关键启示与实操避坑

- **读大仓库先做“体量切片”**：面对 344 MB 的推理引擎仓库不必被编译链吓退，剥离 `.git/` 与 `vendor/` 后核心逻辑仅 2.7 MB Python 主干，非常适合本地对照精读。
- **异步调度收尾不能漏 `flush_inflight_reqs()`**：主循环看到待处理队列为空时仍可能有在途设备结果未冲刷，照搬架构时须处理异步排班与 GPU 执行的重叠边界。
- **别强求分词符合人类语感**：BPE 只是无损高效的字节压缩器（如可能切出 `今天 + 气`），语义理解由后续几十层 Transformer 完成，不必在分词规则上过度纠结语义对齐。

---

## 第二部分：文章完整原文

# DeepSeek 推理框架第一步：从提示词到引擎入口

> DeepSeek 开源了自己的生产级推理框架 **DeepInfer**，把支撑自家大规模线上服务的推理引擎摆到了台面上。

我之前系统学过 Transformer、GPT-2、LLaMA 以及 MLA 等模型原理，相关笔记都整理在我的网站上

![零基础入门大模型 · 学习教程](./images/figure-01.jpg)
*零基础入门大模型 · 学习教程
来自 namiai.tech*

这次想顺着 DeepInfer 的源码，进一步搞明白大模型推理的工业级实现。不过仓库里包含大量英伟达 CUDA、华为昇腾和多卡集群的底层适配，我自己本地没有显卡、无法复现，因此这个系列不抠硬件工程细节，只拆解里面各家 AI 厂通用的核心算法与主线设计。

**01 DeepInfer 是什么：仓库体量、语言取舍与架构来源**

**DeepInfer** 是 DeepSeek 支撑自家大规模线上推理服务的核心框架，开源版本提供了完整的离线推理引擎与核心算法实现。

项目开源地址：

![Figure 2](./images/figure-02.jpg)
*GitHub - deepseek-ai/DeepInfer: DeepInfer: High-performance, large-scale inference framework for...
来自 github.com*

把仓库拉到本地后，先看一眼体量和代码分布：

- 整个仓库约 **344 MB**，但其中 .git/ 占 174 MB，vendor/ 第三方算子目录占 164 MB（仅底层矩阵乘库 DeepGEMM 就占了 **153 MB**）。
- 真正需要读的主体代码在 deepinfer/ 目录下，一共 **241 个 .py 文件**，只有 **2.7 MB**。
- 最吃 CPU 延迟的热路径（调度器 Scheduler、显存块管理 BlockManager、资源池）拆进了 csrc/ 用 **C++** 写（41 个 .cpp/.hpp 文件），外围协议层 deepseek-recipe 用了 **Rust**。

看到主体骨架依然是 Python 时，我联想到了另一个事实：xAI 曾公开表示把 Grok 的推理和强化学习栈全部换成了 C/C++（配合 Rust 做集群调度）。对比这两家的做法，可以看到它们面对的是同一个瓶颈，只是工程取舍不同：

- **共同痛点**：顶配显卡的单步计算已经压缩到毫秒级，Python 的解释器调度开销和垃圾回收（GC）抖动会成为瓶颈。在几千上万张卡同步协作时，只要一台机器的 CPU 出现卡顿，整片集群都要等待；加上当前的强化学习（RL）高度依赖推理引擎生成海量样本，推理延迟直接决定训练成本。
- **两条路线**：xAI 选择垂直整合，甩掉 Python 全栈用 C/C++ 和 Rust 重写；DeepInfer 选择折中方案——保留 Python 写上层编排与模型结构（便于快速迭代 V4、MLA、Engram 等新架构），把最怕慢的调度和显存块管理下沉到 C++，协议层交给 Rust，再通过异步调度把剩余的 Python 开销隐藏在 GPU 计算时间里。

对学习者而言，DeepInfer 保留 Python 骨架降低了不少门槛。此前学习 Transformer 和 PyTorch 代码也是同一套技术栈，本地阅读和验证算法逻辑都要直接得多，不需要先陷入 C++ 的编译链问题。

另外，README.md 末尾的致谢交代了它的架构来源：

> DeepInfer was originally built primarily on vLLM, with additional inspiration from SGLang and TensorRT-LLM.

它最初主要基于 **vLLM** 搭建，同时借鉴了 **SGLang** 和 **TensorRT-LLM**。这意味着它的整体骨架和当前主流开源推理框架是一致的——学懂 DeepInfer 这条主线，也就把通用推理框架的基本结构一并掌握了。

下面这张全景图列出了整个系列要学的核心算法，后面每篇都会按这张图逐层推进：

![Figure 3](./images/figure-03.jpg)

本篇作为第一步，先解决最外层的入口和文字转 Token（Byte-level BPE）这一关。进入代码前，先看一段动态演示，直观了解提示词如何从单字节两两合并成 Token ID、冻结写进 tokenizer.json 并用于线上推理：

![Figure 4](./images/figure-04.jpg)

**02 找入口：200 行代码，完成 4 件事**

先不进入具体模块，第一步是确定入口：**用户发出一条提示词后，推理流程从哪一行代码开始？**

在 examples/offline_inference.py（110 行）中，官方给出了离线推理的最小调用方式，核心只有两处：第 42 行调用 create_llm(...) 初始化引擎，第 92 行调用 llm.generate(...) 传入提示词并获取输出。

顺着 llm.generate(...) 进入内部，就是整个框架的对外总入口：**deepinfer/entrypoints/llm.py**，全文仅 **200 行**。文件第 2 行直接注明 # Derived from vLLM; modified by DeepSeek.，第 23 行定义了 class LLM。

![Figure 5](./images/figure-05.jpg)

去掉参数校验和进度条代码后，一条提示词从进入框架到返回文本，主线只有 4 步：

1. **初始化引擎（第 84 行）**：LLM.__init__ 调用 LLMEngine.from_engine_args(engine_args)。LLM 本身是一层轻封装，真正负责调度与执行的 LLMEngine 位于 deepinfer/engine/llm_engine.py（1050 行），Tokenizer、调度器、Worker 和模型权重都在初始化阶段准备好。
2. **接收提示词并编码入队（第 137–168 行）**：generate() 将单条或批量提示词统一交给 _add_request()。第 158 行调用 self.llm_engine.tokenizer.encode(prompt)，将字符串转为 np.int32 类型的 token_id 数组，分配递增的 request_id，连同采样参数一起提交给 LLMEngine。
3. **主循环驱动推理（第 178–188 行）**：_run_engine() 通过一个 while True 循环不断调用 self.llm_engine.step() 推进计算。当未完成队列为空时，循环不会立刻退出，而是再调用一次 flush_inflight_reqs()——这正是异步调度的体现，CPU 排班与设备计算重叠执行，最后需要将仍在途的结果冲刷出来。
4. **解码返回文本（第 191–192 行）**：所有请求完成后，调用 self.llm_engine.tokenizer.decode(...)，将生成的 token_id 序列还原为可读字符串返回。

**03 文字转 Token：Byte-level BPE 的核心结构与两个关键疑问**

大模型底层不直接处理文字，只处理数字。第 158 行的 tokenizer.encode(prompt) 负责把提示词转为数字序列（Token ID），后续的 Embedding 查表和 Transformer 计算都建立在这串编号之上。

DeepSeek 使用的分词算法是 **Byte-level BPE（字节级 BPE）**。梳理目前主流大模型可以发现，这套方案已经成为事实上的行业标准：闭源的 GPT、Claude 都在用，Google 的 Gemini 底层（SentencePiece 搭配字节回退）也是同一脉；开源的 LLaMA 3、Qwen、DeepSeek 同样全部采用 Byte-level BPE。

它的演进脉络对应三篇关键论文：

- **1994 年**：Philip Gage 提出 BPE，最初是一个通用的数据压缩算法。
- **2016 年**：Rico Sennrich 等人在 ACL 2016 首次将 BPE 引入神经机器翻译，用于切分子词。
- **2019 年**：OpenAI 在 GPT-2 论文中将基础单元从字符改为 UTF-8 字节（0~255），彻底消除了未知词 <unk>。

工业级分词器为了兼容多语言、生僻字和各类语法细节，外围堆积了大量规则。如果把这些边角剥离，只看算法内核，它只需要两个核心数据结构：

1. **双向词表映射 vocab**：记录 字节序列 ↔ Token ID 的对应关系（初始包含 0~255 共 256 个单字节）。
2. **合并顺序表 merges**：按训练时的先后顺序，记录哪相邻的两个编号合并成哪个新编号（越早出现的合并规则优先级越高）。

在推导这套逻辑时，有两个最容易混淆的问题必须先厘清：

## 疑问一：以汉字「猫」为例，为什么 3 个字节需要合并两次？

UTF-8 编码下，汉字「猫」占 3 个字节：[231, 140, 171]。如果语料中「猫」频繁出现，前两个字节 (231, 140) 频率最高，会先被合并为新编号 257。之所以还要继续合并，是因为 **BPE 每一轮只能两两合并，一次最多将 2 个相邻编号合为 1 个**：

- 第 1 轮合并后，语料中的每个「猫」从 3 个数变成 2 个数：[257, 171]。此时 257 仅代表前两个字节，还不是完整的汉字。
- 第 2 轮继续统计频率，(257, 171) 再次紧邻高频出现，于是再两两合并为新编号 258。经过两轮合并，3 个字节才压缩成 1 个完整的 Token「猫」。
- 只要尚未达到预设词表大小（DeepSeek 为 129,280），算法就会按同样规则继续向上滚雪球，依次合出「吃鱼」「Deep」等高频词组与词根。

## 疑问二：BPE 是一个独立算法，它从哪里获取语料来统计频率？

频率统计与线上推理发生在完全不同的阶段，整条时间线分为三步：

1. **训练大模型之前**：模型方使用海量原始文本语料，单独运行一次 BPE 统计合并，生成上述两张表后**彻底冻结，保存为 tokenizer.json**，此后不再修改。
2. **训练大模型时**：使用冻结的 tokenizer.json 将全部训练语料切分为 token_id，送入神经网络训练权重。
3. **上线推理时（DeepInfer）**：直接加载现成的 tokenizer.json 到内存中，**推理阶段不再统计频率**——编码时按 merges 顺序查表合并，解码时按 vocab 查表还原（即前面演示视频中展示的三阶段过程）。

只保留核心逻辑，用纯 Python 实现完整的训练、编码与解码仅需约 45 行（见 code/mini_bpe.py，零第三方依赖）。用 猫吃鱼，猫喜欢吃鱼，小猫也爱吃鱼。DeepSeek DeepInfer DeepSeek 运行 12 步合并后，测试结果如下：

```
测试文本: 小猫吃鱼 DeepSeek
原始字节数: 21 -> 编码后 token 数: 10
token_ids: [229, 176, 143, 258, 263, 32, 265, 83, 256, 107]
解码还原: 小猫吃鱼 DeepSeek (完全一致=True)
```

**04 用算法题视角看本质：无标点长串如何匹配 Map 中的短 Key**

把基础流程跑通后，会遇到一个更核心的问题。如果按解算法题的思路来抽象，它可以表述为：

**已知输入**：

- 一段很长、没有规律的字符串 s（例如语音输入，整段没有标点也没有空格）。
- 一张冻结的映射表 map，包含 12 万条短 key 到 Token ID 的映射。

**问题**：如何切分长串 s，使其匹配 map 中的一个个短 key？

![Figure 6](./images/figure-06.jpg)

## 常规思路的困境：组合搜索爆炸

如果按直觉从上往下猜切法，这就变成了一道字符串组合搜索题。以 小猫爱吃鱼 为例，相邻字之间的每个位置都可以选择「切」或「不切」：切成 小|猫爱|吃鱼、小猫|爱|吃鱼 还是 小猫爱|吃鱼？长度为 N 的字符串理论上有 2^(N-1) 种切分方式，直接出现组合爆炸。并且 BPE 本身不具备语义理解能力，无法判断哪一种切分更符合人类语感。

## BPE 的解法：放弃搜索，改为自底向上两两合并

BPE 并不拿长串去匹配短 key，而是把方向倒过来——**不从上往下切，而是先将 s 全部打散为单字节，再按 merges 表的优先级从下往上两两合并**：

1. 每一轮只检查**相邻的 2 个元素**，不枚举三字、四字组合，直接查询 merges 表，合并排位最靠前的一对（如 (吃, 鱼) 排 #1 优先合并，(小, 猫) 排 #2 其次）。
2. 每合并一对，序列长度严格减 1（5 → 4 → 3），最多经过 N-1 次合并必然终止。
3. 当剩余所有相邻对在 merges 表中都查不到规则时，循环停止——**无法继续合并的位置自然形成切分边界**，剩余的每个元素就是一个最终 Token。

这种纯机械规则偶尔会切出不符合人类语感的结果（例如将 今天气 合并为 今天 + 气），但这并不影响大模型工作：**分词器的职责只是高效、无损地将文字压缩为数字，语义理解由后续几十层 Transformer 完成。**

## 工业级复杂度优化：从 O(N²) 到 O(N log N)

如果每一轮都从头遍历整条序列，朴素 BPE 的时间复杂度是 O(N²)。进一步分析可以发现，序列前半段已经无法合并的部分其实不需要反复重扫；唯一需要处理的边界是——当某两个元素合并成新节点后，它可能会与紧邻的**左边 1 个**或**右边 1 个**节点产生新的可合并对。

工业级分词库（如 Hugging Face 底层用 Rust 实现的 tokenizers、OpenAI 的 tiktoken）正是基于这一观察做优化的：

1. **正则预分词与缓存**：存在标点或空格时先切分成短片段，对高频重复片段建立缓存，再次遇到直接 O(1) 返回。
2. **双向链表**：合并相邻节点时 O(1) 修改指针，只需重新检查新节点的左右各 1 个邻居，已稳定的部分不再重扫。
3. **最小堆（优先队列）**：维护所有候选相邻对的排位，每次以 O(log N) 取出当前优先级最高的一对。

整道题的复杂度演进为：**组合搜索 2^(N-1) → 朴素 BPE O(N²) → 双向链表 + 最小堆 O(N log N)**。这套底层优化并不由 DeepInfer 自己实现，框架直接调用底层的 Rust tokenizers 库即可。

**05 入口地图与下篇预告**

到这里，最外层的入口路径和第一关的核心算法已经梳理完毕。以下是本篇涉及的核心文件对照：

层级
	
文件位置
	
行数
	
职责


调用示例
	
examples/offline_inference.py
	
110
	
组装参数，调用 llm.generate()


对外入口
	
deepinfer/entrypoints/llm.py
	
200
	
接收 prompts，编码入队、循环驱动、解码返回


分词器封装
	
deepinfer/hugging_face/tokenizer.py
	
121
	
加载 tokenizer.json，校验特殊 Token 布局


调度引擎
	
deepinfer/engine/llm_engine.py
	
1050
	
请求队列、Batch 调度、KV 块管理、任务派发


执行与模型
	
deepinfer/worker/ & model_executor/models/
	
—
	
执行 Transformer 前向计算与采样

**下一篇预告**：在理清 BPE 算法原理后，第二篇将正式进入 DeepInfer 的 Tokenizer 实现——拆解 tokenizer.py（121 行）为什么一行 BPE 代码都没写，却要严格锁定特殊 Token 编号与多模态占位符布局，并分析 DeepSeek V4 中新增的 CompressedTokenizer 模块。

**参考资料**

## 核心论文

- **[1]** Philip Gage. *A New Algorithm for Data Compression*. The C Users Journal, 12(2): 23–38, 1994.（BPE 原始数据压缩算法）
- **[2]** Rico Sennrich, Barry Haddow, Alexandra Birch. *Neural Machine Translation of Rare Words with Subword Units*. ACL 2016. [https://arxiv.org/abs/1508.07909](https://arxiv.org/abs/1508.07909) （首次将 BPE 引入 NLP 子词切分）
- **[3]** Alec Radford, Jeffrey Wu, Rewon Child, David Luan, Dario Amodei, Ilya Sutskever. *Language Models are Unsupervised Multitask Learners*. OpenAI Technical Report, 2019.（GPT-2 论文，提出 Byte-level BPE）
- **[4]** Ashish Vaswani et al. *Attention Is All You Need*. NeurIPS 2017. [https://arxiv.org/abs/1706.03762](https://arxiv.org/abs/1706.03762) （Transformer 原始架构）
- **[5]** Woosuk Kwon et al. *Efficient Memory Management for Large Language Model Serving with PagedAttention*. SOSP 2023. [https://arxiv.org/abs/2309.06180](https://arxiv.org/abs/2309.06180) （vLLM 核心论文，DeepInfer 初始骨架来源）

## 开源项目与代码出处

- **[6]** DeepSeek-AI. *DeepInfer*. [https://github.com/deepseek-ai/DeepInfer](https://github.com/deepseek-ai/DeepInfer) （本篇引用：examples/offline_inference.py、deepinfer/entrypoints/llm.py、deepinfer/hugging_face/tokenizer.py、deepinfer/engine/llm_engine.py）
- **[7]** Hugging Face. *tokenizers*（Rust 高性能分词库）. [https://github.com/huggingface/tokenizers](https://github.com/huggingface/tokenizers)
- **[8]** OpenAI. *tiktoken*（Byte-level BPE 工业实现）. [https://github.com/openai/tiktoken](https://github.com/openai/tiktoken)
- **[9]** Andrej Karpathy. *minbpe*（极简 Byte-level BPE 参考实现）. [https://github.com/karpathy/minbpe](https://github.com/karpathy/minbpe)

---

## 第三部分：评论区总结内容

### 1. 元信息与采样说明

- **原帖链接**：https://x.com/antiAIvo/status/2135705788593406025
- **作者**：纳米AI（@antiAIvo）
- **采样视图**：`relevance`（抓到 6 条，未达 20 条阈值跳过 `recency` 视图）
- **去重总条数**：6 条（未触达 100 条上限）
- **时间跨度（UTC）**：`2026-12-23T15:00:32Z` → `2026-12-24T08:07:53Z`（剔除推荐流后）
- **人工复核说明**：原始抓取混入 4 条 X 推荐流无关热帖（`#2 @zane_os`、`#4 @yinsuecci`、`#5 @GaryAIytb`、`#6 @Remake___`），**已全部剔除**，不计入本帖评论。实际有效评论 **2 条**。

### 2. 总体概览与情绪分布

- **有效评论总计**：2 条
  - 实质人类讨论（选题建议）：1 条（50%）
  - 原作者回复：1 条（50%）
  - 简短互动 / 表情：0 条
  - AI Bot 召唤指令：0 条
  - 疑似引流广告：0 条（另剔除 4 条 X 推荐流无关热帖）

```mermaid
flowchart LR
  A["抓取去重 (6)"] --> B["剔除推荐流无关热帖 (4)"]
  A --> C["实际有效评论 (2)"]
  C --> D["选题讨论 (1)"]
  C --> E["原作者回复 (1)"]
```

**一句话核心结论**：当前有效互动聚焦在后续选题点单——读者希望作者拆解 GLM5.4 loop-Transformer，作者表示已有研究计划但暂未抽出时间。

### 3. 原作者官方补充

- **[@antiAIvo](https://x.com/antiAIvo/status/2136010961983308164)**（2026-12-24T08:07:53Z）：回应读者提问，表示“loop-Transformer 之前想研究下，还没时间”。

### 4. 核心讨论主题归类

#### 主题 1：后续架构解读选题点单（loop-Transformer）

- **[@chenglabman](https://x.com/chenglabman/status/2135752420563275814)**（2026-12-23T15:00:32Z）：希望作者讲讲 `GLM5.4 loop-Transformer`（获作者本人回应已列入意向清单）。

### 5. 实操建议 / 共识提炼

暂无实操争议或补充纠偏；读者可先结合本篇入口文件地图阅读 `deepinfer/entrypoints/llm.py` 并关注系列后续关于 `tokenizer.py` 与 `CompressedTokenizer` 的拆解。
