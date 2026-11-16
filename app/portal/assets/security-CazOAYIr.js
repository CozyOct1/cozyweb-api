import{t as e}from"./jsx-runtime-lTuChwRC.js";import{n as t}from"./lib-BttBLMlh.js";var n=e(),r=`/health、/api/v1/meta、/api/v1/overview 及兼容用的低敏感旧接口可直接通过 HTTPS 读取。它们不接受写操作。`,i=[{depth:1,text:`访问与安全`,id:`访问与安全`,children:[{depth:2,text:`公开 JSON 接口`,id:`公开-json-接口`},{depth:2,text:`受保护的运维数据`,id:`受保护的运维数据`},{depth:2,text:`受保护的开发者门户`,id:`受保护的开发者门户`},{depth:2,text:`传输安全`,id:`传输安全`}]}],a={title:`访问与安全`,description:`CozyWeb API 的公开边界、认证和数据原则。`,lastModifiedTime:`2026-11-16T09:08:24.621Z`},o=`pages/docs/security.mdx`;function s(e){let r={caution:`caution`,code:`code`,h1:`h1`,h2:`h2`,li:`li`,p:`p`,ul:`ul`,...t(),...e.components};return(0,n.jsxs)(n.Fragment,{children:[(0,n.jsx)(r.h1,{id:`访问与安全`,children:`访问与安全`}),`
`,(0,n.jsx)(r.h2,{id:`公开-json-接口`,children:`公开 JSON 接口`}),`
`,(0,n.jsxs)(r.p,{children:[(0,n.jsx)(r.code,{inline:`true`,children:`/health`}),`、`,(0,n.jsx)(r.code,{inline:`true`,children:`/api/v1/meta`}),`、`,(0,n.jsx)(r.code,{inline:`true`,children:`/api/v1/overview`}),` 及兼容用的低敏感旧接口可直接通过 HTTPS 读取。它们不接受写操作。`]}),`
`,(0,n.jsx)(r.h2,{id:`受保护的运维数据`,children:`受保护的运维数据`}),`
`,(0,n.jsxs)(r.p,{children:[(0,n.jsx)(r.code,{inline:`true`,children:`/api/v1/infrastructure/*`}),`、`,(0,n.jsx)(r.code,{inline:`true`,children:`/api/v1/services*`}),`、`,(0,n.jsx)(r.code,{inline:`true`,children:`/api/v1/backups/*`}),` 和 `,(0,n.jsx)(r.code,{inline:`true`,children:`/api/v1/automation`}),` 使用与开发者门户相同的 Caddy Basic Auth。它们只读取由宿主机采集器产生的静态 JSON 快照。`]}),`
`,(0,n.jsx)(r.h2,{id:`受保护的开发者门户`,children:`受保护的开发者门户`}),`
`,(0,n.jsxs)(r.p,{children:[(0,n.jsx)(r.code,{inline:`true`,children:`/docs/*`}),` 和 `,(0,n.jsx)(r.code,{inline:`true`,children:`/openapi.json`}),` 继续复用 CozyWeb 现有的 Caddy Basic Auth。认证在反向代理层完成，FastAPI 与 Zudoku 不保存账号密码。`]}),`
`,(0,n.jsx)(r.caution,{children:(0,n.jsx)(r.p,{children:`不要把 Basic Auth 密码、SSH 私钥、age 私钥或任何 Token 写入 API 请求、文档或 Git 仓库。`})}),`
`,(0,n.jsx)(r.h2,{id:`传输安全`,children:`传输安全`}),`
`,(0,n.jsxs)(r.ul,{children:[`
`,(0,n.jsx)(r.li,{children:`Caddy 是唯一公网 Web 入口。`}),`
`,(0,n.jsx)(r.li,{children:`HTTP 自动跳转到 HTTPS。`}),`
`,(0,n.jsx)(r.li,{children:`数据库、Docker API 和 Caddy Admin API 均不公开。`}),`
`,(0,n.jsx)(r.li,{children:`公开 API 保持只读，写接口必须在未来单独设计认证和授权。`}),`
`,(0,n.jsx)(r.li,{children:`API 容器不挂载 Docker Socket，不能调用 systemctl，不能执行宿主机命令。`}),`
`,(0,n.jsx)(r.li,{children:`所有路径均限制为每客户端每分钟 120 次请求。`}),`
`]})]})}function c(e={}){let{wrapper:r}={...t(),...e.components};return r?(0,n.jsx)(r,{...e,children:(0,n.jsx)(s,{...e})}):s(e)}export{o as __filepath,c as default,r as excerpt,a as frontmatter,i as tableOfContents};
//# sourceMappingURL=security-CazOAYIr.js.map