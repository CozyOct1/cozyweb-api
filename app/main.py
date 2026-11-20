from __future__ import annotations

import json
from collections import defaultdict, deque
from datetime import UTC, datetime
from pathlib import Path
from time import monotonic, time
from typing import Any, Literal
from uuid import uuid4

from fastapi import FastAPI, HTTPException, Query, Request
from pydantic import BaseModel, Field, HttpUrl
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import FileResponse, JSONResponse, Response

API_VERSION = "2.1.0"
STARTED_AT = datetime.now(UTC)
STARTED_MONOTONIC = monotonic()
APP_DIR = Path(__file__).parent
ASSET_DIR = APP_DIR / "assets"
PORTAL_DIR = APP_DIR / "portal"
DATA_DIR = Path("/srv/data")
SNAPSHOT_FILE = DATA_DIR / "snapshot.json"
HISTORY_FILE = DATA_DIR / "history.jsonl"
MAX_SNAPSHOT_AGE_SECONDS = 180


class HealthResponse(BaseModel):
    status: Literal["ok", "degraded"]
    snapshot: Literal["fresh", "stale", "unavailable"]
    version: str


class Service(BaseModel):
    slug: str
    name: str
    url: HttpUrl
    access: Literal["public", "authenticated"]
    purpose: str
    container: str | None = None


class ServiceStatus(Service):
    state: str | None = None
    health: str | None = None
    available: bool | None = None


class Project(BaseModel):
    slug: str
    name: str
    status: Literal["done", "active", "planned", "deferred"]
    summary: str


class ProjectStats(BaseModel):
    total: int
    done: int
    active: int


class BackupStatus(BaseModel):
    encrypted: bool
    scheduled: bool
    last_success_at: str | None = None
    volume: str | None = None


class MonitoringStatus(BaseModel):
    enabled: bool
    email_alerts: bool


class PlatformStatusResponse(BaseModel):
    status: Literal["ok", "degraded"]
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
    schema_version: int


class ApiMeta(BaseModel):
    name: str
    version: str
    mode: Literal["read-only"]
    documentation: HttpUrl
    openapi: HttpUrl
    snapshot_max_age_seconds: int
    generated_at: datetime


class OverviewResponse(BaseModel):
    status: Literal["ok", "degraded"]
    platform: str
    services: dict[str, int]
    latest_backup_at: str | None
    backup_timer_active: bool | None
    snapshot_generated_at: str | None
    snapshot_age_seconds: int | None
    generated_at: datetime


SERVICES = (
    Service(slug="omni-tools", name="Omni Tools", url="https://tools.cozyweb.cloud/", access="public", purpose="图片裁剪、格式转换及其他浏览器工具"),
    Service(slug="blog", name="CozyWeb 博客", url="https://cozyweb.cloud", access="public", purpose="个人博客与建设日记", container="typecho"),
    Service(slug="homepage", name="Homepage", url="https://home.cozyweb.cloud", access="authenticated", purpose="统一服务导航", container="homepage"),
    Service(slug="uptime-kuma", name="Uptime Kuma", url="https://status.cozyweb.cloud", access="authenticated", purpose="可用性监控与邮件告警", container="uptime-kuma"),
    Service(slug="dozzle", name="Dozzle", url="https://logs.cozyweb.cloud", access="authenticated", purpose="容器日志查看", container="dozzle"),
    Service(slug="files", name="FileBrowser Quantum", url="https://files.cozyweb.cloud", access="authenticated", purpose="私人文件管理", container="filebrowser"),
    Service(slug="gitea", name="Gitea", url="https://git.cozyweb.cloud", access="authenticated", purpose="私人代码仓库", container="gitea"),
    Service(slug="miniflux", name="Miniflux", url="https://rss.cozyweb.cloud", access="authenticated", purpose="RSS 阅读中心", container="miniflux"),
    Service(slug="glances", name="Glances", url="https://home.cozyweb.cloud/glances/", access="authenticated", purpose="宿主机资源监控"),
    Service(slug="api", name="CozyWeb API", url="https://api.cozyweb.cloud", access="public", purpose="Homelab 只读运维与服务数据 API", container="fastapi"),
)

PROJECTS = (
    Project(slug="infrastructure", name="基础设施", status="done", summary="Ubuntu、Docker、Caddy、HTTPS 与运维文档"),
    Project(slug="encrypted-backup", name="异地加密备份", status="done", summary="age 加密、GitHub 分卷、partial clone 校验与 systemd timer"),
    Project(slug="blog", name="个人博客", status="active", summary="Typecho、Printer 主题与服务器建设日记"),
    Project(slug="files", name="私人文件服务", status="done", summary="FileBrowser Quantum 与重要文件加密备份区"),
    Project(slug="git", name="私人代码平台", status="done", summary="Gitea、SQLite 与服务器级 SSH Key"),
    Project(slug="monitoring", name="运维监控", status="active", summary="Uptime Kuma、Dozzle、Glances 与 Foxmail 告警"),
    Project(slug="rss", name="信息阅读", status="done", summary="Miniflux 与 PostgreSQL"),
    Project(slug="api", name="个人开发平台", status="active", summary="FastAPI、Zudoku 与只读主机状态采集"),
)


