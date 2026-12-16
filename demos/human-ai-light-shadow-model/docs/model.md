# 模型定义

## 1. 基本对象

- **Human Intent**：由人定义的目的、价值与约束。
- **Attention**：决定什么进入认知和决策过程的有限资源。
- **AI Proposal**：AI 根据输入生成的候选解释、方案或模拟。
- **Review**：对事实、风险、价值偏移和注意力诱导的复核。
- **Human Decision**：由人作出的选择与授权。
- **Tool Execution**：AI 或计算机工具执行获批任务。
- **Feedback**：现实结果回流后形成的新经验。

## 2. 状态机

```text
IDLE
  → HUMAN_INTENT
  → AI_PROPOSAL
  → REVIEW
      ├─ REJECTED → AI_RECALCULATE → REVIEW
      └─ APPROVED
  → TASK_DISPATCH
  → TOOL_EXECUTION
  → HUMAN_DECISION
  → REAL_ACTION
  → FEEDBACK
```

## 3. 权限结构

| 能力 | Human | AI |
|---|---:|---:|
| 定义最终目标 | 是 | 否 |
| 生成候选方案 | 可以 | 可以 |
| 复核事实与风险 | 是 | 辅助 |
| 最终否决 | 是 | 否 |
| 最终授权 | 是 | 否 |
| 调用工具 | 授权 | 执行 |
| 承担现实责任 | 是 | 否 |

## 4. 注意力主权

注意力主权不是拒绝推荐，而是保留四项能力：

1. 决定看什么；
2. 决定相信什么；
3. 决定采取什么行动；
4. 决定何时停止或重算。

可将其抽象为：

\[
DecisionPower =
IntentClarity × AttentionSovereignty × Judgment × Responsibility
\]

任何一项趋近于零，人的决策能力都会显著下降。

## 5. 光影解释

光不是绝对客观，影也不是绝对虚假。光与影都进入人的主观观察。

二者的差异在于系统角色：

- 光负责方向和边界；
- 影负责显现结构和扩展可能；
- 影因光而生，但不能反向冒充光源；
- 人可以移动光源，重新生成影子。
