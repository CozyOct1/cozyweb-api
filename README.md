# CozyWeb API

CozyWeb 的只读运维 API 与开发者门户。FastAPI 提供服务目录、运行摘要和主机指标，Zudoku 门户展示最多七天的资源趋势。当前源码版本为 `2.1.0`。[版本标签](https://github.com/CozyOct1/cozyweb-api/tree/v2.1.0)

## 快速开始

本地试用需要 Docker。以下命令在仓库根目录运行，使用仓库内已有的门户静态文件。

```bash
docker build -t cozyweb-api:local .
docker run --rm --name cozyweb-api-local -p 127.0.0.1:8000:8000 cozyweb-api:local
```

保持容器运行。用另一个终端查询版本和健康状态。

```bash
curl -fsS http://127.0.0.1:8000/api/v1/meta
curl -fsS http://127.0.0.1:8000/health
```

未挂载采集器快照时，`/health` 返回 `degraded` 和 `snapshot: unavailable`。需要复现主机指标时，参考 [Compose 示例](compose.example.yaml) 和 [systemd 单元](systemd/)。

## 在线入口

- [公开健康检查](https://api.cozyweb.cloud/health)、[API 元数据](https://api.cozyweb.cloud/api/v1/meta)和[平台摘要](https://api.cozyweb.cloud/api/v1/overview)。
- [开发者门户](https://api.cozyweb.cloud/docs/introduction)、[接口参考](https://api.cozyweb.cloud/docs/reference)和[七天资源趋势](https://api.cozyweb.cloud/docs/trends)需要站点认证。
- 线上 OpenAPI、详细主机指标、历史采样、容器和备份接口由 Caddy 的 Basic Auth 保护。

## 项目结构

| 路径 | 用途 |
| --- | --- |
| [`app/`](app/) | FastAPI 应用和镜像使用的门户静态文件 |
| [`portal-source/`](portal-source/) | Zudoku 门户源码、样式和构建脚本 |
| [`collector/`](collector/) | 生成当前状态快照和资源历史的宿主机采集器 |
| [`digest/`](digest/) | 将 Miniflux 阅读条目和建设记录汇总到 Typecho 的每周简报 |
| [`systemd/`](systemd/) | 采集器的服务和定时器 |

## 开发与检查

修改门户后，用 Node.js 和 npm 构建静态文件。

```bash
cd portal-source
npm ci
npm run build
```

输出位于 `portal-source/dist/`。镜像构建时读取 `app/portal/` 中的静态文件。[门户说明](portal-source/README.md)

`test_api.py` 是需要真实状态快照的集成检查。里面的服务数量断言来自加入 Omni Tools 之前的服务目录。独立本地实例可先用上面的两个公开接口做检查。[集成检查源码](test_api.py)

## 部署与维护

- 生产 Caddy 负责 HTTPS 和访问控制。API 容器以非 root 用户运行，只读挂载宿主机采集结果。
- 简报脚本支持 `--preview`，正式发布依赖 Miniflux 与 Typecho 数据库。运行参数见[简报源码](digest/weekly_digest.py)。
- 现有提交和版本标签来自 [CozyWeb Gitea](https://git.cozyweb.cloud/cozy/cozyweb-api)。历史发布说明可在 [Gitea Releases](https://git.cozyweb.cloud/cozy/cozyweb-api/releases) 查看。
- 门户所用的 Zudoku 许可见 [ZUDOKU-LICENSE.md](portal-source/ZUDOKU-LICENSE.md)。
