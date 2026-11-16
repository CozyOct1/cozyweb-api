import{n as e}from"./joinUrl-BR8hJ4G7.js";import{t}from"./dist-BUwp88WZ.js";import{a as n}from"./util-CauXilBV.js";import{t as r}from"./Button-CvKkpWMl.js";import{n as i,r as a,t as o}from"./Collapsible-BfeQh5W_.js";import{t as s}from"./Heading-BIbGL12N.js";import{t as c}from"./Toc-CNeotYTh.js";import{n as l,t as u}from"./ApiHeader-ouLDhJW3.js";import{t as d}from"./slugify-bXvLWs_E.js";import{c as f,l as p,s as m}from"./openapi-BPwZCJkS.js";import{t as h}from"./SchemaView-DapnVM8o.js";import{t as g}from"./jsx-runtime-lTuChwRC.js";var _=g(),v=f(`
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
`);function y(){let{input:f,type:g,versions:y,version:b,options:x}=m(),S=p(v,{input:f,type:g}),{data:C}=e(S),w=C.schema.title,T=C.schema.components?.schemas??[],E=Object.entries(y).length>1,D=x?.showVersionSelect===`always`||E&&x?.showVersionSelect!==`hide`;return T.length?(0,_.jsxs)(`div`,{className:`grid grid-cols-(--sidecar-grid-cols) gap-8 justify-between`,"data-pagefind-filter":`section:openapi`,"data-pagefind-meta":`section:openapi`,children:[(0,_.jsx)(l,{name:`category`,children:w}),(0,_.jsxs)(t,{children:[(0,_.jsxs)(`title`,{children:[`Schemas `,D?b:``]}),(0,_.jsx)(`meta`,{name:`description`,content:`List of schemas used by the API.`})]}),(0,_.jsxs)(`div`,{className:`pt-(--padding-content-top) pb-(--padding-content-bottom)`,children:[(0,_.jsx)(u,{title:w,heading:`Schemas`}),(0,_.jsx)(`hr`,{className:`my-8`}),(0,_.jsx)(`div`,{className:`flex flex-col gap-y-5`,children:T.map(e=>(0,_.jsxs)(o,{className:`group`,defaultOpen:!0,children:[(0,_.jsxs)(s,{registerNavigationAnchor:!0,level:2,className:`flex items-center gap-1 justify-between w-fit`,id:d(e.name),children:[e.name,` `,(0,_.jsx)(a,{asChild:!0,children:(0,_.jsx)(r,{variant:`ghost`,size:`icon`,className:`size-6`,children:(0,_.jsx)(n,{size:16,className:`group-data-[state=open]:rotate-90 transition cursor-pointer`})})})]}),(0,_.jsx)(i,{className:`mt-4 CollapsibleContent`,children:(0,_.jsx)(h,{schema:e.schema,hideRootRef:!0})})]},e.name))})]}),(0,_.jsx)(c,{entries:T.map(e=>({id:d(e.name),text:e.name,depth:1}))})]}):(0,_.jsxs)(`div`,{children:[(0,_.jsxs)(t,{children:[(0,_.jsxs)(`title`,{children:[`Schemas `,D?b:``]}),(0,_.jsx)(`meta`,{name:`description`,content:`List of schemas used by the API.`})]}),`No schemas found`]})}export{y as SchemaList};
//# sourceMappingURL=SchemaList-Chb-U99p.js.map