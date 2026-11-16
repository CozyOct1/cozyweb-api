# 快速开始

# 快速开始

CozyWeb API 使用标准 HTTPS 和 JSON，无需安装专用 SDK。

## cURL

```bash
curl --fail --silent https://api.cozyweb.cloud/api/status
```

## JavaScript

```javascript
const response = await fetch("https://api.cozyweb.cloud/api/status");
if (!response.ok) throw new Error(`HTTP ${response.status}`);
const status = await response.json();
console.log(status.api_version);
```

## Python

```python
from urllib.request import urlopen
import json

with urlopen("https://api.cozyweb.cloud/api/status", timeout=5) as response:
    status = json.load(response)

print(status["api_version"])
```

## 接口选择

| 目标 | 接口 |
|---|---|
| 只确认 API 是否可用 | `GET /health` |
| 读取版本、运行时间和统计 | `GET /api/status` |
| 读取 CozyWeb 服务数据 | `GET /api/services` |
| 读取建设数据 | `GET /api/projects` |
| 读取精确 API 版本 | `GET /api/version` |

:::note
请在客户端设置合理超时。监控请求建议使用 3–5 秒。
:::
