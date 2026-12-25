# 高德安全密钥代理

此 Cloudflare Worker 只接受来自 `https://kefanl129-cmd.github.io` 的浏览器请求，并把高德安全密钥作为 `jscode` 在服务端加入请求。仓库不保存密钥。

## 部署

```powershell
cd chishui-3d-sandbox/amap-proxy
npx wrangler login
npx wrangler secret put AMAP_SECURITY_CODE
npx wrangler deploy
```

运行 `secret put` 后，在终端提示中粘贴高德控制台提供的**安全密钥**。不要把它写进命令、聊天、截图或代码文件。

部署成功后会得到类似地址：

```text
https://chishui-amap-security-proxy.<你的子域>.workers.dev
```

前端 `config.js` 中的 `serviceHost` 应填写：

```text
https://chishui-amap-security-proxy.<你的子域>.workers.dev/_AMapService
```
