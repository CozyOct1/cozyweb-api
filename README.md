# CozyWeb API

CozyWeb 的只读运维 API 和开发者门户。FastAPI 提供服务目录、运行摘要和主机指标，Zudoku 门户展示最近七天内的资源采样。

[访问站点](https://api.cozyweb.cloud/) · [开发者门户](https://api.cozyweb.cloud/docs/introduction) · [v2.1.0](https://github.com/CozyOct1/cozyweb-api/tree/v2.1.0)

## 试用公开 API

公开端点无需账号，可以直接检查版本和运行摘要。

```bash
curl -fsS https://api.cozyweb.cloud/api/v1/meta
curl -fsS https://api.cozyweb.cloud/api/v1/overview
```

| 入口 | 作用 | 访问条件 |
| --- | --- | --- |
| [健康检查](https://api.cozyweb.cloud/health) | 查看服务和采集快照状态 | 公开 |
| [API 元数据](https://api.cozyweb.cloud/api/v1/meta) · [平台摘要](https://api.cozyweb.cloud/api/v1/overview) | 查看版本、服务数量和运行概况 | 公开 |
| [接口参考](https://api.cozyweb.cloud/docs/reference) · [七天资源趋势](https://api.cozyweb.cloud/docs/trends) · [OpenAPI](https://api.cozyweb.cloud/openapi.json) | 查看接口定义和资源采样图表 | 需要站点认证 |

## 本地运行

准备 Docker 和空闲的本机 8000 端口，在仓库根目录构建并启动。镜像使用仓库中的门户静态文件。

```bash
docker build -t cozyweb-api:local .
docker run --rm --name cozyweb-api-local -p 127.0.0.1:8000:8000 cozyweb-api:local
```

保持容器运行，在另一个终端查看服务版本和健康状态。

```bash
curl -fsS http://127.0.0.1:8000/api/v1/meta
curl -fsS http://127.0.0.1:8000/health
```

本地未挂载采集快照时，健康接口会返回 `degraded` 和 `snapshot: unavailable`。

## 部署与维护

- API 容器以非 root 用户运行，只读挂载宿主机指标。自行部署时，先配置采集器和数据目录。线上由 Caddy 为开发者门户、OpenAPI 和详细主机、容器、备份及历史数据接口执行 HTTP Basic Auth。自行部署应在反向代理中配置对应的访问控制。[Compose 示例](compose.example.yaml) · [采集器单元](systemd/)
- 每周简报从 Miniflux 和 Typecho 读取内容。预览和发布都需要读取这两套数据库。传入 `--preview` 可输出简报 JSON，确认后再发布。[简报源码](digest/weekly_digest.py)
- 现有提交和版本标签沿用原 Gitea 仓库。历史发布说明仍可查阅。[原 Gitea 仓库](https://git.cozyweb.cloud/cozy/cozyweb-api) · [历史发布](https://git.cozyweb.cloud/cozy/cozyweb-api/releases)

## 项目结构

| 路径 | 用途 |
| --- | --- |
| [`app/`](app/) | FastAPI 应用和镜像使用的门户静态文件 |
| [`portal-source/`](portal-source/) | Zudoku 门户源码、样式和构建脚本 |
| [`collector/`](collector/) | 生成主机快照和资源历史的采集器 |
| [`digest/`](digest/) | 每周阅读与建设简报 |
| [`systemd/`](systemd/) | 采集服务和定时器 |

## 开发与检查

修改门户后，用 Node.js 22.22.0 或更高版本及 npm 构建。输出位于 `portal-source/dist/`。镜像从 `app/portal/` 读取静态文件，同步步骤见[门户开发说明](portal-source/README.md)。

```bash
cd portal-source
npm ci
npm run build
```

集成检查依赖真实状态快照，服务数量断言沿用加入 Omni Tools 前的九项服务目录。独立运行时，可用「本地运行」中的两个端点检查服务。[集成检查源码](test_api.py)

## 上游与许可

开发者门户基于 Zudoku。[Zudoku 许可](portal-source/ZUDOKU-LICENSE.md)
