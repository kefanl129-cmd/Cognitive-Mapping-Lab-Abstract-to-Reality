# Cognitive Mapping Lab

## 三个项目入口：可拆开，也可融合

| 项目 | 简单描述 | 在线 Demo | 项目说明 |
| --- | --- | --- | --- |
| ROS1→ROS2 动态系统 | **宏观空间、增量博弈**：系统从 ROS1 的中心耦合、高并发、熵增与死锁风险，演化到 ROS2 的分布式动态平衡。 | [打开 ROS Demo](https://kefanl129-cmd.github.io/Cognitive-Mapping-Lab-Abstract-to-Reality/ros2-lingxi/demos/ros-evolution-polymorphic-demo.html) | [ROS 子项目](https://github.com/kefanl129-cmd/Cognitive-Mapping-Lab-Abstract-to-Reality/tree/main/ros2-lingxi) |
| 注意力空间博弈 | **微观空间、存量博弈**：有限注意力在 C/S/J 与混合人格间持续重分配，呈现共存、极化、退出与坍缩。 | [打开注意力 Demo](https://kefanl129-cmd.github.io/Cognitive-Mapping-Lab-Abstract-to-Reality/attention-spatial-polymorphic-game/) | [注意力子项目](https://github.com/kefanl129-cmd/Cognitive-Mapping-Lab-Abstract-to-Reality/tree/main/attention-spatial-polymorphic-game) |
| ROS × 注意力融合系统 | **宏观—微观双尺度共演化**：宏观结构改变容量、监管与歧义；微观拥塞、退出和集中度反向生成系统熵。 | [打开融合 Demo](https://kefanl129-cmd.github.io/Cognitive-Mapping-Lab-Abstract-to-Reality/macro-micro-coevolution/) | [融合项目](https://github.com/kefanl129-cmd/Cognitive-Mapping-Lab-Abstract-to-Reality/tree/main/macro-micro-coevolution) |

**拆开时**，两个子项目各自拥有完整理论和独立 Demo；**融合时**，二者只通过 `K / regulation / ambiguity / congestion / entropy` 状态接口交换信息，因此模型可组合、可拆卸、可独立验证。


> **[Open the Live Demo Center / 打开动态可视化实验中心](https://kefanl129-cmd.github.io/Cognitive-Mapping-Lab-Abstract-to-Reality/demos/)**  
> Browser-native Canvas models and online experiment review. No local setup or video conversion required.

> From Mathematical Structures to Computational Understanding

Cognitive Mapping Lab is an interdisciplinary open-source project dedicated to exploring how mathematics, computer science, artificial intelligence, and scientific visualization can be integrated into a unified cognitive modeling framework.

Rather than treating these disciplines independently, this project studies their shared mathematical structures and computational principles through physics-inspired conceptual mapping, computational modeling, and interactive visualization.

The repository is organized into two major modules:

- Foundation — Mathematical theories, computational methods, and information systems.
- Cross-domain Applications — Applying unified modeling methodologies to finance, education, literature, psychology, neuroscience, AI, and other complex systems.

The long-term objective is to establish a reusable framework that connects mathematical theory, computational implementation, visualization, and interdisciplinary applications into a continuous learning and development platform.


Abstract to Reality

From Mathematical Structures to Computational Understanding.


## Sub-project: ROS2 Lingxi Embedded Development

[`ros2-lingxi/`](ros2-lingxi/README.md) applies the lab's cross-domain mapping methodology to robotics. It studies the ROS1→ROS2 architectural evolution as a dynamic process and maps it onto intuitive physical and governance structures:

| Mapping layer | ROS1 | ROS2 |
| --- | --- | --- |
| Physics — gravity | Solar system: planets bound by the sun (Master) | Centrifugal evolution toward a centerless multi-body equilibrium, ΣF ≈ 0 |
| Thermodynamics | Low disorder, center-ordered | Entropy S increases monotonically (energy conserved, disorder grows) |
| Architecture — governance (topological isomorphism) | Centralized topology: single point of arbitration | Distributed topology: peer autonomy, localized faults, modular replacement |

This governance analogy is a **topological isomorphism** only (centralized ↔ distributed), corresponding technically to "centralized discovery ↔ distributed discovery". It does not refer to any real-world political system, nor does it imply "zero dependency" — nodes still collaborate through explicit interfaces.

Contents:

- [`ros2-lingxi/README.md`](ros2-lingxi/README.md) — dance node overview, cross-domain mapping, defense notes
- [`ros2-lingxi/docs/ROS1-to-ROS2-Evolution-Model.md`](ros2-lingxi/docs/ROS1-to-ROS2-Evolution-Model.md) — the formal evolution model, including the embedded-system boundary case study
- [`ros2-lingxi/demos/ros1-to-ros2-gravity-evolution.html`](ros2-lingxi/demos/ros1-to-ros2-gravity-evolution.html) — interactive animated demo of the gravity-based evolution

> The defense video is intentionally not published because it contains identifiable faces. Only a text transcript of the on-site remarks is kept in the project README and the evolution model document.


## Sub-project: Economic Spatial Order

[economic-spatial-order/](economic-spatial-order/README.md) is the next structurally aligned sub-project. It transfers the lab's workflow—state space, transition mechanism, constraint calibration, and live visualization—from software architecture to regional economic networks.

Its initial focus is the evolution from single-center attraction to multi-center potential gradients and sustained non-equilibrium flows. The project distinguishes Lösch's self-organizing central-place network from Myrdal-style cumulative causation, and treats Δp as a model variable requiring empirical calibration rather than literal physical pressure.


## Cross-domain Fusion Success Case: ROS × Attention Space

[**ROS–注意力空间：宏观—微观跨领域协同演化**](macro-micro-coevolution/README.md) 将两个可独立运行的子项目融合为一个双尺度系统：ROS1→ROS2 是宏观增量博弈，注意力空间是微观存量博弈。二者通过容量 K、监管、歧义、拥塞和熵形成双向耦合，同时保持接口解耦，因此既能合并研究，也能拆开复现。

- [融合动态 Demo](https://kefanl129-cmd.github.io/Cognitive-Mapping-Lab-Abstract-to-Reality/attention-spatial-polymorphic-game/)
- [案例 README](macro-micro-coevolution/README.md)
