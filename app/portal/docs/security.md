# 访问与安全

# 访问与安全

## 公开 JSON 接口

`/health` 和 `/api/*` 只返回经挑选的非敏感信息，可直接通过 HTTPS 读取。它们不接受写操作，也不暴露容器、数据库、文件系统或管理 API。

## 受保护的开发者门户

`/docs/*` 和 `/openapi.json` 继续复用 CozyWeb 现有的 Caddy Basic Auth。认证在反向代理层完成，FastAPI 与 Zudoku 不保存账号密码。

:::caution
不要把 Basic Auth 密码、SSH 私钥、age 私钥或任何 Token 写入 API 请求、文档或 Git 仓库。
:::

## 传输安全

- Caddy 是唯一公网 Web 入口。
- HTTP 自动跳转到 HTTPS。
- 数据库、Docker API 和 Caddy Admin API 均不公开。
- 公开 API 保持只读，写接口必须在未来单独设计认证和授权。
