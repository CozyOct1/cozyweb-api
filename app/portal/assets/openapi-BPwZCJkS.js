const __vite__mapDeps=(i,m=__vite__mapDeps,d=(m.f||(m.f=["./createServer-B7eKI-Mu.js","./rolldown-runtime-BWaJ3C7D.js","./slugify-bXvLWs_E.js","./constants-DezTRlnT.js","./preload-helper-CRzLMJPS.js","./OasProvider-Cj3yGkiL.js","./react-CaKr0epQ.js","./components-BKEiKLyp.js","./joinUrl-BR8hJ4G7.js","./useBaseQuery-CseEOX8P.js","./jsx-runtime-lTuChwRC.js","./OperationList-DuEKwlEq.js","./dist-BUwp88WZ.js","./utils-DL-w7FsW.js","./dist-DPlyxOyW.js","./cn-D0T3A-kS.js","./useQuery-DWj9z9-K.js","./Markdown-Dr1CPpR2.js","./lib-BttBLMlh.js","./lib-C6sZ7wlx.js","./shiki-Bygh9aXi.js","./shiki-constants-Cbz7E3qi.js","./useHighlighter-DZt6vfdU.js","./Typography-CWhGWm1z.js","./ApiHeader-ouLDhJW3.js","./lib-CCN5VnO3.js","./copy-souHI26G.js","./createLucideIcon-dpyInQuO.js","./chevron-down-Df01jMdb.js","./Select-DHN4R70C.js","./dist-CvG6Cra-.js","./Button-CvKkpWMl.js","./util-CauXilBV.js","./Combination-ChcetCwg.js","./dist-B4NlQVlN.js","./dist-Dw10BHtK.js","./ViewportAnchorContext-DheOFnmb.js","./Heading-BIbGL12N.js","./link-CLekl2g_.js","./useCopyToClipboard-ApE8n7o4.js","./DropdownMenu-B7RHPjD-.js","./AiAssistantMenuItems-CbUCBNac.js","./schemas-BdY6Kx_K.js","./Pagination-Dbhq7ncy.js","./Input-BXr3CIpz.js","./Popover-rIkv0M7c.js","./PlaygroundDialog-oCZ_2cOK.js","./dist-Dqijgka-.js","./Dialog-n2MvzU6o.js","./dist-SvmlFT7T.js","./x-BzTOOY-L.js","./react-nprogress.esm-srqI5fde.js","./mutation-CETZUjvD.js","./Collapsible-BfeQh5W_.js","./Tooltip-Ckp1Az76.js","./settings-DZye0CGL.js","./securityCredentialsStore-C3j-LI4G.js","./state-CB0rTJkt.js","./os-B--Oxg4F.js","./key-round-2kGuLlJG.js","./lock-Bhwowgbp.js","./log-out-B_KVu_nt.js","./shield-check-DrlozBFE.js","./fileUtils-DThxZXuU.js","./Command-C-Iv33jt.js","./Card-Cphw1uiE.js","./dist-BafX0xnG.js","./Spinner-DhDugmhf.js","./Alert-Cv7-z5I_.js","./SyntaxHighlight-DbFwEl8V.js","./CodeBlock-C1vLS6VD.js","./Badge-DZvm_1cj.js","./Separator-CZ_XaviP.js","./dist-yFRPhZ-K.js","./SchemaView-DapnVM8o.js","./Item-C4zoQb5v.js","./InlineCode-BuF3KTt6.js","./sanitizeMarkdownForMetatag-VnXtXuH8.js","./Callout-CGOv-__5.js","./useApiIdentitySelection-DCpQGHtr.js","./useWarmupSchema-BEYHo2w1.js","./SchemaList-Chb-U99p.js","./Toc-CNeotYTh.js","./AnchorLink-l2-u707K.js","./es-DgAtWTG-.js","./InputGroup-B1-qj4VM.js","./SchemaInfo-CwRKr8Wg.js","./sidebarStore-bm89Fpbl.js","./McpCatalog-Tx-p98T_.js","./Kbd-DEXG_-2h.js","./PlaygroundDialog-CFmZJJkd.js"])))=>i.map(i=>d[i]);
import{a as e}from"./rolldown-runtime-BWaJ3C7D.js";import{t}from"./createLucideIcon-dpyInQuO.js";import{t as n}from"./react-CaKr0epQ.js";import{G as r,H as i,L as a,g as o,n as s,t as c,u as l}from"./joinUrl-BR8hJ4G7.js";import{t as u}from"./Button-CvKkpWMl.js";import{t as d}from"./invariant-Btg-HG37.js";import{t as f}from"./preload-helper-CRzLMJPS.js";import{t as p}from"./jsx-runtime-lTuChwRC.js";import{t as m}from"./components-BKEiKLyp.js";var h={name:`circle-play`,size:24,node:[[`path`,{d:`M9 9.003a1 1 0 0 1 1.517-.859l4.997 2.997a1 1 0 0 1 0 1.718l-4.997 2.997A1 1 0 0 1 9 14.996z`,key:`kmsa83`}],[`circle`,{cx:`12`,cy:`12`,r:`10`,key:`1mglay`}]],aliases:[`play-circle`]};h.node;var g=t(h),_,v={},y=e=>{if(e.errors?.[0])throw new d(e.errors[0].message,{developerHint:"Check your configuration value `apis.type` and `apis.input` in the Zudoku config."})},b=class{config;constructor(e){e.schemaImports&&Object.assign(v,e.schemaImports),this.config=e}#e=async()=>(_||=f(()=>import(`./createServer-B7eKI-Mu.js`).then(e=>e.createServer({...this.config,schemaImports:v})),__vite__mapDeps([0,1,2,3,4]),import.meta.url),_);#t=async e=>this.config.server?fetch(this.config.server,e):(await this.#e()).fetch(`http://localhost/graphql`,e);fetch=async(e,t)=>{let n=e.match(/query (\w+)/)?.[1],r=await this.#t({method:`POST`,body:JSON.stringify({query:e,variables:t,operationName:n}),headers:{"Content-Type":`application/json`}});if(!r.ok)throw Error(`Network response was not ok`);let i=await r.json();return y(i),i.data}},x=e(n(),1),S=p(),C=(0,x.createContext)(void 0),w=({children:e,client:t})=>(0,S.jsx)(C.Provider,{value:t,children:e}),T=(e,t,...[n])=>({queryFn:()=>e.fetch(t,n),queryKey:[t.toString().replace(/\s+/g,` `).trim(),n]}),E=(e,...[t])=>{let n=(0,x.use)(C);if(n===void 0)throw Error(`useGraphQL must be used within a GraphQLProvider`);return T(n,e,...t===void 0?[]:[t])},D=class extends String{__apiType;value;__meta__;constructor(e,t){super(e),this.value=e,this.__meta__=t}toString(){return this.value}},O=new D(`
    fragment OperationsFragment on OperationItem {
  slug
  summary
  method
  description
  operationId
  contentTypes
  path
  deprecated
  extensions
  servers {
    url
    name
    description
    variables {
      name
      default
      enum
      description
    }
  }
  parameters {
    name
    in
    description
    required
    schema
    style
    explode
    allowReserved
    examples {
      name
      description
      externalValue
      value
      summary
    }
  }
  security {
    schemes {
      scopes
      scheme {
        name
        type
        description
        in
        paramName
        scheme
        bearerFormat
        openIdConnectUrl
        flows {
          implicit {
            authorizationUrl
            scopes {
              name
              description
            }
          }
          password {
            tokenUrl
            scopes {
              name
              description
            }
          }
          clientCredentials {
            tokenUrl
            scopes {
              name
              description
            }
          }
          authorizationCode {
            authorizationUrl
            tokenUrl
            scopes {
              name
              description
            }
          }
        }
      }
    }
  }
  requestBody {
    content {
      mediaType
      encoding {
        name
      }
      examples {
        name
        description
        externalValue
        value
        summary
      }
      schema
    }
    description
    required
  }
  responses {
    statusCode
    links
    description
    content {
      examples {
        name
        description
        externalValue
        value
        summary
      }
      mediaType
      encoding {
        name
      }
      schema
    }
  }
}
    `,{fragmentName:`OperationsFragment`}),k={"\n  query ServersQuery($input: JSON!, $type: SchemaType!) {\n    schema(input: $input, type: $type) {\n      url\n      servers {\n        url\n        name\n        description\n        variables {\n          name\n          default\n          enum\n          description\n        }\n      }\n    }\n  }\n":new D(`
    query ServersQuery($input: JSON!, $type: SchemaType!) {
  schema(input: $input, type: $type) {
    url
    servers {
      url
      name
      description
      variables {
        name
        default
        enum
        description
      }
    }
  }
}
    `),"\n  query GetMcpCatalog($input: JSON!, $type: SchemaType!) {\n    schema(input: $input, type: $type) {\n      title\n      description\n      tags {\n        name\n        slug\n        operations {\n          slug\n          summary\n          description\n          operationId\n          path\n          extensions\n          servers {\n            url\n            variables {\n              name\n              default\n              enum\n            }\n          }\n        }\n      }\n    }\n  }\n":new D(`
    query GetMcpCatalog($input: JSON!, $type: SchemaType!) {
  schema(input: $input, type: $type) {
    title
    description
    tags {
      name
      slug
      operations {
        slug
        summary
        description
        operationId
        path
        extensions
        servers {
          url
          variables {
            name
            default
            enum
          }
        }
      }
    }
  }
}
    `),"\n  fragment OperationsFragment on OperationItem {\n    slug\n    summary\n    method\n    description\n    operationId\n    contentTypes\n    path\n    deprecated\n    extensions\n    servers {\n      url\n      name\n      description\n      variables {\n        name\n        default\n        enum\n        description\n      }\n    }\n    parameters {\n      name\n      in\n      description\n      required\n      schema\n      style\n      explode\n      allowReserved\n      examples {\n        name\n        description\n        externalValue\n        value\n        summary\n      }\n    }\n    security {\n      schemes {\n        scopes\n        scheme {\n          name\n          type\n          description\n          in\n          paramName\n          scheme\n          bearerFormat\n          openIdConnectUrl\n          flows {\n            implicit {\n              authorizationUrl\n              scopes {\n                name\n                description\n              }\n            }\n            password {\n              tokenUrl\n              scopes {\n                name\n                description\n              }\n            }\n            clientCredentials {\n              tokenUrl\n              scopes {\n                name\n                description\n              }\n            }\n            authorizationCode {\n              authorizationUrl\n              tokenUrl\n              scopes {\n                name\n                description\n              }\n            }\n          }\n        }\n      }\n    }\n    requestBody {\n      content {\n        mediaType\n        encoding {\n          name\n        }\n        examples {\n          name\n          description\n          externalValue\n          value\n          summary\n        }\n        schema\n      }\n      description\n      required\n    }\n    responses {\n      statusCode\n      links\n      description\n      content {\n        examples {\n          name\n          description\n          externalValue\n          value\n          summary\n        }\n        mediaType\n        encoding {\n          name\n        }\n        schema\n      }\n    }\n  }\n":O,"\n  query OperationsForTag(\n    $input: JSON!\n    $type: SchemaType!\n    $tag: String\n    $untagged: Boolean\n  ) {\n    schema(input: $input, type: $type) {\n      servers {\n        url\n        name\n        description\n        variables {\n          name\n          default\n          enum\n          description\n        }\n      }\n      description\n      summary\n      title\n      url\n      version\n      tag(slug: $tag, untagged: $untagged) {\n        name\n        description\n        operations {\n          slug\n          ...OperationsFragment\n        }\n        extensions\n        next {\n          name\n          slug\n          extensions\n        }\n        prev {\n          name\n          slug\n          extensions\n        }\n      }\n    }\n  }\n":new D(`
    query OperationsForTag($input: JSON!, $type: SchemaType!, $tag: String, $untagged: Boolean) {
  schema(input: $input, type: $type) {
    servers {
      url
      name
      description
      variables {
        name
        default
        enum
        description
      }
    }
    description
    summary
    title
    url
    version
    tag(slug: $tag, untagged: $untagged) {
      name
      description
      operations {
        slug
        ...OperationsFragment
      }
      extensions
      next {
        name
        slug
        extensions
      }
      prev {
        name
        slug
        extensions
      }
    }
  }
}
    fragment OperationsFragment on OperationItem {
  slug
  summary
  method
  description
  operationId
  contentTypes
  path
  deprecated
  extensions
  servers {
    url
    name
    description
    variables {
      name
      default
      enum
      description
    }
  }
  parameters {
    name
    in
    description
    required
    schema
    style
    explode
    allowReserved
    examples {
      name
      description
      externalValue
      value
      summary
    }
  }
  security {
    schemes {
      scopes
      scheme {
        name
        type
        description
        in
        paramName
        scheme
        bearerFormat
        openIdConnectUrl
        flows {
          implicit {
            authorizationUrl
            scopes {
              name
              description
            }
          }
          password {
            tokenUrl
            scopes {
              name
              description
            }
          }
          clientCredentials {
            tokenUrl
            scopes {
              name
              description
            }
          }
          authorizationCode {
            authorizationUrl
            tokenUrl
            scopes {
              name
              description
            }
          }
        }
      }
    }
  }
  requestBody {
    content {
      mediaType
      encoding {
        name
      }
      examples {
        name
        description
        externalValue
        value
        summary
      }
      schema
    }
    description
    required
  }
  responses {
    statusCode
    links
    description
    content {
      examples {
        name
        description
        externalValue
        value
        summary
      }
      mediaType
      encoding {
        name
      }
      schema
    }
  }
}`),"\n  query SchemaInfo($input: JSON!, $type: SchemaType!) {\n    schema(input: $input, type: $type) {\n      servers {\n        url\n        description\n      }\n      license {\n        name\n        url\n        identifier\n      }\n      termsOfService\n      externalDocs {\n        description\n        url\n      }\n      contact {\n        name\n        url\n        email\n      }\n      description\n      summary\n      title\n      url\n      version\n      tags {\n        name\n        description\n        extensions\n      }\n      components {\n        securitySchemes {\n          name\n          type\n          description\n          in\n          paramName\n          scheme\n          bearerFormat\n          openIdConnectUrl\n          flows {\n            implicit {\n              authorizationUrl\n              scopes {\n                name\n                description\n              }\n            }\n            password {\n              tokenUrl\n              scopes {\n                name\n                description\n              }\n            }\n            clientCredentials {\n              tokenUrl\n              scopes {\n                name\n                description\n              }\n            }\n            authorizationCode {\n              authorizationUrl\n              tokenUrl\n              scopes {\n                name\n                description\n              }\n            }\n          }\n        }\n      }\n      webhooks {\n        name\n        method\n        summary\n        description\n      }\n    }\n  }\n":new D(`
    query SchemaInfo($input: JSON!, $type: SchemaType!) {
  schema(input: $input, type: $type) {
    servers {
      url
      description
    }
    license {
      name
      url
      identifier
    }
    termsOfService
    externalDocs {
      description
      url
    }
    contact {
      name
      url
      email
    }
    description
    summary
    title
    url
    version
    tags {
      name
      description
      extensions
    }
    components {
      securitySchemes {
        name
        type
        description
        in
        paramName
        scheme
        bearerFormat
        openIdConnectUrl
        flows {
          implicit {
            authorizationUrl
            scopes {
              name
              description
            }
          }
          password {
            tokenUrl
            scopes {
              name
              description
            }
          }
          clientCredentials {
            tokenUrl
            scopes {
              name
              description
            }
          }
          authorizationCode {
            authorizationUrl
            tokenUrl
            scopes {
              name
              description
            }
          }
        }
      }
    }
    webhooks {
      name
      method
      summary
      description
    }
  }
}
    `),"\n  query GetSchemas($input: JSON!, $type: SchemaType!) {\n    schema(input: $input, type: $type) {\n      title\n      description\n      summary\n      components {\n        schemas {\n          name\n          schema\n          extensions\n        }\n      }\n    }\n  }\n":new D(`
    query GetSchemas($input: JSON!, $type: SchemaType!) {
  schema(input: $input, type: $type) {
    title
    description
    summary
    components {
      schemas {
        name
        schema
        extensions
      }
    }
  }
}
    `),"\n  query getServerQuery($input: JSON!, $type: SchemaType!) {\n    schema(input: $input, type: $type) {\n      url\n      servers {\n        url\n        name\n        description\n        variables {\n          name\n          default\n          enum\n          description\n        }\n      }\n    }\n  }\n":new D(`
    query getServerQuery($input: JSON!, $type: SchemaType!) {
  schema(input: $input, type: $type) {
    url
    servers {
      url
      name
      description
      variables {
        name
        default
        enum
        description
      }
    }
  }
}
    `),"\n  query GetNavigationOperations($input: JSON!, $type: SchemaType!) {\n    schema(input: $input, type: $type) {\n      extensions\n      description\n      tags {\n        slug\n        name\n        extensions\n        operations {\n          summary\n          slug\n          method\n          operationId\n          path\n          isMcpServer\n        }\n      }\n      components {\n        schemas {\n          __typename\n        }\n      }\n    }\n  }\n":new D(`
    query GetNavigationOperations($input: JSON!, $type: SchemaType!) {
  schema(input: $input, type: $type) {
    extensions
    description
    tags {
      slug
      name
      extensions
      operations {
        summary
        slug
        method
        operationId
        path
        isMcpServer
      }
    }
    components {
      schemas {
        __typename
      }
    }
  }
}
    `),"\n  query SchemaWarmup($input: JSON!, $type: SchemaType!) {\n    schema(input: $input, type: $type) {\n      openapi\n    }\n  }\n":new D(`
    query SchemaWarmup($input: JSON!, $type: SchemaType!) {
  schema(input: $input, type: $type) {
    openapi
  }
}
    `)};function A(e){return k[e]??{}}var j=({tagCategories:e,tagGroups:t,expandAllTags:n})=>{let r=new Set,i=t.flatMap(t=>{let i=e.get(t.name),a=i?.type===`category`?i:void 0;a&&r.add(t.name);let o=t.tags.flatMap(n=>{if(n===t.name)return[];let i=e.get(n);return i?(r.add(n),i):[]});return!a&&o.length===0?[]:{...a,type:`category`,label:a?.label??t.name,items:[...a?.items??[],...o],collapsible:a?.collapsible??!0,collapsed:a?.collapsed??!n}}),a=Array.from(e.entries()).filter(([e])=>!r.has(e)).map(([,e])=>e);return[...i,...a]},M={get:`green`,post:`blue`,put:`yellow`,delete:`red`,patch:`purple`,options:`gray`,head:`gray`},N=({label:e,path:t,operations:n,collapsible:r,collapsed:i})=>({type:`category`,label:e,link:{type:`doc`,path:t,file:t,label:e},collapsible:r,collapsed:i,items:n.map(e=>({type:`link`,label:e.summary??e.path,to:`${t}#${e.slug}`,badge:e.isMcpServer?{label:`MCP`,color:`indigo`,invert:!0}:{label:e.method,color:M[e.method.toLowerCase()],invert:!0}}))}),P=(0,x.createContext)(void 0),F=P.Provider,I=()=>{let e=(0,x.useContext)(P);if(!e)throw Error(`useOasConfig must be used within a OasConfigProvider`);return e.config},L=e=>({path:e.routePath,async lazy(){let{OasProvider:t}=await f(async()=>{let{OasProvider:e}=await import(`./OasProvider-Cj3yGkiL.js`);return{OasProvider:e}},__vite__mapDeps([5,1,6,7,8,9,10]),import.meta.url);return{element:(0,S.jsx)(t,{basePath:e.basePath,version:e.version,client:e.client,config:e.config})}},children:e.routes}),R=({path:e,tag:t,untagged:n})=>({path:e,async lazy(){let{OperationList:e}=await f(async()=>{let{OperationList:e}=await import(`./OperationList-DuEKwlEq.js`);return{OperationList:e}},__vite__mapDeps([11,1,8,6,9,10,12,7,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,4,71,72,73,74,75,76,2,3,77,78,79,80]),import.meta.url);return{element:(0,S.jsx)(e,{tag:t,untagged:n})}}}),z=({render:e,path:t})=>{let{type:n,input:r}=I(),{tag:i}=o(),c=l(),u=E(J,{type:n,input:r}),{data:{schema:d}}=s(u),f=d.tags.at(0);return!i&&f?.slug?(0,S.jsx)(m,{to:{pathname:a(t,{tag:f.slug}),search:c.search}}):i&&d.tags.some(e=>e.slug===i)?e(i):null},B=({path:e})=>({path:e,async lazy(){let{OperationList:t}=await f(async()=>{let{OperationList:e}=await import(`./OperationList-DuEKwlEq.js`);return{OperationList:e}},__vite__mapDeps([11,1,8,6,9,10,12,7,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,4,71,72,73,74,75,76,2,3,77,78,79,80]),import.meta.url);return{element:(0,S.jsx)(z,{path:e,render:e=>(0,S.jsx)(t,{tag:e})})}}}),V=({basePath:e,hasUntaggedOperations:t=!0})=>[...t?[R({path:c(e,Y),untagged:!0})]:[],{path:c(e,`~schemas`),lazy:async()=>{let{SchemaList:e}=await f(async()=>{let{SchemaList:e}=await import(`./SchemaList-Chb-U99p.js`);return{SchemaList:e}},__vite__mapDeps([81,8,1,6,9,10,12,32,30,31,14,15,27,53,47,13,16,37,36,38,82,83,25,7,72,54,33,34,84,44,50,85,4,76,24,26,28,29,35,39,40,41,2,74,63,71,75,17,18,19,20,21,22,23,3]),import.meta.url);return{element:(0,S.jsx)(e,{})}}}],H=({versionPath:e,tagPages:t,hasUntaggedOperations:n=!0,showInfoPage:i})=>{let a=t.at(0)??(n?`~endpoints`:void 0),o=a?c(e,a):void 0;return[i===!1?o?{index:!0,loader:()=>r(o)}:R({path:e}):{index:!0,path:e,lazy:async()=>{let{SchemaInfo:e}=await f(async()=>{let{SchemaInfo:e}=await import(`./SchemaInfo-CwRKr8Wg.js`);return{SchemaInfo:e}},__vite__mapDeps([86,8,1,6,9,10,12,27,71,31,14,15,59,60,62,25,7,72,30,17,18,19,20,21,22,13,16,23,87,24,26,28,29,32,33,34,35,36,37,38,39,40,41,65,75,45,2,80]),import.meta.url);return{element:(0,S.jsx)(e,{showInfoPage:i,redirectTo:o})}}},...t.map(t=>R({path:c(e,t),tag:t})),...V({basePath:e,hasUntaggedOperations:n})]},U=e=>e.type===`raw`||!Array.isArray(e.input)?{versions:[],versionMap:{}}:{versions:e.input.map(e=>e.path),versionMap:Object.fromEntries(e.input.map(e=>[e.path,{label:e.label??e.path,downloadUrl:e.downloadUrl,tagPages:e.tagPages}]))},W=(e,t)=>!t||e.tagPages&&!e.tagPages.includes(t)?e.path:c(e.path,t),G=({basePath:e,config:t,client:n})=>{if(t.documentType===`mcp-catalog`)return[L({basePath:e,routePath:e,routes:[{index:!0,async lazy(){let{McpCatalog:e}=await f(async()=>{let{McpCatalog:e}=await import(`./McpCatalog-Tx-p98T_.js`);return{McpCatalog:e}},__vite__mapDeps([88,1,8,6,9,10,12,44,27,15,50,25,7,17,18,19,20,21,22,13,14,16,23,24,26,28,29,30,31,32,33,34,35,36,37,38,39,40,41,57,58,71,65,48,49,85,89,77,78,60,55,76,69,70,4]),import.meta.url);return{element:(0,S.jsx)(e,{})}}}],client:n,config:t})];let r=t.tagPages,{versions:i}=U(t),a=Array.isArray(t.input)?t.input:void 0;return(i.length>1?[void 0,...i]:[void 0]).map(i=>{let o=c(e,i),s=i?a?.find(e=>e.path===i):a?.[0],l=s?.hasUntaggedOperations??!0,u=s?.tagPages??r;return L({basePath:e,version:i,routePath:o,routes:u?H({versionPath:o,tagPages:u,hasUntaggedOperations:l,showInfoPage:t.options?.showInfoPage}):[B({path:`${o}/:tag?`}),...V({basePath:o,hasUntaggedOperations:l})],client:n,config:t})})},K=(e,t)=>e===!0||e!==!1&&t,q=(0,x.lazy)(()=>f(()=>import(`./PlaygroundDialog-CFmZJJkd.js`).then(e=>({default:e.PlaygroundDialog})),__vite__mapDeps([90,46,1,32,6,30,10,31,14,15,27,47,8,9,13,16,48,49,33,50,51,52,26,53,29,28,34,35,54,55,56,57,58,39,59,60,61,62,17,18,19,20,21,22,23,44,38,40,63,45,64,65,66,67,68,69,70,4]),import.meta.url)),J=A(`
  query GetNavigationOperations($input: JSON!, $type: SchemaType!) {
    schema(input: $input, type: $type) {
      extensions
      description
      tags {
        slug
        name
        extensions
        operations {
          summary
          slug
          method
          operationId
          path
          isMcpServer
        }
      }
      components {
        schemas {
          __typename
        }
      }
    }
  }
`),Y=`~endpoints`,X=e=>{let t=c(e.path),n=new b(e);return{getHead:()=>{if(e.type===`url`&&!e.skipPreload)return(Array.isArray(e.input)?e.input.map(e=>e.input):[e.input]).map(e=>(0,S.jsx)(`link`,{href:e,rel:`preload`,as:`fetch`,crossOrigin:`anonymous`},e));if(e.server)return(0,S.jsx)(`link`,{rel:`preconnect`,href:e.server})},getMdxComponents:()=>({OpenPlaygroundButton:({server:e,method:t=`get`,url:n=`/`,children:r,...i})=>{if(!e)throw Error(`Server is required`);return(0,S.jsx)(x.Suspense,{children:(0,S.jsx)(q,{url:n,method:t,server:e,...i,children:(0,S.jsx)(u,{className:`gap-2 items-center`,variant:`outline`,children:r??(0,S.jsxs)(S.Fragment,{children:[`Open in Playground`,(0,S.jsx)(g,{size:16,"aria-hidden":`true`})]})})})})}}),getNavigation:async(r,a)=>{if(e.documentType===`mcp-catalog`||!i({path:t,end:!1},r))return[];try{let{versions:o}=U(e),s=o.find(e=>i({path:c(t,e),end:!1},r)),l=s??o.at(0),{type:u}=e,d=Array.isArray(e.input)?e.input.find(e=>e.path===l)?.input??e.input[0]?.input:e.input,f=T(n,J,{type:u,input:d}),p=await a.queryClient.ensureQueryData(f),m=j({tagCategories:new Map(p.schema.tags.filter(e=>e.name&&e.operations.length>0).map(n=>{if(!n.name)throw Error(`Tag ${n.slug} has no name`);let r=c(t,s,n.slug),i=n.extensions?.[`x-zudoku-collapsed`]??!e.options?.expandAllTags,a=n.extensions?.[`x-zudoku-collapsible`]??!0;return[n.name,N({label:n.extensions?.[`x-displayName`]??n.name,path:r,operations:n.operations,collapsed:i,collapsible:a})]})),tagGroups:p.schema.extensions?.[`x-tagGroups`]??[],expandAllTags:e.options?.expandAllTags});K(e.options?.showInfoPage,!!p.schema.description)&&m.unshift({type:`link`,to:c(t,s),label:`Information`});let h=p.schema.tags.find(e=>!e.name)?.operations;return h&&h.length>0&&m.push(N({label:m.length===0?`Endpoints`:`Other endpoints`,path:c(t,s,Y),operations:h,collapsed:!e.options?.expandAllTags})),p.schema.components?.schemas?.length&&m.push({type:`link`,label:`Schemas`,to:c(t,s,`~schemas`)}),m}catch{return[]}},getRoutes:()=>G({basePath:t,config:e,client:n})}};export{U as a,A as c,W as i,E as l,X as n,F as o,K as r,I as s,Y as t,w as u};
//# sourceMappingURL=openapi-BPwZCJkS.js.map