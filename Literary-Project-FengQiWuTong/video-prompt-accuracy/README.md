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

### 输出模态约束

“对白意图被画面表达”不等于“对白已经被说出”。从 `0.2.0` 起，每个场景必须显式声明输出模态：`visual`、`audible_speech`、`ambient_audio` 和 `subtitles`。当 `audible_speech=true` 时，还必须声明说话者、台词、语言、是否要求逐字准确，以及是否允许旁白或字幕替代。

可听对白的默认硬规则：

- 指定人物必须真实开口并产生清晰可听的人声；
- 手势、表情、镜头暗示、旁白和字幕不得替代人物对白；
- “禁止画面文字”只禁止视觉文字，不得被解释为禁止声音；
- 模型或工具不支持可靠音频时必须记录能力缺口，不得把语义实现误报为对白实现；
- 在固定时长下优先保障对白，必要时减少动作节点，而不是继续压缩台词。

因此对白至少拆成三个独立指标：语义意图、可听声音实现、说话者对齐。要求逐字说出时再测量台词准确率。

### 语种交互与贝叶斯先验

同语种交互是默认高先验事件；陌生人物之间的跨语种直接交流是低先验事件。结构化 Prompt 不得因为原文用中文记录对白，就推断外国角色实际说中文。中文可能只是作者对外语对白的语义转写。

设 `H_same` 为同语种交互，`H_cross` 为跨语种交互，证据为 `E`：

```text
P(H_cross | E) ∝ P(E | H_cross) × P(H_cross)
```

默认 `P(H_cross)` 较低。只有存在明确证据时，才允许提高跨语种交互的后验概率：

- 角色被声明具备对应外语能力；
- 剧情明确发生语码切换；
- 存在翻译者、字幕、翻译设备或共同第三语言；
- 原文明确说明角色实际使用该语种，而非仅做语义翻译。

缺少上述证据时，地点与角色身份决定现场口语；源文本的中文释义进入后期字幕轨，不进入外国角色的口语轨。任何未经先验支持的跨语种对白均标记为 `UNSUPPORTED_CROSS_LANGUAGE_INTERACTION`。即使音轨、口型和对白语义均正确，端到端样本仍失败。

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

### Output-modality constraint

Preserving dialogue intent visually is not equivalent to generating spoken dialogue. Each scene must declare whether visual output, audible speech, ambient audio, and subtitles are required. If audible speech is required, the speaker, wording, language, verbatim requirement, and permitted substitutes must be explicit. Gesture, narration, or subtitles cannot satisfy a declared character-speech constraint.

### Language-interaction prior

Same-language interaction is the default high-prior event. Direct cross-language interaction between strangers has a low prior and requires explicit evidence: multilingual ability, code-switching context, an interpreter, subtitles, a translation device, or a shared third language. Source-language narration may be a semantic translation rather than the language actually spoken by a character. Unsupported cross-language speech is a critical failure even when audio, lip motion, and dialogue intent are otherwise correct.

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

### Protagonist focalization and footprint continuity

A continuous story requires more than visually similar adjacent shots. Each scene carries a protagonist-footprint state: place, time, body/fatigue, clothing, carried objects, known information, active intention, unresolved obligations, and affective residue. New state may enter only through direct perception, bodily action, carried state, a memory trigger, explicit disclosure, or bounded inference.

Chinese narration can compress causal links through parataxis, deixis, subject omission, and contextual ellipsis. This is useful only while the protagonist's path remains recoverable. A video prompt must externalize the omitted bridge without inventing interior psychology. Any focalizer change requires an observable spatial, temporal, causal, or thematic handoff.

Earlier clips did not enforce this gate. They remain evidence for local character, action, language, and shot constraints, but they are not evidence that full-chapter narrative continuity has been established.

- `experiment-schema.json` — machine-readable experiment record.
- `human-perception-rubric.json` — blind human-review instrument.
- `samples/` — future Prompt, generation metadata and review results; no generated sample is present yet.
