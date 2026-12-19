# 注意力空间博弈 · 动态多拟态

[AI 短剧样本、金融人格与棋盘规则](docs/attention-evidence.md) · 五组 65 条问答、DeepSeek 逐轮编码、份额测试与韩国 Primer 参照设计。

## 三个项目入口：可拆开，也可融合

| 项目 | 简单描述 | 在线 Demo | 项目说明 |
| --- | --- | --- | --- |
| ROS1→ROS2 动态系统 | **宏观空间、增量博弈**：从 ROS1 的高并发、熵增与死锁风险演化到 ROS2 的分布式动态平衡。 | [打开 ROS Demo](https://kefanl129-cmd.github.io/Cognitive-Mapping-Lab-Abstract-to-Reality/ros2-lingxi/demos/ros-evolution-polymorphic-demo.html) | [ROS 子项目](https://github.com/kefanl129-cmd/Cognitive-Mapping-Lab-Abstract-to-Reality/tree/main/ros2-lingxi) |
| 注意力空间博弈 | **微观空间、存量博弈**：有限注意力在 C/S/J 与混合人格间持续重分配。 | [打开注意力 Demo](https://kefanl129-cmd.github.io/Cognitive-Mapping-Lab-Abstract-to-Reality/attention-spatial-polymorphic-game/) | [注意力子项目](https://github.com/kefanl129-cmd/Cognitive-Mapping-Lab-Abstract-to-Reality/tree/main/attention-spatial-polymorphic-game) |
| ROS × 注意力融合系统 | **宏观—微观共演化**：宏观改变容量与边界，微观拥塞和退出反向生成系统熵。 | [打开融合 Demo](https://kefanl129-cmd.github.io/Cognitive-Mapping-Lab-Abstract-to-Reality/macro-micro-coevolution/) | [融合项目](https://github.com/kefanl129-cmd/Cognitive-Mapping-Lab-Abstract-to-Reality/tree/main/macro-micro-coevolution) |

**拆开时**，两个子项目都有完整理论和独立 Demo；**融合时**，二者通过 `K / regulation / ambiguity / congestion / entropy` 状态接口耦合。


> Cognitive Mapping Lab 子项目：把有限注意力竞争建模为可计算、可交互、可验证的时变空间博弈。

**状态：理论建模完成 / GitHub Pages 动态 Demo 已发布**

[▶ 打开在线动态 Demo](https://kefanl129-cmd.github.io/Cognitive-Mapping-Lab-Abstract-to-Reality/attention-spatial-polymorphic-game/)

## 与首个开源金融项目的融合

本项目继承 [Ivan-Lee / Matcha Quant AI](https://github.com/kefanl129-cmd/Ivan-Lee) 的行为金融与人格方差框架，把“三兄弟的投资方式”映射为动态空间中的三类元策略：

| 人格 | 金融目标 | 动力学策略 | 核心含义 |
| --- | --- | --- | --- |
| 老大 | 低风险、低收益 | **C 型保守策略** | “幸福是最小的方差”：追求资本保存、稳定和可预测性 |
| 老二 | 长期复利 | **S 型复利策略** | 相信复利的奇迹：前期积累、跨越拐点、进入长期增长 |
| 老三 | 非线性期权 | **J 型冒进策略** | “自由是期权的非线性”：拥抱凸性和尾部机会，同时承担高波动与路径风险 |

原项目回答“不同风险人格如何配置资本”，本项目进一步回答“这些人格进入有限注意力、环境漂移和退出壁之后，如何竞争、共存或坍缩”。

## 可视化内容

- 三兄弟 C/S/J 金融人格与第四种条件混合策略
- 六边形时变棋盘：普通空间、枢纽、陷阱、吸收壁
- GRPO 相对优势与严格归一化注意力份额
- 负面积分、信誉、模仿度及监测/黑天鹅退出
- 共存、高歧义坍缩、强监管韧性三种预设
- 份额曲线、f×a 相图、200 次蒙特卡洛批量统计

## 目录

- `demo/index.html`：零依赖单页互动应用
- `docs/注意力博弈与动态多拟态模型.md`：完整理论文档
- `HANDOFF_CODEX.md`：实现规格与验收条件

## 运行

直接打开 `demo/index.html`，或访问上方 Pages 链接。无需安装依赖，无需下载 MP4。


## ROS1 → ROS2：宏观增量与微观存量的双尺度统一

本项目进一步嵌入 [ROS 演化动态系统](https://kefanl129-cmd.github.io/Cognitive-Mapping-Lab-Abstract-to-Reality/ros2-lingxi/demos/ros-evolution-polymorphic-demo.html)：

- **宏观空间是增量博弈**：ROS1 通过节点、连接和并发扩张能力，但集中式耦合带来熵增、拥塞和死锁；ROS2 通过分布式发现、隔离和治理，把无边界扩张转化为可持续的动态平衡。
- **微观空间是存量博弈**：有限注意力在 C/S/J 与条件混合人格之间持续重分配。即使宏观达到 ROS2 平衡，微观个体仍像分子热运动一样永不停歇。
- **双向耦合**：宏观结构决定容量 K、监管和歧义；微观拥塞、退出及负面积分又生成宏观熵，推动架构演化。
- **三层跨域同构**：宏观常态流动、微观主动策略、临界外生干预，分别映射到生态、金融、AI 注意力和心理系统。

在线 Demo 中的“演化阶段”滑块会同时改变宏观网络形态和微观博弈参数，展示 ROS1→ROS2 并不消灭微观竞争，而是重新定义竞争发生的边界与稳定条件。


## 跨领域融合成功案例

本子项目现已与 ROS1→ROS2 动态系统组成一个“可合可拆”的双尺度项目。完整的项目边界、耦合接口、跨领域映射、融合新增解释力及拆分原则，见 [ROS–注意力空间：宏观—微观跨领域协同演化](../macro-micro-coevolution/README.md)。


## 原始调研数据与证据链

理论结论对应的原始调研材料已归档至 [`raw-data/`](raw-data/README.md)，包括五模型竞品调研的 PDF 固化版、DOCX 可编辑版以及“零品牌五问”反例样本。

这些材料主要支撑：

- 跨模型偏好异质性；
- 指令层对类别/品牌可行域的定义权；
- 前提假设与推广语料可能制造“伪偏好”；
- 微观回答持续波动、宏观结构倾向仍可能稳定。

不同模型数据块的采样口径和调用环境不同，保留用于机制追溯与反例验证，**不合并排名，也不作为市场份额或模型性能结论**。详细样本量、限制和变量映射见 [原始调研数据说明](raw-data/README.md)。
