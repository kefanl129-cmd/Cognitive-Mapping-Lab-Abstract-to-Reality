# 四渡赤水 3D动态军事沙盘

双模式浏览器沙盘：默认使用零依赖 Canvas 3D 投影，配置后可切换到高德 `v2.1Beta` 三维地形。支持拖动旋转、滚轮缩放、四阶段时间轴、自动推演、路线动画、渡口标记和三项状态指标。

公开路径：`/chishui-3d-sandbox/`

## 安全配置

1. 在高德控制台创建 **Web 端（JS API）** Key，并把域名白名单限制为作品集域名。
2. 将 `config.example.js` 的字段配置到 `config.js`，只填写公开 Key 与代理地址。
3. 安全密钥只存入 Cloudflare Worker、Vercel 或自有服务的环境变量，由 `serviceHost` 代理请求。
4. 不要把安全密钥、私钥或令牌写入本仓库。未配置或加载失败时页面自动保留本地沙盘。

Cloudflare Worker 代理已经放在 `amap-proxy/`，具体命令见其 README。部署后只需修改公开的 `config.js`：

```js
window.CHISHUI_MAP_CONFIG = {
  amapKey: "高德 Web端（JS API）公开 Key",
  serviceHost: "https://你的Worker域名/_AMapService"
};
```

> 路线坐标用于交互叙事与空间关系表达，不作为精确军事史地理复原结论。
