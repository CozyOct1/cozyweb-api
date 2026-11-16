from datetime import UTC, datetime
from html import escape
from pathlib import Path
from time import monotonic
from typing import Literal

from fastapi import FastAPI
from fastapi.openapi.docs import get_redoc_html, get_swagger_ui_html
from pydantic import BaseModel, HttpUrl
from starlette.responses import FileResponse, HTMLResponse


API_VERSION = "1.2.1"
STARTED_AT = datetime.now(UTC)
STARTED_MONOTONIC = monotonic()
ASSET_DIR = Path(__file__).parent / "assets"


class Service(BaseModel):
    name: str
    url: HttpUrl
    access: Literal["public", "authenticated"]
    purpose: str


class Project(BaseModel):
    name: str
    status: Literal["done", "active"]
    summary: str


SERVICES = (
    Service(name="CozyWeb 博客", url="https://cozyweb.cloud", access="public", purpose="个人博客与建设日记"),
    Service(name="Homepage", url="https://home.cozyweb.cloud", access="authenticated", purpose="统一服务导航"),
    Service(name="Uptime Kuma", url="https://status.cozyweb.cloud", access="authenticated", purpose="可用性监控与邮件告警"),
    Service(name="Dozzle", url="https://logs.cozyweb.cloud", access="authenticated", purpose="容器日志查看"),
    Service(name="FileBrowser Quantum", url="https://files.cozyweb.cloud", access="authenticated", purpose="私人文件管理"),
    Service(name="Gitea", url="https://git.cozyweb.cloud", access="authenticated", purpose="私人代码仓库"),
    Service(name="Miniflux", url="https://rss.cozyweb.cloud", access="authenticated", purpose="RSS 阅读中心"),
    Service(name="Glances", url="https://home.cozyweb.cloud/glances/", access="authenticated", purpose="宿主机资源监控"),
    Service(name="CozyWeb API", url="https://api.cozyweb.cloud", access="public", purpose="只读状态与项目信息 API"),
)


PROJECTS = (
    Project(name="基础设施", status="done", summary="Ubuntu、Docker、Caddy、HTTPS 与运维文档"),
    Project(name="异地加密备份", status="done", summary="age 加密、GitHub 分卷、partial clone 校验与 systemd timer"),
    Project(name="个人博客", status="active", summary="Typecho、Printer 主题与服务器建设日记"),
    Project(name="私人文件服务", status="done", summary="FileBrowser Quantum"),
    Project(name="私人代码平台", status="done", summary="Gitea 与 SQLite"),
    Project(name="运维监控", status="active", summary="Uptime Kuma、Dozzle、Glances 与 Foxmail 告警"),
    Project(name="信息阅读", status="done", summary="Miniflux 与 PostgreSQL"),
    Project(name="个人开发平台", status="active", summary="FastAPI 只读状态接口"),
)


app = FastAPI(
    title="CozyWeb FastAPI",
    description="CozyWeb 的轻量、只读状态与项目信息 API。",
    version=API_VERSION,
    contact={"name": "cozy"},
    license_info={"name": "Private Homelab API"},
    docs_url=None,
    redoc_url=None,
)


def icon_response(filename: str, media_type: str) -> FileResponse:
    return FileResponse(
        ASSET_DIR / filename,
        media_type=media_type,
        headers={"Cache-Control": "public, max-age=604800"},
    )


@app.get("/favicon.svg", include_in_schema=False)
def favicon_svg() -> FileResponse:
    return icon_response("cozyweb-api-icon.svg", "image/svg+xml")


@app.get("/favicon.ico", include_in_schema=False)
def favicon_ico() -> FileResponse:
    return icon_response("favicon.ico", "image/vnd.microsoft.icon")


@app.get("/apple-touch-icon.png", include_in_schema=False)
def apple_touch_icon() -> FileResponse:
    return icon_response("apple-touch-icon.png", "image/png")


@app.get("/docs", include_in_schema=False)
def swagger_docs() -> HTMLResponse:
    return get_swagger_ui_html(
        openapi_url=app.openapi_url,
        title=f"{app.title} · Swagger UI",
        swagger_favicon_url="/favicon.ico",
    )


@app.get("/redoc", include_in_schema=False)
def redoc_docs() -> HTMLResponse:
    return get_redoc_html(
        openapi_url=app.openapi_url,
        title=f"{app.title} · ReDoc",
        redoc_favicon_url="/favicon.ico",
    )