def load_snapshot(required: bool = True) -> dict[str, Any] | None:
    try:
        return json.loads(SNAPSHOT_FILE.read_text())
    except (OSError, json.JSONDecodeError):
        if required:
            raise HTTPException(status_code=503, detail={"code": "snapshot_unavailable", "message": "Host snapshot is unavailable"})
        return None


def snapshot_age(snapshot: dict[str, Any]) -> int:
    generated = datetime.fromisoformat(snapshot["generated_at"])
    return max(0, int((datetime.now(UTC) - generated).total_seconds()))


def service_statuses(snapshot: dict[str, Any] | None) -> list[ServiceStatus]:
    containers = {item["name"]: item for item in snapshot.get("containers", [])} if snapshot else {}
    results = []
    for service in SERVICES:
        container = containers.get(service.container) if service.container else None
        available = None if not container else container.get("state") == "running" and container.get("health") != "unhealthy"
        results.append(ServiceStatus(**service.model_dump(), state=container.get("state") if container else None, health=container.get("health") if container else None, available=available))
    return results


class ApiMiddleware(BaseHTTPMiddleware):
    buckets: dict[str, deque[float]] = defaultdict(deque)

    async def dispatch(self, request: Request, call_next):
        request_id = request.headers.get("x-request-id", str(uuid4()))[:64]
        client = request.headers.get("x-forwarded-for", request.client.host if request.client else "unknown").split(",")[0].strip()
        now = time()
        bucket = self.buckets[client]
        while bucket and bucket[0] < now - 60:
            bucket.popleft()
        if len(bucket) >= 120:
            return JSONResponse(status_code=429, content={"detail": {"code": "rate_limited", "message": "Request limit exceeded"}}, headers={"Retry-After": "60", "X-Request-ID": request_id})
        bucket.append(now)
        response = await call_next(request)
        response.headers["X-Request-ID"] = request_id
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["Referrer-Policy"] = "no-referrer"
        if request.url.path.startswith(("/api/", "/health", "/openapi.json")):
            response.headers["Cache-Control"] = "no-store"
        return response


app = FastAPI(
    title="CozyWeb Homelab API",
    summary="CozyWeb 的只读服务器与服务 API",
    description="提供主机资源、容器状态、服务目录、备份、自动化与历史指标。API 不具备命令执行、Docker 控制、文件写入或数据库管理能力。",
    version=API_VERSION,
    contact={"name": "cozy"},
    license_info={"name": "Private Homelab API"},
    servers=[{"url": "https://api.cozyweb.cloud", "description": "CozyWeb Production"}],
    openapi_tags=[
        {"name": "system", "description": "健康、版本和 API 元信息。"},
        {"name": "overview", "description": "低敏感度平台摘要。"},
        {"name": "infrastructure", "description": "受保护的主机、容器与历史指标。"},
        {"name": "services", "description": "服务目录与实时容器状态。"},
        {"name": "backup", "description": "加密备份与 systemd 自动化状态。"},
        {"name": "projects", "description": "CozyWeb 建设阶段。"},
        {"name": "legacy", "description": "兼容 1.x 客户端的旧接口。"},
    ],
    docs_url=None,
    redoc_url=None,
)
app.add_middleware(ApiMiddleware)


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


@app.get("/health", response_model=HealthResponse, tags=["system"], summary="检查 API 和快照健康状态")
def health() -> HealthResponse:
    snapshot = load_snapshot(required=False)
    if not snapshot:
        return HealthResponse(status="degraded", snapshot="unavailable", version=API_VERSION)
    fresh = snapshot_age(snapshot) <= MAX_SNAPSHOT_AGE_SECONDS
    return HealthResponse(status="ok" if fresh else "degraded", snapshot="fresh" if fresh else "stale", version=API_VERSION)


@app.get("/api/v1/meta", response_model=ApiMeta, tags=["system"], summary="读取 API 能力和版本")
def api_meta() -> ApiMeta:
    return ApiMeta(name="CozyWeb Homelab API", version=API_VERSION, mode="read-only", documentation="https://api.cozyweb.cloud/docs/introduction", openapi="https://api.cozyweb.cloud/openapi.json", snapshot_max_age_seconds=MAX_SNAPSHOT_AGE_SECONDS, generated_at=datetime.now(UTC))


