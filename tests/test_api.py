import json
import urllib.error
import urllib.request


BASE = "http://127.0.0.1:8000"


def get_json(path: str):
    with urllib.request.urlopen(f"{BASE}{path}", timeout=5) as response:
        assert response.status == 200
        assert response.headers.get_content_type() == "application/json"
        return json.load(response)


with urllib.request.urlopen(f"{BASE}/", timeout=5) as response:
    dashboard = response.read().decode()
    assert response.status == 200
    assert response.headers.get_content_type() == "text/html"
    assert "CozyWeb Homelab" in dashboard
    assert "服务入口" in dashboard
    assert "项目进度" in dashboard
    assert "/api/status" in dashboard
    assert 'href="/favicon.svg"' in dashboard
    assert 'src="/favicon.svg"' in dashboard


for icon_path, expected_type in (
    ("/favicon.svg", "image/svg+xml"),
    ("/favicon.ico", "image/vnd.microsoft.icon"),
    ("/apple-touch-icon.png", "image/png"),
):
    with urllib.request.urlopen(f"{BASE}{icon_path}", timeout=5) as response:
        assert response.status == 200
        assert response.headers.get_content_type() == expected_type
        assert response.headers["Cache-Control"] == "public, max-age=604800"
        assert len(response.read()) > 100


for docs_path in ("/docs", "/redoc"):
    with urllib.request.urlopen(f"{BASE}{docs_path}", timeout=5) as response:
        docs = response.read().decode()
        assert response.status == 200
        assert 'href="/favicon.ico"' in docs


health = get_json("/health")
assert health == {"status": "ok"}

status = get_json("/api/status")
assert status["status"] == "ok"
assert status["platform"] == "CozyWeb Homelab"
assert status["api_version"] == "1.2.1"
assert status["published_services"] == 9
assert status["projects"] == {"total": 8, "done": 5, "active": 3}
assert status["backup"] == {"encrypted": True, "scheduled": True}

services = get_json("/api/services")
assert len(services) == 9
assert all(item["url"].startswith("https://") for item in services)
assert {item["access"] for item in services} == {"public", "authenticated"}

projects = get_json("/api/projects")
assert len(projects) == 8
assert {item["status"] for item in projects} == {"done", "active"}

version = get_json("/api/version")
assert version == {"service": "CozyWeb API", "version": "1.2.1"}

schema = get_json("/openapi.json")
for path in ("/health", "/api/status", "/api/services", "/api/projects", "/api/version"):
    assert path in schema["paths"]

try:
    urllib.request.urlopen(f"{BASE}/does-not-exist", timeout=5)
except urllib.error.HTTPError as error:
    assert error.code == 404
else:
    raise AssertionError("unknown route must return 404")

print("FastAPI interface tests: PASS")
