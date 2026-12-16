# 生成式文学工程：包裹架构与负反馈改编控制

> Generative Literary Engineering: Envelope Architecture and Negative-Feedback Adaptation Control

状态：作者主导的方法论重构；用于连接文学证据、复数解释与 AI 视频改编。它不是人物心理预测系统，也不是经过心理学验证的定律。

## 1. 范式转换

文学文本不是等待去噪、筛样和监督训练的数据集。人物语言和行为通常允许多个上下文相关的解释；证据不足时，工程不得把其中一个解释训练成唯一标签。

本架构将目标从：

```text
文本 → 样本切分 → 心理标签 → 人物预测
```

改为：

```text
只读文本 → 证据与上下文 → 多个改编候选
        → 视频忠实度审查 → 负反馈修订 → 作者批准
```

核心原则是：

\[
\boxed{\text{不训练文学对象，只约束改编输出}}
\]

AI 的主要角色不是推断人物的唯一真实动机，而是生成、比较和修订可审查的视听表达。

## 2. 文本为什么不能被当作普通训练样本

文学片段与前后文、人物历史、记忆、叙述视角和后续事件相互耦合，通常不满足独立同分布假设。同一句话可能同时允许生理需要、情绪表达、关系试探、话题转移或无隐藏含义等多种解释。

因此：

- 文本切片只能是观察窗口，不能被当作本体独立样本；
- 关键词只能辅助索引，不能自动升级为心理状态；
- 行为不能唯一反推动机；
- 当前低权重信息不得作为噪声删除；
- 模型生成的标签不得反过来充当模型正确的证据；
- 证据无法区分多个解释时，应保留歧义或交由作者作改编选择。

## 3. 精简后的包裹式架构

```mermaid
flowchart TB
    T["不可变文本内核<br/>Textual Invariant Core"]
    E["证据—上下文包裹<br/>Evidence–Context Envelope"]
    I["复数解释包裹<br/>Plural-Interpretation Envelope"]
    G{"过拟合负反馈门<br/>Overfitting Feedback Gate"}
    V["视频候选生成<br/>Video Candidate Generation"]
    Q["忠实度与氛围审查<br/>Fidelity & Atmosphere Review"]
    A["作者批准资产<br/>Author-Approved Asset"]

    T --> E --> I --> G --> V --> Q --> A
    Q -. "事实偏差、过度表演、氛围错配" .-> G
    G -. "降权、缩域、拆分、回退、停止推断" .-> I
    G -. "补足上下文" .-> E
```

架构只有三个包裹和一个控制门。视频生产是下游消费者，不属于人物认知本体。

### 3.1 不可变文本内核

只保存原始内容、版本、哈希、来源和授权状态。任何模型、标签和改编稿都不能反向写入文本内核。

### 3.2 证据—上下文包裹

保存文本锚点、章节上下文、事件候选、叙述视角、人物当时已知信息、时间候选和跨段关系。该层区分明确文本事实、叙述者主张、人物感知和未知信息，但不裁定人物的唯一动机。

### 3.3 复数解释包裹

荣格心理学、三重时间轴、理性—感性映射、记忆结构、认知蓄水池、社会关系和叙事学等均作为可替换的解释插件。插件可以竞争、互补或保持未决，不构成中央统一模型。

### 3.4 过拟合负反馈门

控制对象不是人物情绪，而是模型的解释欲望和改编越权。控制门检测无证据具体化、过深推理、上下文丢失、单一解释垄断、循环论证和模型投射。

## 4. 负反馈的唯一控制目标

\[
\boxed{\text{降低过拟合与过度解释}}
\]

模型主张必须满足：

\[
\text{Specificity of Claim}
\le
\text{Resolution of Evidence}
\]

可以定义解释过拟合残差：

\[
R_{\mathrm{overfit}}
=w_uU+w_sS+w_dD+w_cC+w_pP+w_lL
\]

其中：

- \(U\)：无证据主张；
- \(S\)：超出证据分辨率的具体化；
- \(D\)：从文本到结论的推理深度；
- \(C\)：上下文丢失；
- \(P\)：模型或研究者投射；
- \(L\)：循环论证和标签自证。

反向收敛追求：

\[
R_{\mathrm{overfit}}^{(k+1)}
<
R_{\mathrm{overfit}}^{(k)}
\]

