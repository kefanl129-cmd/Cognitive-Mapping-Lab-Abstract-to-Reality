# AI 上下文重力动态模型 / AI Context Gravity Dynamic Model

## 中文版

### 项目定位

本子项目属于认知建模母项目中的跨领域验证板块。它不是为了建立一种新的大模型架构，而是为了说明 AI 时代真正发生竞争的位置：有限上下文中的高密度信号、结构化解析、目标适配度，以及由此形成的上下文定义权。

52 秒动态模型呈现以下循环：

`频率 → 惯性 → 资源分配 → 数据重力 → 上下文定义权 → 感知真实`

RAG 的事实证据、偏序关系、连通性与目标约束构成校正闸门，用来区分“更容易被看见”和“获得有效定义权”。动态模型最后接入《风起梧桐》最终章 E1 本地盲测：193 字结构化上下文与 339 字原始上下文的对照实验。

### 今日阶段结论：子项目初步成功

2026-12-15，本子项目完成了从文学文本、约束切割、RAG 检索、局部模型盲测到动态空间建模的初步闭环。实验结果标记为 `PRELIMINARY_SUPPORTED`。

当前实验支持的结论是：

> 在既定场景、既定约束集和本地模型条件下，压缩后的结构化上下文具有更高的约束密度，能够更稳定地保留事实锚点、因果顺序、人物身份、对白关系与决策动机。

这说明工程压缩可以提升生成过程的可控性，但它不等于中文文学表达质量得到提升。

### 跨领域边界：工程压缩不等于文学凝练

此前实验无法证明“压缩后的文本表达更优”，原因不只是信息损失，还涉及中文与英文不同的语境机制。

- 英文技术表达通常更容易拆解为显式的主谓宾、因果链与客观数据流。结构压缩后，主要逻辑仍可能被稳定保留。
- 中文文学语境天然包含更强的主观位置、关系省略、语气、意象、含混性和文化联想。同一个词可能同时承载事实、情绪与文化暗示。
- 现代中文经过工程压缩后可以更加精炼、更适合检索和模型约束，却不必然更具文学性。
- 文言文、诗词歌赋能够在短篇幅中维持较高审美密度，是因为其依赖成熟的韵律、意象、典故和共享文化编码；普通删减无法复制这种凝练机制。

因此必须区分两个目标：

`工程压缩 → 提高约束密度、检索效率与生成稳定性`

`文学凝练 → 保持或提升语义、情感、意象、节奏与审美余量`

二者可以在“高密度表达”上发生局部结构映射，但不能被视为同一个优化问题。前者可以通过事实锚点、偏序图、RAG 和自动指标验证；后者仍需要文学判断、文化语境与人工评审。

更严谨的实验结论是：

> 193 字结构化上下文在当前任务中表现出更高的约束保持能力，但不构成中文文学表达优于原文的证据。压缩提高了工程可控性，同时可能损失中文语境中的情感、意象、含混性与审美余量。

这项边界判断本身，就是文学工程、数理建模与 AI 生成之间的跨领域判断力。

### 下一板块：AI 视频 Prompt 精确率

下一阶段从“文本上下文约束是否准确”推进到“AI 视频 Prompt 是否准确地转译文本约束”。验证链条为：

`文学文本 → 结构化视频 Prompt → AI 视频生成 → 人工感知评审 → 偏差回写`

下一阶段重点测量：

1. Prompt 对人物身份、关系、动作、场景和因果顺序的保留率。
2. 生成视频对 Prompt 中硬约束与软语境的执行准确率。
3. 人工观看后对人物连续性、情景连贯性、对白语义和原文一致性的感知判断。
4. 工程指标与人工感知之间的偏差，并将偏差回写到文学工程约束体系。

人工感知不是替代客观测量，而是验证“模型执行结果是否被人类理解为原文本所要求的情景”。这将形成第二阶段闭环：Prompt 精确率、视频实现率和人工感知一致性。

### 文件

- `source/index.html`：确定性、可编辑的动态模型源码
- `production-plan.md`：镜头序列与主张边界
- `project.json`：1920×1080、30 fps、52 秒时间线
- `exports/context-gravity-dynamic-model-final.mp4`：动态模型成片
- `REVIEW.md`：技术验证、视觉复核与适用边界

