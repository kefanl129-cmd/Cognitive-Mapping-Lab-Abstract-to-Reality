# 灵犀 X2 机器人舞蹈编排

基于 ROS 2（`rclpy`）与灵犀 AimDK 的预设动作编排程序。按时间线自动播放开场白、音乐、预设动作，并通过速度话题控制机器人原地转向。

> 仅在灵犀 X2 真机上验证。运行前请务必阅读[安全须知](#安全须知)。

本项目隶属于 Cognitive Mapping Lab 的「ROS2 灵犀嵌入式二次开发」子项目。配套理论研究见 [ROS1→ROS2 操作系统动态演化模型](docs/ROS1-to-ROS2-Evolution-Model.md)；配套的万有引力演化动态演示见 [demos/ros1-to-ros2-gravity-evolution.html](demos/ros1-to-ros2-gravity-evolution.html)。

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
    └── ros1-to-ros2-gravity-evolution.html  # 万有引力演化动态 demo（跨学科映射）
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
