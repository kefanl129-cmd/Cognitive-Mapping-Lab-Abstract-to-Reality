# AI 视频 Prompt 精确率 / AI-video Prompt Accuracy

## 中文

### 研究问题

本模块不比较视频精美度，也不把播放量、风格强度或视觉奇观当作成功标准。它验证一个更基础的问题：结构化 Prompt 能否把文学文本中的人物、关系、动作、场景、对白语义和因果顺序准确传递给视频生成模型，并使生成结果被人工观看者识别为原文要求的情景。

验证链：

`文学文本 → 声明约束 → 结构化 Prompt → AI 视频 → 人工感知 → 偏差回写`

### 三层精确率

1. **Prompt 精确率（PPA）**：Prompt 对原文声明约束的覆盖率，不评价语言是否华丽。
2. **视频实现率（VRA）**：视频可观察内容对 Prompt 约束的执行率。
3. **人工感知一致性（HPC）**：评审者能否从视频中识别出目标人物、关系、动作、场景、对白意图与因果顺序。

基础指标：

`PPA = Prompt 中正确表达的约束权重 / 原文声明约束总权重`

`VRA = 视频中正确实现的约束权重 / Prompt 声明约束总权重`

`HPC = 人工正确感知的约束权重 / 视频应呈现的约束总权重`

端到端一致性：

`E2E = PPA × VRA × HPC`

乘积用于暴露串联系统中的短板，不表示三个阶段彼此独立。正式结果必须同时报告损失向量，不能只报告一个总分。

### 最小实验设计

- 实验对象：《风起梧桐》最终章中的一个连续情景单元。
- 单样片时长：建议 8–15 秒；先验证单一因果动作，再扩展连续场景。
- 对照组 A：接近原文顺序的自然语言 Prompt。
- 实验组 B：由事实锚点、偏序关系、人物身份和目标动作构成的结构化 Prompt。
- 其他条件：同一模型、版本、种子策略、画幅、时长、生成次数和预算上限。
- 最低重复：每组 3 次；初步结论不得跨模型外推。
- 盲评：评分时隐藏 A/B 条件和 Prompt 来源。

### 硬约束与软语境

硬约束用于判断事实执行：

- 人物身份与数量
- 人物之间的关系
- 场景和时间
- 可观察动作
- 关键物件
- 事件先后与因果关系
- 禁止出现的错误内容

软语境用于判断文学转译：

- 情绪方向与强度
- 人物间距离和权力位置
- 动作节奏
- 对白意图
- 镜头应保留的含混性
- 与原文一致的审美余量

硬约束可以相对客观地标注；软语境必须由人工评审，并记录不确定性。二者不得混合成一个无边界的“观感分”。

### 人工感知原则

人工感知不是用主观偏好替代测量，而是验证视频输出是否产生了目标语境。评审者先回答可观察事实，再回答关系、意图和情绪；最后才评价整体一致性。画面精美但人物、因果或对白意图错误，应标记为“视觉通过、内容偏离”。

### 成功条件

第一轮仅在以下条件同时满足时标记为 `PRELIMINARY_SUPPORTED`：

- PPA ≥ 0.85；
- 硬约束 VRA ≥ 0.80；
- HPC ≥ 0.75；
- 没有关键人物身份或核心因果关系错误；
- 所有失败样本和偏差均被保留，不进行成功样本筛选。

阈值是首轮工程判据，不是普遍规律。完成首轮后再根据误差分布校准。

## English

### Research Question

This module does not compare visual polish, style intensity, spectacle, or traffic performance. It tests whether a structured prompt accurately transfers characters, relationships, actions, settings, dialogue intent, and causal order from literary text into a video-generation model, and whether human viewers perceive the generated result as the situation required by the source text.

Validation chain:

`literary text → declared constraints → structured prompt → AI video → human perception → deviation feedback`

### Three Accuracy Layers

1. **Prompt Precision/Accuracy (PPA):** weighted coverage of declared source constraints by the prompt.
2. **Video Realization Accuracy (VRA):** weighted execution of prompt constraints in observable video content.
3. **Human Perception Consistency (HPC):** the degree to which reviewers correctly identify the intended characters, relationships, actions, setting, dialogue intent, and causal order.

Core metrics:

`PPA = correctly expressed prompt-constraint weight / total declared source-constraint weight`

`VRA = correctly realized video-constraint weight / total prompt-constraint weight`

`HPC = correctly perceived constraint weight / total constraint weight expected on screen`

End-to-end consistency:

`E2E = PPA × VRA × HPC`

The product exposes weak links in the serial pipeline; it does not imply statistical independence. Every result must also report a loss vector rather than a single aggregate score.

### Minimal Experiment

- Unit: one continuous scene unit from the final chapter of *Feng Qi Wu Tong*.
- Clip duration: 8–15 seconds; validate one causal action before expanding to longer continuity.
- Control A: a natural-language prompt close to the source order.
- Treatment B: a structured prompt built from factual anchors, partial-order relations, identity, and target actions.
- Controlled conditions: model, version, seed policy, aspect ratio, duration, repetitions, and budget ceiling.
- Minimum repetition: three generations per condition; no cross-model generalization from the first round.
- Blind review: conceal condition labels and prompt provenance during scoring.

### Success Rule

The first round may be labeled `PRELIMINARY_SUPPORTED` only if all conditions hold:

- PPA ≥ 0.85;
- hard-constraint VRA ≥ 0.80;
- HPC ≥ 0.75;
- no critical character-identity or core-causality failure;
- all failed and deviating samples are retained without cherry-picking.

These thresholds are first-round engineering criteria, not universal laws. They must be recalibrated after observing the error distribution.

## Files

- `experiment-schema.json` — machine-readable experiment record.
- `human-perception-rubric.json` — blind human-review instrument.
- `samples/` — future Prompt, generation metadata and review results; no generated sample is present yet.
