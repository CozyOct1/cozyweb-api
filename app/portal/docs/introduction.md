# CozyWeb API

# 使用 CozyWeb API 构建自动化

CozyWeb API 是这套 Homelab 的程序化入口。它以 FastAPI 提供稳定的 JSON 接口，用于读取宿主机资源、容器状态、服务目录、加密备份、systemd 自动化和七天历史指标。

:::tip[当前版本]
API `v2.1.0` · HTTPS · JSON · 只读
:::

## 核心特性

- **OpenAPI 驱动**：接口文档与 FastAPI 数据模型保持同步。
- **完整只读**：提供真实运维数据，但不提供命令执行、Docker 控制或文件写入。
- **安全分层**：健康检查和低敏感摘要公开，精确主机、容器和备份数据受认证保护。
- **隔离采集**：宿主机采集器仅写入 JSON 快照，API 容器只读挂载，不挂载 Docker Socket。
- **可自动化**：可供监控、脚本、个人工具和后续应用复用。
- **资源趋势**：在开发者门户查看 CPU、可用内存、Swap 和磁盘的实际历史采样。

## 基础地址

```text
https://api.cozyweb.cloud
```

## 第一个请求

```bash
curl --fail --silent https://api.cozyweb.cloud/health
```

```json
{"status":"ok","snapshot":"fresh","version":"2.1.0"}
```

[查看资源趋势](/docs/trends) · [查看快速开始](/docs/getting-started) · [浏览 API Reference](/docs/reference)
