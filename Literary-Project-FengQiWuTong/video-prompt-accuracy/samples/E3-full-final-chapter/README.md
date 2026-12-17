# E3：最终章全文 AI 视频约束验证

## 目标

本实验将《风起梧桐·最终章 春夏秋冬》全文映射为连续真人情景，而不是把文本逐句转成互不相关的图片。原文保持只读，来源为 `../../../source-text/最终章_春夏秋冬.md`。

E2（N10–N12）已经证明局部因果链可以在误差限内实现。E3 将验证范围扩展到最终章全文，并重点测量：

1. 跨场景人物与空间连续性；
2. 对白、动作和因果顺序的硬约束实现率；
3. 日记、回忆、反思和现实事件之间的叙事转换；
4. 最低 Prompt 成本下的端到端表达准确率；
5. 机器可测约束与作者裁决语义之间的边界。

## 制作范围

- 8 个连续生成单元，每单元目标 12 秒，总目标时长约 96 秒；最终剪辑允许在 75–100 秒区间内调整。
- E3-S06（N10–N12）复用已经完成的 E2 有效样本，不重复生成。
- 其余 7 个单元按 `scene-plan.json` 生成。
- 真人、写实、16:9、720p、24 fps；不在生成画面中嵌入字幕或可读文字。
- 原文诗句、日记和多语对白在剪辑阶段使用 UTF-8 SRT 或人工校验文本轨，不让视频模型绘制汉字或日文。

## 核心约束

### 硬约束

- 江隐之是贯穿早稻田与成田机场段落的同一人物。
- 陆之昂只作为记忆对象出现，不与现实中的江隐之直接互动。
- 成田机场链条必须保持偏序：末班车与欠款 → 工作人员放行 → 寻找便利店失败 → 发现硬币 → 酒店/承诺抉择 → 独自返回 → 交币与致歉 → 工作人员点头。
- 清晨老夫妻是新人物，不得误接为江隐之与陆之昂。
- 关键金额、距离、时间、地点和人物数量不得擅自改写。

### 作者裁决区

- “五味杂陈”“如沐春风”等复杂情绪不强制转换成单一夸张表情。
- 人物视觉年龄允许根据心理年龄和经历呈现，只要不破坏身份与关系。
- 原文未声明的服饰细节属于随机变量，不追溯标记为模型错误。
- 暗示、关系距离和心理成熟度由作者保留最终裁决权。

## 成本策略

只对结构化生产 Prompt 进行一次正式生成。自然语言 Prompt A 不再覆盖全文重复生成，而以 E2 作为局部对照。这样把新增生成量从 14 条降为 7 条，同时保留对照证据。

优化目标：

```text
minimize generation_cost + prompt_size
subject to PPA >= 0.85, VRA_hard >= 0.80, HPC >= 0.75
and no critical identity or causal-order failure
```

## 文件

- `scene-plan.json`：全文切割、时长、事实锚点和偏序关系。
- `continuity-bible.json`：人物、地点、道具和跨镜头状态。
- `generation-manifest.json`：生成队列、复用项和验收状态。
- `batch-01-author-review.json`：S01/S02 的原作者人工感知验收记录。
- `S03-R2-context-frequency-result.md`：语言先验修复及未声明表情由数据频率补全的实验结论。

## 当前状态

`BATCH_01_HUMAN_ACCEPTED`：E3-S01 与 E3-S02 已生成并由原作者验收。S01 与最初设想高度一致，S02 的故事感成立，整体人工评价接近满分；不再重生成。E3-S06 已有 E2 样本，其余单元等待逐批生成和人工验收。

S03 调试链已经形成三联样本：原 S03 缺少可听对白；S03-R1 修复声音但违反跨语种交互先验；S03-R2 采用日语同语种交互，人工判定存在偏差但未超过误差限。R2 中检票员表情受到 Prompt 约束，而江隐之表情未被原文明确声明，因此后者属于模型依据高频数据先验补全的随机变量，不作为追溯性模型错误。

## S05：内容信号与文化先验偏差

E3-S05 已生成并落轨于 `71.96–84.00 s`。硬币发现、望向酒店、转身返回车站的因果链成立；画面无字幕、无乱码。人工观察认为距离感和人物挣扎感不明显，但原文本并未提供足够强的可观察动作与空间证据，因此本样本标记为“内容信号不足”，而非模型量化失败。

前序日文同语种对答还使人物动作更接近日本影视剧与日漫男性主角的高频表演先验。该结果支持本项目关于 GEO、上下文主权与注意力定义权的工作命题：显式约束缺失时，被上下文激活且索引频率更高的文化模式会获得局部定义权。完整记录见 `S05-context-geo-attention-result.md`。

### 导出视频

- [`results/media/FQWT-E3-through-S05-full-timeline.mp4`](results/media/FQWT-E3-through-S05-full-timeline.mp4)：包含 S01–S05 及保留对照样本的完整时间线导出，约 153.88 秒，13,463,893 bytes。
- SHA-256：`B8AE27792E33B777240DD5945D6365619A7C3910754427DD73DEA697050878C2`
- S05 观察区间：`00:01:11.96–00:01:24.00`。

## S07：原文本与结构化文本对照

S07 已完成人工评审。A（原文本）得分为 75/80/75/50，因中日语混用与说唱式中文节奏被判定为超过误差限；B（结构化文本）得分为 80/80/85/85，由原作者判定未超过误差限。

本轮正确的单样本导出为 [`results/media/FQWT-E3-S07-B-structured-15s.mp4`](results/media/FQWT-E3-S07-B-structured-15s.mp4)，时长 15 秒。此前约 3 分钟的文件属于完整时间线，不能作为 S07 单样本。完整记录见 [`S07-AB-human-review.md`](S07-AB-human-review.md)，Pages 入口见 [`../../../../docs/experiments/fqwt-e3-s07/`](../../../../docs/experiments/fqwt-e3-s07/)。

Token 与积分消耗尚无平台可审计数值，暂不估算。把样本延长到 17 秒会超出 Seedance 2.0 Mini 的 15 秒上限并触发模型升级，因此该复验必须标记为跨模型实验，而不是纯时长实验。

## English summary

E3 expands the validated N10–N12 pilot to the complete final chapter. The chapter is divided into eight continuous live-action units of about 12 seconds each. The validated E2 clip is reused as S06, leaving seven new generations. Hard facts, identity, dialogue intent, and causal order are machine-scored; psychological age, implication, relational distance, and complex emotion remain under author adjudication. Text is added only during editing to prevent generated-character corruption.
