# E2 首个 AI 视频 Prompt 精确率样本（冻结包）

状态：`FROZEN_BEFORE_GENERATION`

场景路径：`N10 → N11 → N12`

目标时长：12 秒；画幅：16:9；类型：真人连续情景；不使用字幕、标题、界面文字或照片轮播。

本包在生成前冻结，用于避免观看结果后反向修改标准。A/B 两个 Prompt 表达同一事件：A 保留自然叙述顺序，B 使用结构化约束。生成时必须保持模型、版本、时长、画幅、种子策略、生成次数和预算一致。

## 文件

- `constraints.json`：原文事实、偏序、硬约束、软语境与关键失败条件。
- `prompt-A-natural.txt`：自然语言对照 Prompt。
- `prompt-B-structured.txt`：结构化实验 Prompt。
- `blind-review-packet.json`：生成前冻结的盲评问题，不包含 A/B 优劣结论。
- `freeze-manifest.json`：冻结文件的 SHA-256 清单，防止结果生成后修改标准。
- `generation-plan.json`：六次生成计划；模型、版本与预算锁定前保持等待状态。

## 生成后记录

每组至少生成 3 次。所有结果均保留，包括失败结果。文件建议命名：

`E2-A-r01.mp4`、`E2-A-r02.mp4`、`E2-A-r03.mp4`

`E2-B-r01.mp4`、`E2-B-r02.mp4`、`E2-B-r03.mp4`

生成完成后再揭盲计算 PPA、VRA、HPC 和损失向量。
