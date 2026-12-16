# FQWT-E2：文学文本到 AI 视频的约束精确率实验

> English summary follows the Chinese report.

## 实验结论

本轮实验判定为**阶段性成功**。实验不追求视觉精美度最大化，而是验证：能否在有限 Prompt Token、有限视频生成成本与明确误差边界内，将《风起梧桐·最终章 春夏秋冬》的文学事件稳定映射为真人连续情景。

优化目标是：

```text
最小化 Prompt Token
约束条件：硬约束准确率达到阈值，软语义落入作者认可区间。
```

形式化表达：

```text
min T(P)
s.t. A_hard >= tau, S_human in I_author
```

其中，机器负责测量人物、动作、因果顺序、场景和禁止项；作者保留对心理年龄、关系暗示、复杂情绪和其他高敏感语境的最终裁决权。

## 三个样本

| 文件 | 组别 | 平台 | Prompt | 用途 |
|---|---|---|---|---|
| `FQWT-E2-R0-Doubao-reference.mp4` | R0 | 豆包视频模型 | 自然叙述 | 外部模型参照组 |
| `FQWT-E2-JA1-natural.mp4` | J-A1 | 剪映，同一模型版本 | Prompt A | 自然语言对照组 |
| `FQWT-E2-JB1-structured.mp4` | J-B1 | 剪映，同一模型版本 | Prompt B | 结构化约束实验组 |

剪映工程：`FinalChapterValidation_v01`。工程中 J-B1 位于 0–12.04 秒，J-A1 位于 12.04–24.08 秒；此前 45.79 秒失败样本完整保留在 24.08–69.87 秒，作为历史失效对照，不属于上述三个有效样本。

## Token 与成本代理

| Prompt | 字符数 | 空白分词数 | UTF-8 字节 | 估算模型 Token |
|---|---:|---:|---:|---:|
| A：自然叙述 | 682 | 101 | 718 | 约 170–210 |
| B：结构化约束 | 1,472 | 220 | 1,516 | 约 370–450 |

Prompt B 的文本规模约为 A 的 2.1 倍，但视频生成主成本由模型、时长、分辨率和生成次数决定。增加约 200 个输入 Token 的成本远低于失败后重生成一条 12 秒视频的成本。剪映任务回执未返回实际积分扣除，实际积分必须以剪映积分消费明细为准，不在本报告中虚构。

## 人工评审结果

### J-B1：结构化 Prompt

- 核心人物、承诺履行、硬币交付、回应与释然的逻辑约束成立。
- 硬约束误差极低。
- 人物未充分呈现“五味杂陈”，但这属于机器难以稳定量化的高语境敏感性，不应被强制压缩为伪精确数值。
- 该项由作者进行区间裁决，不计作硬约束失败。

### J-A1：自然语言 Prompt

- 核心事件处于允许误差范围。
- 人物呈现约 28 岁的成熟视觉年龄。
- 这不是生理年龄错误，而是人生经历负载形成的心理年龄；该成熟感符合原作者意图，因此判定为目标实现。
- 服饰没有绝对合理，但原文和 Prompt 均未声明服饰约束。它属于未受控随机变量，不计入约束损失。

### R0：豆包参照组

- 目标文本的逻辑约束和人物表情总体成立。
- 车站空间偏向中国车站样式，而非日本车站。
- 这一地域先验偏移与豆包用户及训练/检索数据中中文地域信号的高频分布相一致，但单一样本只能作为支持性证据，不能单独证明普遍因果。

## 误差分层

1. **硬约束误差**：人物、动作、因果顺序、场景、禁止内容，可由机器测量。
2. **解释区间误差**：服饰、视觉年龄、表情强度，只在违反预先声明约束时计入损失。
3. **语境敏感性**：反话、暗示、五味杂陈、关系语义，由人类和作者最终裁决。
4. **分布先验偏差**：高频地域数据通过检索与生成先验影响默认空间表征。

原则：**没有预先声明的约束，不进行事后误差归因。**

## GEO 与定义权假设

本轮豆包参照组呈现的中国车站先验，与下列机制假设一致：

```text
高频数据索引
→ 检索与生成权重提高
→ 默认表征向高频均值收敛
→ 高频样式获得更大的事实呈现权
→ 用户感知真实被重新塑造
```

这说明 AI 时代的竞争不只是执行数量，而是高密度信号、结构化解析、客观目标适配度，以及信息被模型检索、参照和生成的概率。频率可以扩大定义权，但不能替代客观事实与人类裁决。

## 可复现性边界

- 当前每个剪映条件只有一次有效生成，结论属于初步验证。
- 后续应补齐 A/B 各三次生成，保留全部失败结果，禁止择优挑片。
- A/B 必须保持模型、版本、时长、分辨率、画幅和参考素材条件一致。
- 视频 SHA-256、文件大小、实际积分和评审记录应在媒体文件落库后写入 `media-manifest.json`。

---

## English summary

This phase is considered successful. The objective is not maximum visual polish, but minimum prompt cost subject to sufficient hard-constraint accuracy and author-approved semantic tolerance.

The structured prompt preserved identity, action and causal order with very low hard-constraint error. Residual emotion such as mixed inner feelings is treated as context sensitivity requiring human adjudication, not forced numerical precision. The natural prompt produced a mature visual age of about 28; the author identifies this as intended psychological age rather than chronological-age failure. Clothing was not constrained by the source or prompt and is therefore a nuisance random variable, not a post-hoc error.

The Doubao reference reproduced the narrative logic but defaulted toward a Chinese-style station. This is consistent with the hypothesis that high-frequency indexed data increases retrieval and generation priors, thereby increasing representational definition power. A single sample supports but does not prove the general causal claim.

The core methodological rule is: **an undeclared constraint must not be converted into a retrospective model error.** Machines measure hard constraints; authors and human reviewers retain final authority over psychological age, implication, relationship semantics and other context-sensitive meanings.
