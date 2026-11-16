from datetime import UTC, datetime
from pathlib import Path
from time import monotonic
from typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel, Field, HttpUrl
from starlette.responses import FileResponse, Response


API_VERSION = "1.3.0"
STARTED_AT = datetime.now(UTC)
STARTED_MONOTONIC = monotonic()
APP_DIR = Path(__file__).parent
ASSET_DIR = APP_DIR / "assets"
PORTAL_DIR = APP_DIR / "portal"


class HealthResponse(BaseModel):
    status: Literal["ok"] = Field(description="API 健康状态")


class Service(BaseModel):
    name: str = Field(description="服务名称")
    url: HttpUrl = Field(description="服务的 HTTPS 入口")
    access: Literal["public", "authenticated"] = Field(description="访问级别")
    purpose: str = Field(description="服务用途")


class Project(BaseModel):
    name: str = Field(description="建设阶段")
    status: Literal["done", "active"] = Field(description="当前状态")
    summary: str = Field(description="阶段摘要")


class ProjectStats(BaseModel):
    total: int
    done: int
    active: int


class BackupStatus(BaseModel):
    encrypted: bool
    scheduled: bool


class MonitoringStatus(BaseModel):
    enabled: bool
    email_alerts: bool


class PlatformStatusResponse(BaseModel):
    status: Literal["ok"]
    platform: str
    api_version: str
    started_at: datetime
    uptime_seconds: int
    published_services: int
    projects: ProjectStats
    backup: BackupStatus
    monitoring: MonitoringStatus
    generated_at: datetime


class VersionResponse(BaseModel):
    service: str
    version: str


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
    Project(name="个人开发平台", status="active", summary="FastAPI 与 Zudoku 开发者门户"),
)


app = FastAPI(
    title="CozyWeb API",
    summary="CozyWeb Homelab 的轻量只读 API",
    description=(
        "读取 CozyWeb 平台状态、服务目录和建设信息。"
        "全部业务接口为只读 JSON API，不提供主机、容器或数据库控制能力。"
    ),
    version=API_VERSION,
    contact={"name": "cozy"},
    license_info={"name": "Private Homelab API"},
    servers=[{"url": "https://api.cozyweb.cloud", "description": "CozyWeb Production"}],
    openapi_tags=[
        {"name": "system", "description": "健康检查与运行时信息。"},
        {"name": "status", "description": "API 与平台状态。"},
        {"name": "catalog", "description": "CozyWeb 服务与建设数据。"},
    ],
    docs_url=None,
    redoc_url=None,
)


def icon_response(filename: str, media_type: str) -> FileResponse:
    return FileResponse(ASSET_DIR / filename, media_type=media_type, headers={"Cache-Control": "public, max-age=604800"})


@app.get("/favicon.svg", include_in_schema=False)
def favicon_svg() -> FileResponse:
    return icon_response("cozyweb-api-icon.svg", "image/svg+xml")


@app.get("/favicon.ico", include_in_schema=False)
def favicon_ico() -> FileResponse:
    return icon_response("favicon.ico", "image/vnd.microsoft.icon")


@app.get("/apple-touch-icon.png", include_in_schema=False)
def apple_touch_icon() -> FileResponse:
    return icon_response("apple-touch-icon.png", "image/png")


@app.get("/health", response_model=HealthResponse, tags=["system"], summary="检查 API 健康状态")
def health() -> HealthResponse:
    return HealthResponse(status="ok")


@app.get("/api/status", response_model=PlatformStatusResponse, tags=["status"], summary="读取平台状态")
def platform_status() -> PlatformStatusResponse:
    return PlatformStatusResponse(
        status="ok",
        platform="CozyWeb Homelab",
        api_version=API_VERSION,
        started_at=STARTED_AT,
        uptime_seconds=int(monotonic() - STARTED_MONOTONIC),
        published_services=len(SERVICES),
        projects=ProjectStats(
            total=len(PROJECTS),
            done=sum(project.status == "done" for project in PROJECTS),
            active=sum(project.status == "active" for project in PROJECTS),
        ),
        backup=BackupStatus(encrypted=True, scheduled=True),
        monitoring=MonitoringStatus(enabled=True, email_alerts=True),
        generated_at=datetime.now(UTC),
    )


@app.get("/api/services", response_model=list[Service], tags=["catalog"], summary="列出 CozyWeb 服务")
def services() -> tuple[Service, ...]:
    return SERVICES


@app.get("/api/projects", response_model=list[Project], tags=["catalog"], summary="列出 CozyWeb 建设数据")
def projects() -> tuple[Project, ...]:
    return PROJECTS


@app.get("/api/version", response_model=VersionResponse, tags=["status"], summary="读取 API 版本")
def version() -> VersionResponse:
    return VersionResponse(service="CozyWeb API", version=API_VERSION)


def portal_file(path: str) -> tuple[Path, int]:
    portal_root = PORTAL_DIR.resolve()
    requested = (PORTAL_DIR / path).resolve()
    if not requested.is_relative_to(portal_root):
        return PORTAL_DIR / "404.html", 404
    candidates = [requested]
    if not requested.suffix:
        candidates.extend([requested.with_suffix(".html"), requested / "index.html"])
    for candidate in candidates:
        if candidate.is_file() and candidate.is_relative_to(portal_root):
            return candidate, 200
    return PORTAL_DIR / "404.html", 404


@app.get("/{path:path}", include_in_schema=False)
def developer_portal(path: str) -> Response:
    file_path, status_code = portal_file(path or "index.html")
    cache_control = "public, max-age=31536000, immutable" if path.startswith("assets/") else "no-cache"
    return FileResponse(file_path, status_code=status_code, headers={"Cache-Control": cache_control})
