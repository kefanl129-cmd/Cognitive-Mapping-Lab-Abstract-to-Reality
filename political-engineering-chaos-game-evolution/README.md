
# 政治工程 · 混沌系统 · 架构 · 博弈演化

> Sub-project: Political Engineering — Chaos System Architecture & Game Evolution
> 新立项于 Cognitive Mapping Lab，把实验室的跨域建模方法论落到「历史—政治系统」这一长时域复杂系统上。

本立项把 **15 批手写稿**逐字 OCR、MD5 查重、增量并入后形成的 **18 层架构骨架**，当作一台可演化的政治工程系统来建模：用系统论、混沌与博弈语汇重述世界文明演化与东亚（中国篇 / 日本篇）近代转型，而不是按朝代堆时间。

与实验室内其他子项目的接口是对齐的：ROS1→ROS2 是**宏观增量博弈**，注意力空间是**微观存量博弈**，本立项是**长时域、多主体、带史实约束的混沌系统演化**。共享状态语汇为 `熵 S / 内压 P / 容量 K / 动力源 E_w / 真空区(很低熵) / 全栈重构`，可通过同一状态接口接入宏观—微观共演化。

## 状态

| 项 | 值 |
|---|---|
| 批次 | 15 |
| 附件 / 有效独立页 | 75 / 74 |
| 架构层次 | 18（新增八旗权力谱系独立层） |
| 校对记录 | 154（103 条待确认 / 40 条作者确认 / 11 条史实核验） |
| 核销状态 | 进行中（回填串到位后增量修正） |

去重记录：q1–q5 与 p11–p15 字节级重复；z1 左页与 y5 重拍；第 14/15 批内多次重拍已按像素比对去重。

## 架构图

**主图**（18 层骨架，图源 [`architecture.mermaid`](architecture.mermaid)）：

```mermaid
flowchart TD
  ROOT["世界文明演化与系统论"] --> EAST["东亚分部 · 中国篇 / 日本篇"]
  EAST --> L1
  L1["1 五轨古代中国骨架"]
  L1 --> L2
  L2["2 晚清四线（1840–1894）+ 三条母题呼应"]
  L2 --> L2A
  L2A["2A 八旗权力谱系独立层 · 上三旗 / 下五旗"]
  L2A --> L3
  L3["3 东亚双主线 + 日本权力二元结构"]
  L3 --> L4
  L4["4 系统论第一性原理层 + 明治维新系统重构"]
  L4 --> L5
  L5["5 甲午 1894 裁决与多米诺链"]
  L5 --> L6
  L6["6 辛丑视角切换与辛亥建国链"]
  L6 --> L7
  L7["7 熵减·西体中用·民主坍塌"]
  L7 --> L8
  L8["8 直系兴亡熵增链 / 皖篇 / 德赛双核协议 / 五四"]
  L8 --> L9
  L9["9 五四收束 / 奉系 / 皇姑屯 / 病毒层下克上→二战"]
  L9 --> L10
  L10["10 西南军阀次级边缘网络"]
  L10 --> L11
  L11["11 川系军阀形式化建模"]
  L11 --> L12
  L12["12 三民主义 1.0→2.0 系统补丁"]
  L12 --> L13
  L13["13 马克思主义底层系统诊断"]
  L13 --> L14
  L14["14 马克思主义政治经济学·剩余价值与系统优化"]
  L14 --> L15
  L15["15 阶级斗争·无产阶级专政与十月革命的思想派系筛选"]
  L15 --> L16
  L16["16 列宁主义的工程化改造与中国本土化前奏"]
  L16 --> L17
  L17["17 教条派 Bug 与毛泽东思想的本土化重构"]
  MOTIF["母题与工程语汇"]
  SYM["符号体系 Ω / A=B̄ / W=c+v+m / m'=m/V / E_w"]
  L4 -.系统论.-> MOTIF
  L13 -.剩余价值.-> L14
  L15 -.思想派系筛选.-> L16
  L16 -.本土化重构.-> L17
  L14 -.TRPF / 周期性崩溃.-> MOTIF
  L11 -.形式化建模.-> SYM
  L17 -.真空区 / E_w.-> SYM
```

**立项视角图**（混沌系统 · 博弈演化，由 18 层数据派生，非手稿原文结构）：见 [`architecture-chaos-view.mermaid`](architecture-chaos-view.mermaid)，GitHub 会直接渲染。它把 18 层映射到「相空间状态变量 → 吸引子与相变 → 博弈转移规则」三层，终点是 `全栈重构 ⇄ 死循环`，并把母题回流到状态变量。

