# CozyWeb API

CozyWeb Homelab 的只读服务器 API 与 Zudoku 开发者门户。FastAPI 提供 JSON 接口；宿主机采集器每五分钟记录一次指标，门户显示最多七天的资源趋势。生产环境只运行 Python，Zudoku 在构建阶段生成静态页面。

当前版本：`2.1.0`。

## 入口

- [开发者门户](https://api.cozyweb.cloud/docs/introduction)
- [七天资源趋势](https://api.cozyweb.cloud/docs/trends)
- [API Reference](https://api.cozyweb.cloud/docs/reference)
- [健康检查](https://api.cozyweb.cloud/health)
- [Gitea Issues](https://git.cozyweb.cloud/cozy/cozyweb-api/issues)
- [版本发布](https://git.cozyweb.cloud/cozy/cozyweb-api/releases)

公开接口为 `/health`、`/api/v1/meta`、`/api/v1/overview`。`/docs/*`、`/openapi.json` 和精确主机、容器、服务、备份、历史指标接口由 Caddy Basic Auth 保护。完整接口清单以 OpenAPI 为准。

## 开发工作流

1. 在 Gitea Issues 记录需求或缺陷、验收条件和影响范围。
2. 从 `main` 创建 `codex/<主题>` 分支；一个分支处理一个 Issue。
3. 提交源码、门户构建输入、必要的测试与文档。提交信息说明实际变化，PR 描述关联 Issue。
4. 在分支上运行门户构建和 API 检查，审查变更后合并到 `main`。
5. 部署并验证生产环境，再创建语义化版本标签 `vMAJOR.MINOR.PATCH` 和 Gitea Release，记录变更与回滚依据。

本次趋势图从 `codex/history-trends` 分支实施并以 `v2.1.0` 发布。后续功能继续遵循以上流程。不要将密钥、口令、Token、真实历史快照或生产数据提交到仓库。

## 本地开发与构建

```bash
cd portal-source
npm ci
npm run build
```

构建产物位于 `portal-source/dist`，生产镜像使用预渲染页面。`app/portal` 是供镜像复制的静态产物目录。生产 Compose 位于 `/opt/homelab/compose/fastapi/compose.yaml`，仓库中的 `compose.example.yaml` 仅用于本地复现。

## 验证

```bash
docker exec -i fastapi python - < test_api.py
```

趋势页应显示四张图、实际覆盖时长和采样点数。检查 `/api/v1/infrastructure/history?limit=2016` 的结果与图表一致，确认未登录访问受保护路径返回 401，且 API 容器不具备写入宿主机历史文件的权限。

## 安全边界

- 采集器以 systemd oneshot 生成 JSON 快照；API 容器只读挂载 `/var/lib/cozyweb-api`。
- API 容器非 root、只读根文件系统、移除全部 Linux capabilities，不挂载 Docker Socket。
- 不发布宿主机 8000 端口；Caddy 是唯一公网入口。
- 不提供写接口、命令执行、Docker 控制或 systemd 控制。

项目由 `cozy` 维护，仅用于 CozyWeb Homelab。

## 每周阅读与建设简报
`digest/weekly_digest.py` 从 Miniflux 最近七天的订阅条目中按来源最多选两篇，汇总本周公开建设文章及状态采样数量。`--preview` 仅输出预览；正式运行前自动创建 Typecho SQLite 在线备份，以 ISO 周 slug 防止重复发布。systemd timer 每周日 20:00 Asia/Shanghai 执行，不需要 API 凭据。
