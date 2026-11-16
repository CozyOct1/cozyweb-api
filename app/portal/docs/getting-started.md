# 快速开始

# 快速开始

CozyWeb API 使用标准 HTTPS 和 JSON，无需安装专用 SDK。

## cURL

```bash
curl --fail --silent https://api.cozyweb.cloud/api/v1/overview
```

## JavaScript

```javascript
const response = await fetch("https://api.cozyweb.cloud/api/v1/overview");
if (!response.ok) throw new Error(`HTTP ${response.status}`);
const status = await response.json();
console.log(status.services.containers_running);
```

## Python

```python
from urllib.request import urlopen
import json

with urlopen("https://api.cozyweb.cloud/api/v1/overview", timeout=5) as response:
    status = json.load(response)

print(status["services"]["containers_running"])
```

## 接口选择

| 目标 | 接口 |
|---|---|
| 只确认 API 是否可用 | `GET /health` |
| 读取公开平台摘要 | `GET /api/v1/overview` |
| 读取宿主机 CPU、内存、Swap、磁盘 | `GET /api/v1/infrastructure/system` |
| 读取容器运行和健康状态 | `GET /api/v1/infrastructure/containers` |
| 读取五分钟粒度历史指标 | `GET /api/v1/infrastructure/history` |
| 读取服务目录与实时状态 | `GET /api/v1/services` |
| 读取最新加密备份 | `GET /api/v1/backups/latest` |
| 读取自动备份 timer | `GET /api/v1/automation` |
| 读取 API 能力与版本 | `GET /api/v1/meta` |

:::note
请在客户端设置合理超时。监控请求建议使用 3–5 秒。
:::