**交互式层次图**：[在线打开（GitHub Pages）](https://kefanl129-cmd.github.io/Cognitive-Mapping-Lab-Abstract-to-Reality/political-engineering-chaos-game-evolution/) ／ 源 [`index.html`](index.html)，点击任一层查看该层节点、母题与符号；页面自包含、无外部依赖。

## 目录

| 文件 | 用途 |
|---|---|
| `architecture.json` | **主数据 / 唯一结构源**：18 层（含八旗独立层）、清日双调节工程模型、符号体系、母题、批次台账、154 条记录与核销协议 |
| `architecture.mermaid` | 主架构图源（修改后由 GitHub 直接渲染） |
| `architecture-chaos-view.mermaid` | 立项视角图：相空间 / 吸引子相变 / 博弈转移规则 |
| `index.html` | 自包含交互式层次图 |
| `data/架构骨架总览.txt` | 手稿并入的原始骨架总览（含第 14/15 批增量） |
| `data/批次台账.csv` | 15 批断点依据：附件数、有效新增页、去重记录、主题 |
| `data/待校对bug清单.csv` | 154 条存疑项：ID / 批次 / 页号 / 类别 / 存疑内容 / 候选读法 / 状态 |

## 动态演化怎么接

1. 以 `architecture.json` 的 `layers[]` 为**唯一结构源**：每层有 `id`、`batch`、`title`、`summary`、`nodes[]`、`motifs[]`、`symbols[]`。
2. 增删节点、改层间关系或补母题后，同步更新 `architecture.mermaid` 与 README 内嵌图；`index.html` 直接读内嵌数据，可独立演化。
3. 新增批次时追加 `layers` 并更新 `status` 与 `batches`；去重按 `dedup` 规则沿用附件编号做页号。
4. 交给 GitHub 做动态演化的推荐切口：把 `nodes / motifs / symbols` 当**状态变量**，把主图虚线关系（系统论、剩余价值、思想派系筛选、本土化重构）与立项视角图的相变边当**转移规则**，由 `E_w / 外力序列 F₁–F₆ / 内压 P` 驱动分岔，用 `熵 S` 标定吸引子切换。

## 第 13–14 层 · 剩余价值与宏微观反馈

[打开对照实验](https://kefanl129-cmd.github.io/Cognitive-Mapping-Lab-Abstract-to-Reality/surplus-value/)

作者确认 ω=c+v+n 中 n=m。微观个体 i 处于宏观环境 N 中，需求和竞争影响企业用工，企业决策又经工资总额、消费和投资反馈至总体。固定 m 压缩 v 与延长工作日、缩短必要劳动时间分开比较。全国比率按可变资本加权。共同极限 a 是附加假设，分层与停滞需另行检验。

## B054 · 新文化运动与日本双层模型

[查看并排对照](https://kefanl129-cmd.github.io/Cognitive-Mapping-Lab-Abstract-to-Reality/political-engineering-chaos-game-evolution/#B054)

心理内核层，赛先生重写判断与检验规则，日本模型以天皇为共同认同参照。行动层，德先生重写权力分配与监督规则，日本模型让执行节点在共同目标下向外发散。参见 B017 的双向 ROS 映射。

[B110 与 B111 的独立实验说明](https://kefanl129-cmd.github.io/Cognitive-Mapping-Lab-Abstract-to-Reality/surplus-value/#cycle) 区分降本反馈和生产与消费的周期性失衡。统一归一化方案待建。

## B034、B037、B038 · 民意场与三权动态平衡

[打开晚清至北洋交互演示](https://kefanl129-cmd.github.io/Cognitive-Mapping-Lab-Abstract-to-Reality/political-engineering-chaos-game-evolution/balance.html)

从身份认同、保路调兵到武昌起义，按时间切换民初制衡与直皖奉竞争。三球的异号归属可切换。场强取净民意的绝对值，场方向由符号决定。失衡裕量 D = 军权脱离程度 − 制衡能力 − 0.4 × 净民意，上穿 0.15 重组，下穿 0.05 恢复。系数和滞回阈值仅供演示，三球运动展示假设，未用史料拟合。美国经历过内战与重建，民初制度也包含责任内阁设计，不将割据归结为移植美国制度的单一结果。

## B014 · 中体西用与天皇神化

作者把两条路径放在同一“体用”框架下，比较面对外部冲击时，哪些参照保持稳定，哪些组织方式发生变化。清方解释见 B007，日方解释见 B017。以下均为结构类比。

- [B016 / B019　清日双调节图](https://kefanl129-cmd.github.io/Cognitive-Mapping-Lab-Abstract-to-Reality/political-engineering-chaos-game-evolution/#B016)　模型把清帝国的广域空间、层级传导和持续边患联系起来。冗余较高，但信号扩散较慢，边缘节点承压。日本幕府模型设定海岛空间有限、持续陆地边患较少，指令传导较快，有利于集中协调，但可替代路径较少。
- [B017　天皇双层演化图](https://kefanl129-cmd.github.io/Cognitive-Mapping-Lab-Abstract-to-Reality/political-engineering-chaos-game-evolution/#B017)　思想层以天皇为共同参照，ROS1→ROS2 表示内部去耦、吸收外部文化冲击。行动层按 ROS2→ROS1 反向映射，各节点获得行动空间，同时围绕中心叙事对外聚合。

## 核销协议

### 史实校对第 1 轮

C 类 14 项已按“多来源、独立性、一手性、交叉一致性”的证据加权协议完成首轮核验：11 项可公开核验的问题标记为 `史实已核验`；3 项涉及作者预测、评价或概念指代，标记为 `需作者确认`。核验只更新 bug 清单的结论和状态，不用候选读法覆盖原稿。

- 作者裁决：B113、B115、B116；
- 已核验：B027、B029、B045、B062、B070、B084、B114、B151、B152、B153、B154。

`bug` 三类处理方式不同：A 补字、B 点头或撤掉、C 裁决是否加史实提示。回填格式：

```
B001=8AD；B002=曹魏；B003=微观；…
```

原稿读法未擅自改写，存疑处只标注；史实差异只标注、未改原文。回填后增量修正本目录 `data/待校对bug清单.csv` 状态，并按需同步 `architecture.json` 的 `bugs` 与主图。