@app.get("/api/v1/overview", response_model=OverviewResponse, tags=["overview"], summary="读取平台公开摘要")
def overview() -> OverviewResponse:
    snapshot = load_snapshot(required=False)
    summary = snapshot.get("container_summary", {}) if snapshot else {}
    backup = snapshot.get("backup") if snapshot else None
    timer = snapshot.get("automation", {}).get("backup_timer", {}) if snapshot else {}
    age = snapshot_age(snapshot) if snapshot else None
    return OverviewResponse(status="ok" if snapshot and age <= MAX_SNAPSHOT_AGE_SECONDS and not summary.get("unhealthy") else "degraded", platform="CozyWeb Homelab", services={"published": len(SERVICES), "containers_running": summary.get("running", 0), "containers_unhealthy": summary.get("unhealthy", 0)}, latest_backup_at=backup.get("created_at") if backup else None, backup_timer_active=timer.get("active") if timer else None, snapshot_generated_at=snapshot.get("generated_at") if snapshot else None, snapshot_age_seconds=age, generated_at=datetime.now(UTC))


@app.get("/api/v1/infrastructure/system", tags=["infrastructure"], summary="读取宿主机资源快照")
def infrastructure_system() -> dict[str, Any]:
    snapshot = load_snapshot()
    return {"generated_at": snapshot["generated_at"], "age_seconds": snapshot_age(snapshot), **snapshot["system"]}


@app.get("/api/v1/infrastructure/containers", tags=["infrastructure"], summary="读取容器运行状态")
def infrastructure_containers() -> dict[str, Any]:
    snapshot = load_snapshot()
    return {"generated_at": snapshot["generated_at"], "summary": snapshot["container_summary"], "containers": snapshot["containers"]}


@app.get("/api/v1/infrastructure/history", tags=["infrastructure"], summary="读取最近七天的五分钟资源历史")
def infrastructure_history(limit: int = Query(default=288, ge=1, le=2016)) -> dict[str, Any]:
    try:
        samples = [json.loads(line) for line in HISTORY_FILE.read_text().splitlines()[-limit:]]
    except (OSError, json.JSONDecodeError):
        samples = []
    return {"count": len(samples), "limit": limit, "samples": samples}


@app.get("/api/v1/services", response_model=list[ServiceStatus], tags=["services"], summary="列出服务及实时状态")
def v1_services() -> list[ServiceStatus]:
    return service_statuses(load_snapshot(required=False))


@app.get("/api/v1/services/{slug}", response_model=ServiceStatus, tags=["services"], summary="读取单个服务状态")
def v1_service(slug: str) -> ServiceStatus:
    for item in service_statuses(load_snapshot(required=False)):
        if item.slug == slug:
            return item
    raise HTTPException(status_code=404, detail={"code": "service_not_found", "message": "Unknown service slug"})


@app.get("/api/v1/backups/latest", tags=["backup"], summary="读取最近一次加密备份")
def latest_backup() -> dict[str, Any]:
    snapshot = load_snapshot()
    if not snapshot.get("backup"):
        raise HTTPException(status_code=404, detail={"code": "backup_not_found", "message": "No encrypted backup metadata found"})
    return {"generated_at": snapshot["generated_at"], **snapshot["backup"]}


@app.get("/api/v1/automation", tags=["backup"], summary="读取自动备份 timer 状态")
def automation() -> dict[str, Any]:
    snapshot = load_snapshot()
    return {"generated_at": snapshot["generated_at"], **snapshot["automation"]}


@app.get("/api/v1/projects", response_model=list[Project], tags=["projects"], summary="列出 CozyWeb 建设阶段")
def v1_projects() -> tuple[Project, ...]:
    return PROJECTS


@app.get("/api/status", response_model=PlatformStatusResponse, tags=["legacy"], deprecated=True)
def platform_status() -> PlatformStatusResponse:
    snapshot = load_snapshot(required=False)
    backup = snapshot.get("backup") if snapshot else None
    timer = snapshot.get("automation", {}).get("backup_timer", {}) if snapshot else {}
    degraded = not snapshot or snapshot_age(snapshot) > MAX_SNAPSHOT_AGE_SECONDS
    return PlatformStatusResponse(status="degraded" if degraded else "ok", platform="CozyWeb Homelab", api_version=API_VERSION, started_at=STARTED_AT, uptime_seconds=int(monotonic() - STARTED_MONOTONIC), published_services=len(SERVICES), projects=ProjectStats(total=len(PROJECTS), done=sum(project.status == "done" for project in PROJECTS), active=sum(project.status == "active" for project in PROJECTS)), backup=BackupStatus(encrypted=bool(backup and backup.get("encrypted")), scheduled=bool(timer.get("enabled")), last_success_at=backup.get("created_at") if backup else None, volume=backup.get("volume") if backup else None), monitoring=MonitoringStatus(enabled=True, email_alerts=True), generated_at=datetime.now(UTC))


@app.get("/api/services", response_model=list[Service], tags=["legacy"], deprecated=True)
def services() -> tuple[Service, ...]:
    return SERVICES


@app.get("/api/projects", response_model=list[Project], tags=["legacy"], deprecated=True)
def projects() -> tuple[Project, ...]:
    return PROJECTS


@app.get("/api/version", response_model=VersionResponse, tags=["legacy"], deprecated=True)
def version() -> VersionResponse:
    return VersionResponse(service="CozyWeb API", version=API_VERSION, schema_version=1)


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
