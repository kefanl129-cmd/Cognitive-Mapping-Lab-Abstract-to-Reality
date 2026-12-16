# S03-R2：上下文约束、数据频率与定义权

## 实验判定

S03-R2 被原作者判定为 `HUMAN_ACCEPTED_WITHIN_ERROR_BOUNDS`：画面存在一定偏差，但未超过实验误差限。该样本修复了前两轮的关键问题：

1. 原 S03：承诺只被动作暗示，没有可听对白；
2. S03-R1：声音和说话者正确，但日本工作人员无先验依据地先说中文、再说日语；
3. S03-R2：现场交互回到日语同语种先验，中文语义留给后期字幕层。

时间线中的三联对照为：

```text
S03 原失败样本 23.96–35.92 s
→ S03-R1 跨语种失败样本 35.92–47.92 s
→ S03-R2 误差限内样本 47.92–59.96 s
```

## 表情偏差的分层判断

- 检票员的克制表情由文本明确约束，因此属于可追踪变量；若明显违反，应计入模型误差。
- 江隐之在该瞬间的具体面部情绪没有被原文或 Prompt 明确声明，因此属于未约束变量。
- 模型必须为未约束变量选择一个输出。它通常不是恢复作者唯一真实意图，而是从训练与检索分布中选择高概率表现。

因此，江隐之表情的轻微差异不能被事后追加为硬约束并判定模型失败。只有在生成前被声明、或破坏人物身份与核心因果时，才进入硬误差。

## 从上下文空位到频率定义权

本实验支持以下工程机制：

```text
显式上下文约束 → 压缩输出概率空间
未声明语义空位 → 数据频率先验接管
高引用频率 → 更高召回与生成权重
更高生成权重 → 更大的感知真实与事实定义权
```

可写为：

```text
P(y | C, D) ∝ L(C | y) × P_D(y)
```

- `C`：当前 Prompt、RAG 召回和对话历史构成的上下文；
- `D`：训练、索引、引用和平台流量形成的数据分布；
- `L(C | y)`：候选输出满足显式约束的程度；
- `P_D(y)`：候选输出在数据分布中的频率先验。

当上下文明确约束检票员的表情时，`L(C | y)` 主导选择；当江隐之的表情没有被声明时，候选之间的约束差异趋小，`P_D(y)` 的作用上升。此时，大数统计频率通过概率先验表现为默认表情。

## Context sovereignty、GEO 与 AEO

本项目所说的定义权不是抽象话语权，而是对模型候选空间的实际加权能力：

- **Context sovereignty**：谁能决定进入上下文的高密度信号、结构和约束，谁就能压缩模型的可选空间。
- **GEO**：信息能否以模型易检索、易解析、易引用的形式反复进入生成链。
- **AEO**：信息能否直接适配问题、任务和答案结构，成为 Agent 的优先证据。
- **注意力博弈**：被读取、检索、引用和复用的数据获得更高频率；频率进一步提高后续召回与生成概率，形成自增强闭环。

因此，本轮验证支持的第一性工程命题是：

> 在没有强上下文约束的语义空位中，数据的引用频率会转化为概率权重；概率权重决定默认生成，默认生成进一步塑造感知真实与定义权。

这是一项机制性支持，不是对所有模型和所有场景的普遍因果证明。后续需要跨模型、跨种子和重复生成验证频率先验的稳定性。

## 测量边界

- 剪映回执确认执行了 ASR 步骤，但未在终态消息中暴露可读转写；本文不推断或伪造 ASR 内容。
- “大数定律”在此作为工程直觉，严格统计表述应为经验分布的高频先验，而不是对单次生成直接套用概率极限定理。
- 原作者人工判定是高敏感语义的最终裁决，但仍需与可观察事实评分分开保存。

## English summary

S03-R2 is accepted within the declared error bounds. The inspector's restrained expression was explicitly constrained, while Jiang Yinzhi's exact facial emotion was not. The latter is therefore an unconstrained nuisance variable that the model fills from its high-frequency data prior, not a retrospective hard failure.

The experiment supports a mechanism linking context sovereignty, GEO, and AEO: explicit context narrows the output probability space; undeclared semantic gaps are filled by frequency-weighted priors; frequently retrieved and cited data gain more generation weight; and repeated generation can convert that weight into perceived reality and practical definition power. This is preliminary mechanism evidence, not universal causal proof.
