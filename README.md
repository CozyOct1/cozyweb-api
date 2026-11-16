# CozyWeb API

FastAPI 只读 JSON API 与 Zudoku 开发者门户。Zudoku 只在本机构建，生产镜像仅包含预渲染静态产物，不运行 Node.js。

CozyWeb Homelab 的完整只读服务器、容器、服务、备份与自动化 API。

当前版本：`2.0.0`。OpenAPI 驱动的 Zudoku 门户与生产路由保持同步。

## 入口

- 仪表盘：`https://api.cozyweb.cloud/`
- 健康检查：`/health`
- 公开摘要：`/api/v1/overview`
- API 元信息：`/api/v1/meta`
- 宿主机指标：`/api/v1/infrastructure/system`
- 容器状态：`/api/v1/infrastructure/containers`
- 七天历史：`/api/v1/infrastructure/history`
- 服务目录：`/api/v1/services`
- 最新备份：`/api/v1/backups/latest`
- 自动化状态：`/api/v1/automation`
- API 文档：`/docs/introduction`（由 Caddy Basic Auth 保护）
- SVG 图标：`/favicon.svg`
- 兼容 favicon：`/favicon.ico`
- Apple Touch 图标：`/apple-touch-icon.png`

## 安全边界

- 不读取 Docker Socket。
- 不返回容器 ID、主机进程、日志或凭据。
- 主机采集器以 oneshot 方式生成 JSON；API 容器只读挂载快照。
- 容器以非 root 用户运行，根文件系统只读，移除全部 Linux capabilities。
- 不发布宿主机 8000 端口；公网流量仅通过 Caddy。
- 不提供写接口、命令执行、Docker 控制或 systemd 控制。
- 精确主机、容器、服务和备份路径在 Caddy 层受 Basic Auth 保护。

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
