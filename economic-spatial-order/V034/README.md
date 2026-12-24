# 抹茶🍵AI 猎金游戏

[进入训练大厅](https://kefanl129-cmd.github.io/Cognitive-Mapping-Lab-Abstract-to-Reality/economic-spatial-order/V034/)

在故事里识别压力，在经营沙盘里观察反馈，在市场演练里检验自己的风险纪律。15 项训练共享入口、规则与复盘记录。没有交易账户、真实资金或收益排名。

- [故事训练](https://kefanl129-cmd.github.io/Cognitive-Mapping-Lab-Abstract-to-Reality/economic-spatial-order/V034/#library/1) · 从众、信誉、证据、资源与流动性。
- [经营沙盘](https://kefanl129-cmd.github.io/Cognitive-Mapping-Lab-Abstract-to-Reality/economic-spatial-order/V034/#library/2) · 双场客流、注意力竞争和宏观分层。
- [市场演练](https://kefanl129-cmd.github.io/Cognitive-Mapping-Lab-Abstract-to-Reality/economic-spatial-order/V034/#33) · 将写下的规则带入 92 个历史窗口。先比较计划、意向和动作，再看结果。

点击课程下方「带入市场演练」保存原则。市场演练自动记录已提交动作。其他模块通过手动复盘共享内容，退出课程前请先保存笔记或导出，模块内部临时状态不会保留。浏览器本地存储可用时持久保存，可导出 JSON。请勿在共享设备填写隐私。行情快照依赖外部服务。

## 教练与部署

下载 index.html 即可运行。Pages 版规则教练支持选课、行为反思和复盘查询。未匹配的问题仅在浏览器提供可用的 LanguageModel API 且支持当前语言时尝试本地生成。没有在线模型保证。

可选本机版使用 Python 3。在个人设备的环境变量中设置 OPENAI_API_KEY 后执行 python serve.py，访问 http://127.0.0.1:8034/ 。可选 OPENAI_MODEL。自由问题与当前课程名会发送给 OpenAI Responses API，可能产生费用。不要将密钥写入页面或仓库。仅限本机，未配置公网鉴权。

## 工程

app.html 是大厅源码，build.py 读取同级 V019 至 V033 目录并生成单文件。下载包内附模块源文件。python test_demo.py 使用 Playwright 与 /usr/bin/chromium 检查双尺寸、课程打开、规则导航、跨课复盘与超限拦截。未覆盖真实行情服务或在线模型。
