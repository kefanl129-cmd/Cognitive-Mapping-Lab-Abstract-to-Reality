# E3-S05：文本信号缺失、文化先验与 GEO 定义权

## 样本状态

- 场景：最终章成田机场链条，发现 500 日元硬币后，在近处酒店与远处车站之间作出选择。
- 视频位置：`71.96–84.00 s`，位于 E3-S04 之后。
- 技术结果：真人写实、无嵌入字幕、无乱码、无同行者；硬币发现、望向酒店、转身返回车站的因果顺序成立。
- 人工结论：画面约束基本通过，但距离感与人物挣扎感不明显。
- 分类：`CONTENT-SIGNAL-LIMITED / CONTEXT-PRIOR-EXPLAINED`，不是模型量化失败。

## 观察结果

### 1. 距离感不足来自源文本信号不足

原文本给出了“酒店约 300 米、车站约 3 公里”的客观量，但没有把空间差异展开成足够强的可见动作、镜头关系或环境阻力。视频模型在禁止画面文字的条件下，只能用“近处亮灯酒店”和“远处较暗道路”近似表达。结果保留了方向选择，却没有形成强烈的三百米与三公里之差。

因此，这一偏差应首先归因于文本到视觉约束的转换密度不足，而不是生成模型无法量化距离。若需要更强距离感，后续 Prompt 必须增加可观察证据，例如酒店入口触手可及、车站方向消失于远处、长距离步行的连续时间与身体负荷；不能仅重复数字。

### 2. 挣扎感不足来自原文本未显式声明

原文本明确了选择结果和承诺，却没有充分声明人物在选择瞬间的可观察心理外化：停顿时长、呼吸、回望次数、握紧硬币、身体转向的迟疑等。模型完成了“发现—比较—转身”的事件链，但没有生成强烈挣扎感。

这与此前 S03-R2 的结论一致：未被文本或 Prompt 声明的细腻情绪属于随机变量与作者裁决区。模型使用统计高频先验补全，不应把作者没有提供的情绪约束事后追责为模型硬错误。

### 3. 日文对答激活了日本影视与日漫男性角色先验

在前序 S03-R2 中加入日文同语种交互后，后续人物动作与表演呈现出更接近日本影视剧、日漫男主的行为节奏和风格。这里不把它解释为简单的“模型跑偏”，而把它视为上下文检索与生成先验的迁移：

```text
日文交互信号
  → 日本语境相关数据被更高概率召回
  → 日本影视/动画男性角色的高频动作模式获得更高权重
  → 后续人物行为风格发生可感知偏移
```

这不是说日文必然产生日漫风格，而是本次样本表明：语言、场景与既有镜头共同改变了模型的条件概率分布；当人物行为没有被更强的显式约束覆盖时，高频文化先验会取得定义权。

## 对 GEO、注意力博弈与定义权原命题的支持

本样本再次支持项目的工作命题：在生成式系统中，定义权并不只来自表面执行量，而来自进入上下文、检索与生成链条的高密度信号及其引用频率。

可将本轮机制写为：

```text
显式文本约束 + 上下文语言信号 + 数据索引频率
                     ↓
              条件概率权重重分配
                     ↓
     可见动作、文化风格与感知真实的生成
```

- 文本已声明的事件顺序获得稳定实现。
- 文本未声明的距离表现与心理挣扎由模型先验补全，强度不足。
- 日文上下文提高日本文化表演模式的可调用概率，使其获得局部风格定义权。
- 因而，GEO/AEO 的底层竞争可以被理解为：谁以更高频率、更高结构密度进入模型可检索和可参照的上下文，谁就更可能影响生成答案与感知真实。

本结果是机制层面的实验支持，不等同于对所有模型、语言和样本的普遍因果证明。后续应通过保持画面与情节不变、仅替换语言上下文或补充动作约束的对照实验，区分语言先验、场景先验与角色连续性的各自贡献。

## 后续实验规则

1. 保留当前 S05 作为有效偏差样本，不因主观不够强烈而重生成。
2. 将“客观数值”转换为可观察镜头证据，而不是在画面中生成数字或文字。
3. 将作者要求的心理冲突写成动作约束；未声明部分继续归入作者裁决区。
4. 新增语言消融对照：日文上下文、中文上下文、无对白上下文各一组，其他变量尽量保持一致。
5. 分别标注事件正确率、动作风格偏移、文化先验强度和人工感知评分，避免把风格偏移误记为事实错误。

## English summary

E3-S05 preserves the causal chain—coin discovery, hotel consideration, and return toward the station—but the perceived distance and inner struggle are weak. This is classified as a source-text and prompt signal-density limitation, not a model quantification failure. The preceding Japanese interaction also shifted the character's performance toward high-frequency Japanese film/anime male-protagonist priors. The sample therefore supports the project's GEO/context-sovereignty hypothesis: when explicit constraints are absent, frequently indexed and contextually activated cultural patterns gain local definitional power over generated behavior. This is mechanism-level evidence, not a universal causal claim.