它不要求所有解释收敛到唯一答案。

## 5. 结构化模糊优先

证据不足时，宁可降低结论分辨率，也不补写人物心理。模糊必须结构化、可追溯：

- 使用候选集合，而非唯一标签；
- 使用区间，而非伪精确数值；
- 使用 `possible`，而非未经支持的 `confirmed`；
- 使用 `unknown` 或 `null`，而非自动补全；
- 显式记录被排除、未区分和待作者决定的部分。

负反馈动作按以下顺序执行：

```text
确定结论
→ 受支持解释
→ 可能解释
→ 多候选并存
→ 缩小适用范围
→ 补充反向证据
→ 回到更大上下文
→ unknown / 停止推断
```

“结构化模糊”不等于放弃分析。它保留已经得到支持的事实结构，同时拒绝超出证据的具体化。

## 6. 正向发散与反向收敛

### 6.1 正向阶段：增量发散

\[
\mathcal H_{n+1}=\mathcal H_n\cup\Delta\mathcal H_n
\]

正向工程允许增加新的证据节点、解释参照系和视听方案。牛顿插值的增量形式可以作为结构类比：加入新节点时增加新项，而不改写已有节点。但该类比不证明解释正确，也不保证数值收敛。

### 6.2 反向阶段：残差修正

反向工程更接近生物负反馈或阻尼牛顿迭代的残差修正思想。文学语义无法可靠数值化时，不强求计算雅可比矩阵，而采用离散修正：

```text
发现越权主张
→ 定位证据缺口
→ 降低确定性或拆分假设
→ 重新审查上下文
→ 保留反证与未决解释
```

收敛对象是模型权限，不是文学意义。

## 7. 从心理训练转向视频改编控制

AI 视频阶段采用“生成—审查—修订”闭环：

```text
场景证据包
→ 场景约束契约
→ 多个视频候选
→ 硬约束检查
→ 人物符合度检查
→ 氛围适配度检查
→ 过度解释检查
→ 重生成或作者批准
```

视频候选不是原著的新事实。任何新增动作、对白、表情、象征和因果连接必须标明为改编选择。

## 8. 场景约束契约

场景契约不描述人物的唯一内心，而描述本次改编必须保留和不得越过的边界：

```json
{
  "source_refs": ["authorized-source-anchor"],
  "hard_facts": ["explicitly established event"],
  "known_information": ["information available in this scene"],
  "interpretation_candidates": [
    {"id": "view-a", "status": "possible"},
    {"id": "view-b", "status": "possible"}
  ],
  "atmosphere": {
    "tension": "subtle_to_medium",
    "pace": "restrained",
    "ambiguity": "preserve"
  },
  "forbidden_inferences": [
    "do not infer permanent personality from a single action",
    "do not reveal information unavailable to the character"
  ],
  "adaptation_additions": [],
  "approval_status": "draft"
}
```

公开示例必须使用合成数据；私有文本锚点和证据不得进入公开仓库。

## 9. 视频误差限

视频改编误差分为硬约束和软约束。

### 9.1 硬约束

包括人物身份、明确事件、已确定时空、原文台词来源、关键物件、动作结果、信息可见性和镜头连续性。对于明确文本事实：

\[
\varepsilon_{\mathrm{hard}}\approx0
\]

### 9.2 软约束

包括人物符合度、表演强度、镜头节奏、光影、色彩、声音、氛围以及歧义保留。软约束不能冒充客观心理真值，必须通过作者、样片和明确评分规则逐步校准。

视频候选的审查损失可表示为：

\[
L_{\mathrm{video}}
=\lambda_hL_{\mathrm{hard}}
+\lambda_cL_{\mathrm{character}}
+\lambda_aL_{\mathrm{atmosphere}}
+\lambda_nL_{\mathrm{narrative}}
+\lambda_oL_{\mathrm{overinterpretation}}
\]

该式是工程审查框架，不是经过验证的感知定律。未经校准不得宣称不同维度可以用一个客观总分完全替代。

## 10. 人物符合度

人物符合度不衡量“是否符合模型预测的人格标签”，而衡量视频表演是否与截至当前场景已经建立的文本事实相容：

\[
V_{\mathrm{character}}\in\mathcal A(E,C_t)
\]

\(\mathcal A(E,C_t)\) 是当前证据和上下文允许的表演集合，不是唯一标准表演。审核应检查：

