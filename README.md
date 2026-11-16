# CozyWeb API

FastAPI 只读 JSON API 与 Zudoku 开发者门户。Zudoku 只在本机构建，生产镜像仅包含预渲染静态产物，不运行 Node.js。

CozyWeb Homelab 的轻量只读状态接口和服务仪表盘。

当前版本：`1.2.1`。状态中心、Swagger UI 和 ReDoc 使用同一套本地托管的 CozyWeb API 图标，不依赖外部 favicon 服务。

## 入口

- 仪表盘：`https://api.cozyweb.cloud/`
- 健康检查：`/health`
- 平台状态：`/api/status`
- 服务目录：`/api/services`
- 项目进度：`/api/projects`
- 版本信息：`/api/version`
- API 文档：`/docs`（由 Caddy Basic Auth 保护）
- ReDoc：`/redoc`（由 Caddy Basic Auth 保护）
- SVG 图标：`/favicon.svg`
- 兼容 favicon：`/favicon.ico`
- Apple Touch 图标：`/apple-touch-icon.png`

## 安全边界

- 不读取 Docker Socket。
- 不返回内网 IP、容器 ID、主机进程、日志或凭据。
- 容器以非 root 用户运行，根文件系统只读，移除全部 Linux capabilities。
- 不发布宿主机 8000 端口；公网流量仅通过 Caddy。
- 无数据库和可变持久化数据。

## 本地运行

```bash
docker compose -f compose.example.yaml up --build
```

生产 Compose 位于 `/opt/homelab/compose/fastapi/compose.yaml`；仓库中的 `compose.example.yaml` 仅用于本地复现，不会覆盖生产配置。

## 测试

容器健康后执行：

```bash
docker exec -i fastapi python - < tests/test_api.py
```

项目由 `cozy` 维护，仅用于 CozyWeb Homelab。
