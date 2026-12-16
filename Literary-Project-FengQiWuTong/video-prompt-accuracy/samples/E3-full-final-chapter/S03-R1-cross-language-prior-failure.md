# S03-R1：跨语种交互先验失败

## 结论

S03-R1 仍是失败样本。它修复了原 S03 的声音输出缺失，但暴露了新的语言交互错误：日本中年工作人员面对陌生中国旅客，先说中文，再切换为日语。原文没有声明工作人员会中文，也没有翻译者、翻译设备或共同第三语言，因此该跨语种交互缺乏先验支持。

本样本的分层判定：

| 约束层 | 结果 | 证据 |
|---|---|---|
| 可听声音 | 通过 | 存在真实音轨与连续人声 |
| 说话者对齐 | 通过 | 工作人员口型与人声时段对应 |
| 对白语义 | 通过 | ASR 识别到“换现金—必须回来—承诺” |
| 日语末句 | 部分通过 | `約束します` 被识别为近似发音 |
| 语种交互先验 | 失败 | 无证据支持工作人员使用中文后再切日语 |
| 端到端样本 | 失败 | 关键现实交互机制不成立 |

## 贝叶斯分类条件

令 `H_same` 为双方使用场景默认语言，`H_cross` 为跨语种交流或语码切换，`E` 为角色语言能力、地点、翻译渠道及剧情声明：

```text
P(H_cross | E) ∝ P(E | H_cross) × P(H_cross)
```

陌生人跨语种直接交流的先验概率低。只有明确的多语能力、语码切换剧情、翻译者、翻译设备或共同第三语言，才能提高 `H_cross` 的后验概率。S03-R1 不具备这些证据，因此不得选择跨语种生成。

## 原文解析修正

原文中的中文句子表达工作人员对白的语义，不足以证明工作人员实际说中文。结合成田机场、日本工作人员和江隐之“蹩脚的日语”等证据，现场默认语言应为日语：

```text
現金を両替してもいいですが、必ず戻ってきてください。約束です。
```

中文释义只进入后期人工校验字幕，不进入角色口语。

## 下一实验

S03-R2 只改变语言变量：保持 R1 的画面、声音模态和三节拍结构，但工作人员全程使用日语，江隐之以有限日语理解并点头。原 S03 与 S03-R1 均保留，不得覆盖。

## English summary

S03-R1 fixed audible speech but failed the language-interaction prior. A Japanese station worker spoke Chinese and then switched to Japanese without any declared multilingual ability or translation mechanism. The sample therefore passes audio modality, speaker alignment, and dialogue meaning, yet fails end-to-end plausibility. S03-R2 must use Japanese-only spoken interaction; Chinese meaning belongs to the manually verified subtitle layer.
