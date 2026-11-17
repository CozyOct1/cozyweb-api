# CozyWeb API 开发者门户

此目录保存 Zudoku 源码。页面与侧边栏在 `pages/docs/` 和 `zudoku.config.tsx` 中维护；`components/HistoryCharts.tsx` 从现有只读历史接口绘制四项资源趋势。

## 构建

```bash
npm ci
npm run lint
npx tsc --noEmit
npm run build
```

将 `dist/` 中的静态文件同步到 `../app/portal/`，不复制 sourcemap；生产镜像不运行 Node.js。`../app/main.py` 负责提供这些静态文件，Caddy 保护 `/docs/*`。

OpenAPI 定义从当前 FastAPI 路由导出到 `apis/cozyweb-openapi.json`。更新 JSON 路由或版本时，同步重建门户并核对 API Reference。

开发流程、接口清单与安全边界见仓库根目录 [README](../README.md)。
