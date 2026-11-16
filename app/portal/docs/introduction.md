# CozyWeb API

# 使用 CozyWeb API 构建自动化

CozyWeb API 是这套 Homelab 的程序化入口。它以 FastAPI 提供稳定的 JSON 接口，用于读取平台状态、服务目录和建设信息。

:::tip[当前版本]
API `v1.3.0` · HTTPS · JSON · 只读
:::

## 核心特性

- **OpenAPI 驱动**：接口文档与 FastAPI 数据模型保持同步。
- **轻量只读**：不提供修改服务、控制容器或写入数据的能力。
- **安全分层**：健康检查和 JSON 接口可公开读取，开发者门户受认证保护。
- **可自动化**：可供监控、脚本、个人工具和后续应用复用。

## 基础地址

```text
https://api.cozyweb.cloud
```

## 第一个请求

```bash
curl --fail --silent https://api.cozyweb.cloud/health
```

```json
{"status":"ok"}
```

[查看快速开始](/docs/getting-started) · [浏览 API Reference](/docs/reference)
