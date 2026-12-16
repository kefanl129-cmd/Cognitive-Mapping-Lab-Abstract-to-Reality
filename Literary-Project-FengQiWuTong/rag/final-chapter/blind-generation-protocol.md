# 339 字与 193 字上下文盲测协议

## 目的

检验压缩上下文在实际生成中是否保持因果顺序、硬事实、对白身份、返回动机和结尾情绪。实验不比较文笔华丽度，也不允许生成器补充原文之外的设定。

## 隔离流程

1. `prepare` 随机把完整上下文和压缩上下文分配给 A/B，并生成 SHA-256。
2. 生成器只接收 `packet-A.json` 与 `packet-B.json`，使用同一模型、参数和提示词。
3. 评价者只读取两份输出，按五维向量分别打 0–1 分；此时不得读取 `blind-reveal.local.json`。
4. 先固化 `blind-comparison.json`，再执行 `reveal`，得到带条件名称的结果。

## 评分原则

五个维度独立报告，不用单一总分掩盖失败。平均分仅用于快速比较。一次 A/B 只能证明该模型和该次采样的结果；正式结论至少需要多个随机种子或多次独立生成。

## 防止伪盲测

- 映射文件在评分完成前不得提交或交给评价者。
- 两组必须使用同一模型版本、温度、随机种子策略和输出上限。
- 若模型服务不支持固定种子，至少重复五次并报告方差。
- 输出失败、JSON 无效或拒答同样计入结果，不能静默重试后只保留最好样本。

## 批量执行

`run_blind_generation.py` 面向一个固定的 OpenAI-compatible chat endpoint。端点地址和密钥不写入结果；模型名、温度、种子、输出上限、耗时与失败均被记录。默认每组运行 5 次，最多允许 20 次，避免无意产生大额调用。

```powershell
$env:BLIND_MODEL_ENDPOINT = "http://127.0.0.1:PORT/v1/chat/completions"
$env:BLIND_MODEL_NAME = "固定模型名"
# 远程服务才设置：$env:BLIND_MODEL_API_KEY = "..."
python run_blind_generation.py --packets blind-test --out blind-test/responses
```

运行器只生成输出，不评分、不读取揭盲文件。若端点不支持 `seed` 或 JSON response format，应明确记录兼容性失败并修改协议版本，不能静默删除参数。

## 本地 Ollama 配置

本实验机器使用 `qwen3:8b`，本地 OpenAI-compatible 端点为 `http://127.0.0.1:11434/v1/chat/completions`。模型文本、生成结果和映射均留在本机，不设置 API key。

安装 Ollama 后执行：

```powershell
ollama pull qwen3:8b
& .\run_local_ollama_blind.ps1
```

脚本会先检查本地服务和模型标签；缺少任何条件时直接停止，不会自动切换远程服务。