---

## English Version

### Project Position

This subproject is a cross-domain validation component of the parent cognitive-modeling project. Its purpose is not to introduce a new foundation-model architecture. It explains where competition actually occurs in the AI era: high-density signals inside a limited context, structural parsing, objective alignment, and the resulting power to define context.

The 52-second deterministic model visualizes the loop:

`frequency → inertia → resource allocation → data gravity → context sovereignty → perceived reality`

RAG evidence, partial-order relations, connectivity, and objective constraints form a correction gate between being highly visible and acquiring valid definition power. The final sequence connects the model to the local E1 blind experiment based on the final chapter of *Feng Qi Wu Tong*: a 193-character structured context compared with a 339-character original context.

### Today's Result: Preliminary Success of the Subproject

On 2026-12-15, this subproject completed an initial closed loop from literary text, constraint segmentation, RAG retrieval, and local-model blind testing to dynamic spatial modeling. The result is labeled `PRELIMINARY_SUPPORTED`.

The experiment supports the following scoped conclusion:

> Under the declared scene, constraint set, and local-model conditions, compressed structured context has higher constraint density and more reliably preserves factual anchors, causal order, character identity, dialogue relations, and decision motives.

This means that engineering compression can improve controllability. It does not mean that compressed Chinese has superior literary expression.

### Cross-domain Boundary: Engineering Compression Is Not Literary Condensation

The experiment cannot establish that compressed text is more expressive. The limitation is not only information loss; it also concerns the different contextual mechanisms of Chinese and English.

- English technical prose is often easier to decompose into explicit subject–verb–object structures, causal chains, and objective data flows. Structural compression may preserve its main logic.
- Chinese literary context relies more heavily on subjective position, relational omission, tone, imagery, ambiguity, and cultural association. A single word may carry factual, emotional, and cultural information simultaneously.
- Engineering compression can make modern Chinese more concise and more suitable for retrieval and model constraints, but it does not necessarily make the text more literary.
- Classical Chinese prose and poetry can preserve high aesthetic density in a short form because they rely on established rhythm, imagery, allusion, and shared cultural encoding. Ordinary deletion cannot reproduce this mechanism.

Two objectives must therefore remain separate:

`engineering compression → higher constraint density, retrieval efficiency, and generation stability`

`literary condensation → preserved or improved semantic, emotional, imagistic, rhythmic, and aesthetic density`

The two may partially map onto each other through high-density expression, but they are not the same optimization problem. The former can be tested with factual anchors, partial-order graphs, RAG, and automatic metrics. The latter still requires literary judgment, cultural context, and human review.

A more rigorous conclusion is:

> The 193-character structured context shows stronger constraint retention in the current task, but it does not provide evidence that its Chinese literary expression is superior to the original. Compression improves engineering controllability while potentially reducing emotion, imagery, ambiguity, and aesthetic openness.

Recognizing this boundary is itself a form of cross-domain judgment across literary engineering, mathematical modeling, and AI generation.

### Next Module: AI-video Prompt Accuracy

The next phase moves from “whether textual context constraints are accurate” to “whether an AI-video prompt accurately translates those constraints.” The validation chain will be:

`literary text → structured video prompt → AI-video generation → human perceptual review → deviation feedback`

The next module will measure:

1. Retention of character identity, relationships, actions, settings, and causal order in the prompt.
2. Accuracy with which the generated video executes hard constraints and soft context.
3. Human judgments of character continuity, situational coherence, dialogue semantics, and consistency with the source text.
4. Deviations between engineering metrics and human perception, with those deviations fed back into the literary-engineering constraint system.

Human perception does not replace objective measurement. It tests whether people perceive the generated result as the situation required by the source text. This creates the second closed loop: prompt accuracy, video realization accuracy, and human-perception consistency.

### Files

- `source/index.html` — deterministic editable animation source
- `production-plan.md` — sequence and claim boundary
- `project.json` — 1920×1080, 30 fps, 52-second timeline
- `exports/context-gravity-dynamic-model-final.mp4` — rendered dynamic model
- `REVIEW.md` — technical verification, visual review, and scope limitations
