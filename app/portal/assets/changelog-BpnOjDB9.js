import{t as e}from"./jsx-runtime-lTuChwRC.js";import{n as t}from"./lib-BttBLMlh.js";var n=e(),r=[{depth:1,text:`版本记录`,id:`版本记录`,children:[{depth:2,text:`2.0.0 · Homelab API`,id:`200--homelab-api`},{depth:2,text:`1.3.0 · Zudoku 开发者门户`,id:`130--zudoku-开发者门户`},{depth:2,text:`1.2.1 · 品牌图标`,id:`121--品牌图标`},{depth:2,text:`1.2.0 · 状态接口`,id:`120--状态接口`}]}],i={title:`版本记录`,description:`CozyWeb API 与开发者门户的变更记录。`,lastModifiedTime:`2026-11-16T09:08:24.638Z`},a=`pages/docs/changelog.mdx`;function o(e){let r={h1:`h1`,h2:`h2`,li:`li`,ul:`ul`,...t(),...e.components};return(0,n.jsxs)(n.Fragment,{children:[(0,n.jsx)(r.h1,{id:`版本记录`,children:`版本记录`}),`
`,(0,n.jsx)(r.h2,{id:`200--homelab-api`,children:`2.0.0 · Homelab API`}),`
`,(0,n.jsxs)(r.ul,{children:[`
`,(0,n.jsx)(r.li,{children:`新增宿主机 CPU、内存、Swap、磁盘、网络和负载快照。`}),`
`,(0,n.jsx)(r.li,{children:`新增容器运行状态、服务实时状态和七天指标历史。`}),`
`,(0,n.jsx)(r.li,{children:`新增最新 age 加密备份与 systemd timer 状态。`}),`
`,(0,n.jsx)(r.li,{children:`增加请求 ID、缓存策略、错误码和每分钟 120 次限流。`}),`
`,(0,n.jsx)(r.li,{children:`使用宿主机采集器到只读 JSON 挂载的隔离架构，不向 API 容器暴露 Docker Socket。`}),`
`,(0,n.jsx)(r.li,{children:`保留 1.x 接口且标记为 deprecated。`}),`
`]}),`
`,(0,n.jsx)(r.h2,{id:`130--zudoku-开发者门户`,children:`1.3.0 · Zudoku 开发者门户`}),`
`,(0,n.jsxs)(r.ul,{children:[`
`,(0,n.jsx)(r.li,{children:`使用 Zudoku 官方开源项目替换自制 API 首页。`}),`
`,(0,n.jsx)(r.li,{children:`开发者门户、OpenAPI Reference 与在线请求示例统一。`}),`
`,(0,n.jsx)(r.li,{children:`保留全部现有 JSON API 路径与响应兼容性。`}),`
`,(0,n.jsx)(r.li,{children:`开发者门户继续复用 Caddy Basic Auth。`}),`
`]}),`
`,(0,n.jsx)(r.h2,{id:`121--品牌图标`,children:`1.2.1 · 品牌图标`}),`
`,(0,n.jsxs)(r.ul,{children:[`
`,(0,n.jsx)(r.li,{children:`为 API 页面增加 favicon 与 Apple Touch Icon。`}),`
`]}),`
`,(0,n.jsx)(r.h2,{id:`120--状态接口`,children:`1.2.0 · 状态接口`}),`
`,(0,n.jsxs)(r.ul,{children:[`
`,(0,n.jsx)(r.li,{children:`增加平台状态、服务目录、建设数据与版本接口。`}),`
`,(0,n.jsx)(r.li,{children:`提供公开健康检查与 OpenAPI 描述。`}),`
`]})]})}function s(e={}){let{wrapper:r}={...t(),...e.components};return r?(0,n.jsx)(r,{...e,children:(0,n.jsx)(o,{...e})}):o(e)}export{a as __filepath,s as default,i as frontmatter,r as tableOfContents};
//# sourceMappingURL=changelog-BpnOjDB9.js.map