@app.get("/", response_class=HTMLResponse, include_in_schema=False)
def dashboard() -> HTMLResponse:
    completed = sum(project.status == "done" for project in PROJECTS)
    progress = round(completed / len(PROJECTS) * 100)
    service_cards = "".join(
        f"""
        <a class="service-card" href="{escape(str(service.url))}" target="_blank" rel="noreferrer">
            <span class="service-mark">{escape(service.name[0].upper())}</span>
            <span class="service-copy">
                <strong>{escape(service.name)}</strong>
                <small>{escape(service.purpose)}</small>
            </span>
            <span class="access {service.access}">{'公开' if service.access == 'public' else '登录'}</span>
        </a>
        """
        for service in SERVICES
    )
    project_rows = "".join(
        f"""
        <li>
            <span class="project-state {'done' if project.status == 'done' else 'active'}"></span>
            <span><strong>{escape(project.name)}</strong><small>{escape(project.summary)}</small></span>
            <em>{'已完成' if project.status == 'done' else '持续建设'}</em>
        </li>
        """
        for project in PROJECTS
    )
    page = f"""<!doctype html>
<html lang="zh-CN">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <meta name="description" content="CozyWeb Homelab 状态、服务入口与项目进度">
    <meta name="color-scheme" content="light">
    <meta name="theme-color" content="#173b32">
    <link rel="icon" type="image/svg+xml" href="/favicon.svg">
    <link rel="alternate icon" href="/favicon.ico">
    <link rel="apple-touch-icon" href="/apple-touch-icon.png">
    <title>CozyWeb · 状态中心</title>
    <style>
        :root {{ --ink:#17211d; --muted:#66736d; --line:#dce5df; --paper:#f7f8f4; --card:#fff;
            --green:#176b4d; --green-soft:#e7f2eb; --amber:#9a5d14; --amber-soft:#fff1d8; }}
        * {{ box-sizing:border-box; }}
        body {{ margin:0; color:var(--ink); background:var(--paper); font-family:ui-sans-serif,-apple-system,
            BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif; line-height:1.5; }}
        body::before {{ content:""; position:fixed; inset:0 0 auto; height:5px;
            background:linear-gradient(90deg,#176b4d,#6b9f7b 55%,#d7a349); }}
        .shell {{ width:min(1120px,calc(100% - 40px)); margin:0 auto; padding:72px 0 56px; }}
        header {{ display:flex; align-items:flex-end; justify-content:space-between; gap:32px; margin-bottom:34px; }}
        .brand-line {{ display:flex; align-items:center; gap:11px; margin-bottom:12px; }}
        .brand-icon {{ width:36px; height:36px; border-radius:50%; box-shadow:0 5px 16px rgba(23,59,50,.18); }}
        .eyebrow {{ margin:0 0 10px; color:var(--green); font-size:12px; font-weight:800; letter-spacing:.16em; }}
        .brand-line .eyebrow {{ margin:0; }}
        h1 {{ margin:0; max-width:700px; font-family:Georgia,"Songti SC",serif; font-size:clamp(40px,6vw,72px);
            font-weight:500; letter-spacing:-.045em; line-height:1.02; }}
        .lede {{ margin:18px 0 0; max-width:620px; color:var(--muted); font-size:17px; }}
        .health {{ flex:0 0 auto; min-width:180px; padding:18px 20px; border:1px solid var(--line);
            border-radius:18px; background:rgba(255,255,255,.72); box-shadow:0 12px 40px rgba(31,53,43,.06); }}
        .health span {{ display:flex; align-items:center; gap:9px; color:var(--green); font-weight:750; }}
        .health span::before {{ content:""; width:10px; height:10px; border-radius:50%; background:#28a06e;
            box-shadow:0 0 0 5px var(--green-soft); }}
        .health small {{ display:block; margin-top:7px; color:var(--muted); }}
        .metrics {{ display:grid; grid-template-columns:repeat(3,1fr); gap:14px; margin-bottom:28px; }}
        .metric {{ padding:20px 22px; border:1px solid var(--line); border-radius:18px; background:var(--card); }}
        .metric b {{ display:block; font-family:Georgia,serif; font-size:30px; font-weight:500; }}
        .metric span {{ color:var(--muted); font-size:13px; }}
        .layout {{ display:grid; grid-template-columns:minmax(0,1.25fr) minmax(320px,.75fr); gap:22px; }}
        section {{ border:1px solid var(--line); border-radius:22px; background:var(--card); overflow:hidden; }}
        .section-head {{ display:flex; align-items:center; justify-content:space-between; gap:16px; padding:22px 24px;
            border-bottom:1px solid var(--line); }}
        h2 {{ margin:0; font-size:17px; }}
        .section-head a {{ color:var(--green); font-size:13px; font-weight:700; text-decoration:none; }}
        .services {{ display:grid; grid-template-columns:1fr 1fr; }}
        .service-card {{ display:flex; align-items:center; gap:12px; min-width:0; padding:17px 18px; color:inherit;
            text-decoration:none; border-bottom:1px solid var(--line); transition:background .18s,transform .18s; }}
        .service-card:nth-child(odd) {{ border-right:1px solid var(--line); }}
        .service-card:hover {{ background:#f5f9f6; }}
        .service-mark {{ display:grid; place-items:center; flex:0 0 38px; height:38px; border-radius:12px;
            color:#fff; background:var(--green); font-family:Georgia,serif; font-size:17px; }}
        .service-copy {{ min-width:0; flex:1; }}
        .service-copy strong,.service-copy small {{ display:block; overflow:hidden; text-overflow:ellipsis; white-space:nowrap; }}
        .service-copy strong {{ font-size:14px; }} .service-copy small {{ color:var(--muted); font-size:12px; margin-top:2px; }}
        .access {{ flex:0 0 auto; padding:3px 7px; border-radius:99px; font-size:10px; font-weight:800; }}
        .access.public {{ color:var(--green); background:var(--green-soft); }}
        .access.authenticated {{ color:var(--amber); background:var(--amber-soft); }}
        .progress {{ padding:24px; }}
        .progress-line {{ height:8px; overflow:hidden; border-radius:99px; background:#e9eeea; }}
        .progress-line i {{ display:block; width:{progress}%; height:100%; border-radius:inherit; background:var(--green); }}
        .progress-label {{ display:flex; justify-content:space-between; margin:9px 0 20px; color:var(--muted); font-size:12px; }}
        ul {{ margin:0; padding:0; list-style:none; }}
        li {{ display:grid; grid-template-columns:10px 1fr auto; align-items:start; gap:11px; padding:12px 0;
            border-top:1px solid var(--line); }}
        li:first-child {{ border-top:0; }} .project-state {{ width:8px; height:8px; margin-top:7px; border-radius:50%; }}
        .project-state.done {{ background:var(--green); }} .project-state.active {{ background:#d38b2b; }}
        li strong,li small {{ display:block; }} li strong {{ font-size:13px; }} li small {{ color:var(--muted); font-size:11px; }}
        li em {{ color:var(--muted); font-size:10px; font-style:normal; white-space:nowrap; }}
        footer {{ display:flex; justify-content:space-between; gap:20px; margin-top:24px; color:var(--muted); font-size:12px; }}
        footer a {{ color:inherit; }}
        @media (max-width:820px) {{ header {{ align-items:flex-start; flex-direction:column; }} .health {{ width:100%; }}
            .layout {{ grid-template-columns:1fr; }} }}
        @media (max-width:580px) {{ .shell {{ width:min(100% - 24px,1120px); padding-top:50px; }}
            h1 {{ font-size:43px; }} .metrics {{ grid-template-columns:1fr; }} .metric {{ display:flex; align-items:baseline;
            justify-content:space-between; }} .services {{ grid-template-columns:1fr; }} .service-card:nth-child(odd) {{ border-right:0; }}
            footer {{ flex-direction:column; }} }}
    </style>
</head>
<body>
    <main class="shell">
        <header>
            <div><div class="brand-line"><img class="brand-icon" src="/favicon.svg" alt="CozyWeb API">
                <p class="eyebrow">COZYWEB HOMELAB</p></div><h1>自己的小型<br>互联网基础设施</h1>
                <p class="lede">这里汇总 CozyWeb 的服务入口、建设进度与开放 API。系统保持轻量、可恢复，并由自己掌控。</p></div>
            <div class="health"><span>API 运行正常</span><small>版本 {API_VERSION} · 只读公开信息</small></div>
        </header>
        <div class="metrics">
            <div class="metric"><b>{len(SERVICES)}</b><span>已发布服务</span></div>
            <div class="metric"><b>{completed}/{len(PROJECTS)}</b><span>阶段已完成</span></div>
            <div class="metric"><b>{progress}%</b><span>建设进度</span></div>
        </div>
        <div class="layout">
            <section><div class="section-head"><h2>服务入口</h2><a href="/docs">API 文档 →</a></div>
                <div class="services">{service_cards}</div></section>
            <section><div class="section-head"><h2>项目进度</h2><a href="/api/projects">JSON →</a></div>
                <div class="progress"><div class="progress-line"><i></i></div>
                    <div class="progress-label"><span>{completed} 项完成</span><span>{len(PROJECTS) - completed} 项持续建设</span></div>
                    <ul>{project_rows}</ul></div></section>
        </div>
        <footer><span>CozyWeb · 由 Caddy、FastAPI 与开源软件驱动</span>
            <span><a href="/health">健康检查</a> · <a href="/api/status">状态 JSON</a> · <a href="https://cozyweb.cloud">博客</a></span></footer>
    </main>
</body>
</html>"""
    return HTMLResponse(page, headers={"Cache-Control": "no-store"})


@app.get("/health", tags=["system"])
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/status", tags=["status"])
def platform_status() -> dict[str, object]:
    return {
        "status": "ok",
        "platform": "CozyWeb Homelab",
        "api_version": API_VERSION,
        "started_at": STARTED_AT.isoformat(),
        "uptime_seconds": int(monotonic() - STARTED_MONOTONIC),
        "published_services": len(SERVICES),
        "projects": {
            "total": len(PROJECTS),
            "done": sum(project.status == "done" for project in PROJECTS),
            "active": sum(project.status == "active" for project in PROJECTS),
        },
        "backup": {"encrypted": True, "scheduled": True},
        "monitoring": {"enabled": True, "email_alerts": True},
        "generated_at": datetime.now(UTC).isoformat(),
    }


@app.get("/api/services", response_model=list[Service], tags=["catalog"])
def services() -> tuple[Service, ...]:
    return SERVICES


@app.get("/api/projects", response_model=list[Project], tags=["catalog"])
def projects() -> tuple[Project, ...]:
    return PROJECTS


@app.get("/api/version", tags=["status"])
def version() -> dict[str, str]:
    return {"service": "CozyWeb API", "version": API_VERSION}