- 是否新增未经支持的动机；
- 是否把暂时状态固化为永久人格；
- 是否提前泄露人物尚未知的信息；
- 是否用夸张表演锁死原文歧义；
- 是否与此前已经建立的行为和关系边界冲突。

## 11. 氛围适配度

氛围采用多维约束，而不是单一情绪标签：

- 视觉温度与明暗关系；
- 社会距离与空间压迫；
- 紧张程度；
- 节奏与停顿；
- 声音密度和配乐介入程度；
- 象征强度；
- 必须保留的歧义；
- 禁止出现的煽情或定性表达。

当视频过度煽情、配乐替人物下结论或表情过早暴露心理时，负反馈应降低动作、声音和象征强度，而不是给文本增加新解释。

## 12. 验收与停止条件

候选镜头只有在以下条件满足后才能进入作者审批：

1. 硬事实偏差不超过预设上限；
2. 所有新增内容均明确标记；
3. 人物行为位于证据允许集合内；
4. 氛围符合场景契约或具有作者批准的偏离理由；
5. 原文未决之处没有被无意锁死；
6. 模型无法支持的部分保持未知；
7. 作者完成最终语义和审美审批。

停止条件不是“AI 已理解人物”，而是生成结果进入经过校准和作者认可的改编误差范围。

## 13. 对现有体系的精简

- A0—A20 降级为可选解释插件或历史实验，不再构成中央人物模型；
- 关键词特征降级为检索辅助，不再作为心理真值；
- CIR 降级为包裹之间的轻量数据接口，不发展为宏大中间模型；
- 原 L0—L6 保留为来源治理和生产服务，不再表示对文本逐层加工；
- 视频、音频和图像模型通过可替换适配器接入；
- 任何模型输出均需经过负反馈门和作者审批。

## 14. 与 M0—M4 的关系

- **M0**：正向阶段生成多个候选，反向阶段降低过拟合残差；
- **M1**：所有心理学、数学和生物学模型均保持本体独立；
- **M2**：不可可靠量化的内容使用区间、集合和定性边界；
- **M3**：宏观边界约束事实忠实、授权和模型权限，不封闭文学意义；
- **M4**：理性—感性双螺旋保留为可选结构映射和公开 Demo，不作为人物心理训练标签。

## 15. 工程实现顺序

1. 冻结不可变文本内核和来源清单；
2. 将历史“样本”重新解释为观察窗口，不删除原记录；
3. 定义最小场景约束契约；
4. 定义过拟合负反馈规则和审计状态；
5. 用纯合成场景测试硬约束、歧义保留和停止推断；
6. 在私有环境中由作者选取场景建立契约；
7. 生成多个短视频候选并进行人物与氛围审查；
8. 通过作者反馈校准软误差限；
9. 只将通用架构、合成示例和工具代码提交到公开仓库。

## 16. 安全与公开边界

公开仓库只保存通用方法论、JSON Schema、软件架构、合成数据和 Demo。原著、私有语料、个人经历、人物证据链、私有提示词及含原文的实验输出不得公开。

本 README 不包含私有文学数据，不提供临床诊断，也不宣称 AI 能恢复人物或作者的唯一心理真相。

## 17. 相关方法论

- [文学解释工程：文本不变量与多模型收敛](../README.md)
- [M0 — Dual-phase cognitive engineering](../dual-phase-cognitive-engineering.md)
- [M1 — Structural Mapping and Ontological Independence](../structural-mapping-and-ontological-independence.md)
- [M2 — Bounded Quantification and Generalization Priority](../bounded-quantification-and-generalization.md)
- [M3 — Macro Enclosure and Bounded Local Freedom](../macro-enclosure-and-bounded-local-freedom.md)
- [M4 — Rational–Affective Dialectical Coevolution](../rational-affective-dialectical-coevolution.md)

## 18. 实验记录

- 失败样本：[F0 — Timeline Orchestration Is Not Cross-Modal Validation](failure-cases/F0-timeline-orchestration-failure.md)
- 第一条有效样本：[V1 — First Effective Live-Action Constraint Sample](valid-samples/V1-live-action-handover.md)


 - 偏离样本：[D1 — Visual Target Pass, Content-Constraint Deviation](deviation-cases/D1-visual-pass-content-constraint-deviation.md)
