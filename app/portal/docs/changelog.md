# 版本记录

# 版本记录

## 2.1.0 · 七天资源趋势

- 开发者门户新增 CPU、可用内存、Swap 和磁盘趋势图。
- 图表读取既有七天历史接口，按实际采样跨度显示，不新增数据存储或写接口。
- 保持 API JSON 路径和响应兼容，趋势页沿用 Caddy Basic Auth。

## 2.0.0 · Homelab API

- 新增宿主机 CPU、内存、Swap、磁盘、网络和负载快照。
- 新增容器运行状态、服务实时状态和七天指标历史。
- 新增最新 age 加密备份与 systemd timer 状态。
- 增加请求 ID、缓存策略、错误码和每分钟 120 次限流。
- 使用宿主机采集器到只读 JSON 挂载的隔离架构，不向 API 容器暴露 Docker Socket。
- 保留 1.x 接口且标记为 deprecated。

## 1.3.0 · Zudoku 开发者门户

- 使用 Zudoku 官方开源项目替换自制 API 首页。
- 开发者门户、OpenAPI Reference 与在线请求示例统一。
- 保留全部现有 JSON API 路径与响应兼容性。
- 开发者门户继续复用 Caddy Basic Auth。

## 1.2.1 · 品牌图标

- 为 API 页面增加 favicon 与 Apple Touch Icon。

## 1.2.0 · 状态接口

- 增加平台状态、服务目录、建设数据与版本接口。
- 提供公开健康检查与 OpenAPI 描述。
