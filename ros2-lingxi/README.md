# 灵犀 X2 机器人舞蹈编排

## 三个项目入口：可拆开，也可融合

| 项目 | 简单描述 | 在线 Demo | 项目说明 |
| --- | --- | --- | --- |
| ROS1→ROS2 动态系统 | **宏观空间、增量博弈**：从 ROS1 的高并发、熵增与死锁风险演化到 ROS2 的分布式动态平衡。 | [打开 ROS Demo](https://kefanl129-cmd.github.io/Cognitive-Mapping-Lab-Abstract-to-Reality/ros2-lingxi/demos/ros-evolution-polymorphic-demo.html) | [ROS 子项目](https://github.com/kefanl129-cmd/Cognitive-Mapping-Lab-Abstract-to-Reality/tree/main/ros2-lingxi) |
| 注意力空间博弈 | **微观空间、存量博弈**：有限注意力在 C/S/J 与混合人格间持续重分配。 | [打开注意力 Demo](https://kefanl129-cmd.github.io/Cognitive-Mapping-Lab-Abstract-to-Reality/attention-spatial-polymorphic-game/) | [注意力子项目](https://github.com/kefanl129-cmd/Cognitive-Mapping-Lab-Abstract-to-Reality/tree/main/attention-spatial-polymorphic-game) |
| ROS × 注意力融合系统 | **宏观—微观共演化**：宏观改变容量与边界，微观拥塞和退出反向生成系统熵。 | [打开融合 Demo](https://kefanl129-cmd.github.io/Cognitive-Mapping-Lab-Abstract-to-Reality/macro-micro-coevolution/) | [融合项目](https://github.com/kefanl129-cmd/Cognitive-Mapping-Lab-Abstract-to-Reality/tree/main/macro-micro-coevolution) |

**拆开时**，两个子项目都有完整理论和独立 Demo；**融合时**，二者通过 `K / regulation / ambiguity / congestion / entropy` 状态接口耦合。


> **项目状态：已收官（2026-12-16）**  
> 代码、演化模型与 GitHub Pages 动态多拟态实验台构成最终交付。后续结构一致的研究转入 [经济空间秩序](../economic-spatial-order/README.md) 子项目。

基于 ROS 2（`rclpy`）与灵犀 AimDK 的预设动作编排程序。按时间线自动播放开场白、音乐、预设动作，并通过速度话题控制机器人原地转向。

> 仅在灵犀 X2 真机上验证。运行前请务必阅读[安全须知](#安全须知)。

本项目隶属于 Cognitive Mapping Lab 的「ROS2 灵犀嵌入式二次开发」子项目。配套理论研究见 [ROS1→ROS2 操作系统动态演化模型](docs/ROS1-to-ROS2-Evolution-Model.md)。

配套两个动态演示：

> **推荐入口｜[在线动态多拟态实验台（GitHub Pages，点击即运行）](https://kefanl129-cmd.github.io/Cognitive-Mapping-Lab-Abstract-to-Reality/ros2-lingxi/demos/ros-evolution-polymorphic-demo.html)**  
> 引力场、势差场、双视图与融合场共用 16 秒实时演化时间轴；无需下载、录屏或二次转码。

**1. 万有引力演化**（中心化 → 多体平衡，叠加熵增）
- **视频版（可直接在 GitHub 播放）**：[ros1-to-ros2-gravity-evolution.mp4](demos/ros1-to-ros2-gravity-evolution.mp4) — 16 秒完整演绎三阶段演化
- **交互版（HTML）**：[ros1-to-ros2-gravity-evolution.html](demos/ros1-to-ros2-gravity-evolution.html) — 可暂停、重置、拖动进度条逐帧查看

**2. 势差动力学**（离散功能原理 + 拉格朗日约束 + 绝对约束）
- **交互版（HTML）**：[potential-gradient-dynamics.html](demos/potential-gradient-dynamics.html) — 三阶段演绎 `Φ=1−Σaᵢ(E₀−ΣᵢΔpᵢ·t)`（拉格朗日分配）→ `E(tₙ)=E₀−ΣₖΣᵢΔpᵢΔt`（显式欧拉累积）→ `E₀−ΣΔpᵢ·t≈0 且 Δpᵢ≠0`（非平衡稳态）。侧栏实时校验 `Σaᵢ=1`、`min Δpᵢ≠0`、终态约束。

## 跨学科映射

本子项目是 Cognitive Mapping Lab「抽象到现实」主旨的一次实践：把 ROS1→ROS2 的架构演化映射为可直觉理解的自然与社会结构，并用交互 demo 动态演绎。

| 映射层 | ROS1 | ROS2 |
| --- | --- | --- |
| 物理 · 引力体系 | 太阳系：行星受太阳（Master）万有引力约束 | 离心演化至无中心多体平衡，多力互相约束、内力 ΣF ≈ 0 |
| 热力学 | 低无序度、中心有序 | 熵 S 单调递增（守恒的是能量总量，增长的是无序度） |
| 架构 · 治理结构（拓扑同构） | 中央集权式拓扑：单点仲裁，改一处牵动全局 | 分权制衡式拓扑：节点对等自治，故障局部化、按块替换 |
| 经济 · 区域空间秩序 | 资源向中心虹吸（马太效应）：中心绝对集中、边缘凋零；增量博弈转入存量博弈 → 停滞 ≈ 高并发死锁 | 多中心持续产生势差 Δp，模块互为推力、数据供需持续流通，维持非平衡态 |

以上治理结构仅作**拓扑同构**类比（中心化 ↔ 分布式），对应技术上的"中心化发现 ↔ 分布式发现"，不指向任何现实制度形态，也不意味着"零依赖"——节点仍通过显式接口协作。经济层同理：勒施《经济的空间秩序》核心是市场力自组织的中心地网络（更接近分布式），此处"虹吸/马太"更贴近缪尔达尔累积因果论，为作者的直觉映射而非原著结论；Δp 为供需差直觉模型，非物理压强严格对应。势差驱动流通与熵增模型闭环——持续交换维持非平衡态，对抗"数据死寂"。完整推演见 [动态 demo](demos/ros1-to-ros2-gravity-evolution.html) 与 [演化模型文档](docs/ROS1-to-ROS2-Evolution-Model.md)。

## 答辩现场语录

项目在浙大企业总部答辩，组内四人以独立开源形式探索灵犀机器人创新实践。以下为现场语音转录（自动转录，个别词可能有误），保留为文字记录；**答辩视频含人脸，不予公开**。

> "…跳舞，包括说一些简单的一些动作，然后想着说先尝试一个最小可行性的一个验证…"（00:00–00:20，MVP 思路自述）
>
> **"大家好，我来跳一段舞。"**（00:25–00:27，机器人 TTS 播报，与 `dance.py` 的 `INTRO_TEXT` 一致）

视频佐证：语音链路（`PlayTts`）现场播出成功，失败的仅是音乐文件播放（`PlayAudioFile`）——边界由此收窄为"音乐播放所依赖的机器人内部参数"。导师判定其为平台白名单式封闭约束（外部音频嵌入被认定非法越界），属系统边界而非工程问题。完整分析见演化模型文档 §5.4–§5.7。

## 功能

- **语音开场白** — 通过 `PlayTts` 服务播报
- **音乐播放** — 通过 `PlayAudioFile` 服务播放机器人本机音频文件
- **预设动作** — 按时间线调用 `SetMcPresetMotion`，支持左手 / 右手 / 双手 / 全身
- **原地转向** — 以 50 Hz 向速度话题发布角速度，实现左转 / 右转
- **服务重试机制** — 启动阶段等待服务就绪，调用失败自动重试

## 目录结构

```
ros2-lingxi/
├── dance.py                              # 主程序
├── README.md                             # 本说明
├── LICENSE                               # MIT 许可证
├── .gitignore                            # 忽略官方 SDK 与 colcon 构建产物
├── docs/
│   └── ROS1-to-ROS2-Evolution-Model.md   # ROS1→ROS2 动态演化模型（文档骨架）
└── demos/
    ├── ros1-to-ros2-gravity-evolution.mp4   # 引力演化演示视频版（GitHub 在线可播放）
    ├── ros1-to-ros2-gravity-evolution.html  # 引力演化演示交互版
    └── potential-gradient-dynamics.html     # 势差动力学演示（离散功能原理 + 约束）
```

官方 SDK `aimdk-aarch64-a424add7-artifacts/`、`build/`、`install/`、`log/` 均不入库，作为外部依赖单独安装。

## 环境依赖

- Ubuntu 22.04 + ROS 2（Humble）
- 灵犀 X2 AimDK SDK（提供 `aimdk_msgs` 消息 / 服务包）
- Python 3

运行前需 source ROS 2 与 AimDK 工作空间：

```bash
source /opt/ros/humble/setup.bash
source ~/aimdk/install/setup.bash
```

## 使用

```bash
# 预览时间线（不连接机器人，不初始化 ROS 节点）
python3 dance.py --dry-run

# 正式运行（启动后会提示安全确认）
python3 dance.py
```

可选参数：

| 参数 | 作用 |
| --- | --- |
| `--dry-run` | 只打印时间线，不执行任何机器人动作 |
| `--no-music` | 不播放背景音乐 |
| `--no-turn` | 不转向 |
| `--no-say` | 不播放开场白 |

## 配置

所有参数集中在 `dance.py` 的 `Config` 类中：

| 字段 | 说明 |
| --- | --- |
| `AUDIO_PATH` | 机器人本机上的音频文件绝对路径 |
| `INTRO_TEXT` / `INTRO_DELAY` | 开场白文本、说完后等待秒数 |
| `MOTIONS` | `(开始秒, motion_id, area_id, 名称)` 动作时间线 |
| `TURNS` | `(开始秒, 持续秒, 角速度, 名称)` 转向时间线，正数向左、负数向右 |
| `ANGULAR` | 默认角速度 rad/s（建议 0.1 ~ 1.0） |
| `START` | 整体时间偏移 |

`area_id`：`1` 左手、`2` 右手、`3` 双手、`11` 全身。

### 默认时间线

| 时间 | 动作 | motion_id | area |
| --- | --- | --- | --- |
| 0.0s | 右手挥手 | 1002 | 2 |
| 7.0s | 双手比心 | 1007 | 3 |
| 14.0s | 加油 | 3011 | 11 |
| 21.0s | 动感光波 | 3007 | 11 |
| 30.0s | 右手飞吻 | 1004 | 2 |
| 38.0s | 拜拜 | 3031 | 11 |

转向片段：21s 左转、25s 右转、30s 右转、38s 左转，角速度 ±0.3 rad/s。

## ROS 接口

**Services**

- `/aimdk_5Fmsgs/srv/SetMcPresetMotion`
- `/aimdk_5Fmsgs/srv/PlayAudioFile`
- `/aimdk_5Fmsgs/srv/SetMcInputSource`
- `/aimdk_5Fmsgs/srv/PlayTts`

**Topics**

- `/aima/mc/locomotion/velocity`（发布 `McLocomotionVelocity`）

## 安全须知

- 运行前确认机器人稳定站立，周围 3 米内清空，急停按钮可用。
- 转向依赖输入源注册：注册失败时程序自动跳过转向，仅执行动作。
- 程序结束或收到 `Ctrl+C` 时会连续发送零角速度，确保机器人停稳。
- 修改 `MOTIONS` / `TURNS` 后，先用 `--dry-run` 检查时间线，再上真机。

## License

MIT — 详见 [LICENSE](LICENSE)。


## 与注意力空间博弈的可拆分融合

本子项目现已作为宏观增量层接入 [ROS–注意力空间跨领域协同演化案例](../macro-micro-coevolution/README.md)。ROS 源码、理论与独立 Demo 保持不变；融合层仅交换容量 K、治理强度、歧义、拥塞和熵，因此可以独立运行，也可以与微观注意力存量博弈共同运行。
