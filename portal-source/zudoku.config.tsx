import type { ZudokuConfig } from "zudoku";
import "./styles.css";

const config: ZudokuConfig = {
  site: {
    title: "CozyWeb API",
    logo: {
      src: { light: "/cozyweb-api.svg", dark: "/cozyweb-api.svg" },
      alt: "CozyWeb API",
      width: "40px",
      height: "40px",
      href: "/docs/introduction",
    },
    showPoweredBy: false,
    footer: {
      copyright: "CozyWeb API · 由 FastAPI 与 Zudoku 驱动",
      position: "center",
    },
  },
  metadata: {
    title: "CozyWeb API 开发者门户",
    description: "CozyWeb Homelab 的完整只读运维与服务 API。",
    favicon: "/cozyweb-api.svg",
    applicationName: "CozyWeb API",
    creator: "cozy",
    keywords: ["CozyWeb", "FastAPI", "OpenAPI", "Homelab", "API"],
    robots: "noindex, nofollow, noarchive",
  },
  header: {
    navigation: [
      { label: "快速开始", to: "/docs/getting-started" },
      { label: "资源趋势", to: "/docs/trends" },
      { label: "API Reference", to: "/docs/reference" },
      { label: "健康检查", to: "/health", target: "_blank" },
    ],
    themeSwitcher: { enabled: true },
  },
  navigation: [
    {
      type: "category",
      label: "CozyWeb API",
      items: [
        { type: "link", label: "概览", icon: "house", to: "/docs/introduction" },
        { type: "link", label: "快速开始", icon: "rocket", to: "/docs/getting-started" },
        { type: "link", label: "七天资源趋势", icon: "chart-no-axes-combined", to: "/docs/trends" },
        { type: "link", label: "访问与安全", icon: "shield-check", to: "/docs/security" },
        { type: "link", label: "响应与错误", icon: "triangle-alert", to: "/docs/errors" },
        { type: "link", label: "版本记录", icon: "history", to: "/docs/changelog" },
      ],
    },
    {
      type: "category",
      label: "API",
      items: [
        { type: "link", label: "API Reference", icon: "braces", to: "/docs/reference" },
        { type: "link", label: "OpenAPI JSON", icon: "file-json", to: "/openapi.json" },
      ],
    },
  ],
  redirects: [
    { from: "/", to: "/docs/introduction" },
    { from: "/docs", to: "/docs/introduction" },
    { from: "/redoc", to: "/docs/reference" },
  ],
  apis: [
    {
      type: "file",
      input: "./apis/cozyweb-openapi.json",
      path: "/docs/reference",
      server: "https://api.cozyweb.cloud",
      options: {
        examplesLanguage: "shell",
        supportedLanguages: [
          { value: "shell", label: "cURL" },
          { value: "javascript", label: "JavaScript" },
          { value: "python", label: "Python" },
        ],
        expandAllTags: true,
        showInfoPage: true,
        showVersionSelect: "hide",
        schemaDownload: { enabled: true, fileName: "cozyweb-openapi" },
      },
    },
  ],
  search: { type: "pagefind" },
  docs: {
    publishMarkdown: true,
    defaultOptions: { toc: true, copyPage: true, showLastModified: false },
    llms: {
      llmsTxt: true,
      llmsTxtFull: true,
      title: "CozyWeb API",
      description: "CozyWeb Homelab 的完整只读运维与服务 API。",
    },
  },
  theme: {
    light: { primary: "158 45% 27%", primaryForeground: "0 0% 100%", ring: "158 45% 27%", radius: "0.65rem" },
    dark: { primary: "153 46% 58%", primaryForeground: "158 54% 12%", ring: "153 46% 58%", radius: "0.65rem" },
  },
};

export default config;
