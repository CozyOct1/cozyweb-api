import json
import os
import urllib.error
import urllib.request

BASE = os.environ.get("COZYWEB_API_TEST_BASE", "http://127.0.0.1:8000")


def request(path: str):
    return urllib.request.urlopen(f"{BASE}{path}", timeout=8)


def get_json(path: str):
    with request(path) as response:
        assert response.status == 200
        assert response.headers.get_content_type() == "application/json"
        assert response.headers["X-Request-ID"]
        return json.load(response)


with request("/") as response:
    assert response.status == 200
    assert response.headers.get_content_type() == "text/html"

with request("/docs/trends") as response:
    assert response.status == 200
    assert "七天资源趋势" in response.read().decode("utf-8")

health = get_json("/health")
assert health == {"status": "ok", "snapshot": "fresh", "version": "2.1.0"}

meta = get_json("/api/v1/meta")
assert meta["version"] == "2.1.0"
assert meta["mode"] == "read-only"

overview = get_json("/api/v1/overview")
assert overview["platform"] == "CozyWeb Homelab"
assert overview["services"]["published"] == 9

system = get_json("/api/v1/infrastructure/system")
for key in ("cpu_percent", "memory", "swap", "disk", "network", "uptime_seconds"):
    assert key in system

containers = get_json("/api/v1/infrastructure/containers")
assert containers["summary"]["running"] >= 1
assert any(item["name"] == "fastapi" for item in containers["containers"])

history = get_json("/api/v1/infrastructure/history?limit=10")
assert history["limit"] == 10
assert history["count"] <= 10
assert history["count"] >= 1
assert all({"generated_at", "cpu_percent", "memory_available_bytes", "swap_used_bytes", "disk_free_bytes"} <= sample.keys() for sample in history["samples"])
assert [sample["generated_at"] for sample in history["samples"]] == sorted(sample["generated_at"] for sample in history["samples"])

services = get_json("/api/v1/services")
assert len(services) == 9
assert {item["slug"] for item in services} >= {"api", "blog", "gitea"}
assert get_json("/api/v1/services/api")["container"] == "fastapi"

backup = get_json("/api/v1/backups/latest")
assert backup["encrypted"] is True
assert len(backup["sha256"]) == 64

automation = get_json("/api/v1/automation")
assert automation["backup_timer"]["enabled"] is True
assert automation["backup_timer"]["active"] is True

assert len(get_json("/api/v1/projects")) == 8
assert get_json("/api/status")["api_version"] == "2.1.0"
assert len(get_json("/api/services")) == 9
assert get_json("/api/version")["version"] == "2.1.0"

schema = get_json("/openapi.json")
for path in (
    "/health", "/api/v1/meta", "/api/v1/overview",
    "/api/v1/infrastructure/system", "/api/v1/infrastructure/containers",
    "/api/v1/infrastructure/history", "/api/v1/services",
    "/api/v1/backups/latest", "/api/v1/automation",
):
    assert path in schema["paths"]
assert schema["info"]["version"] == "2.1.0"

for invalid in ("/api/v1/services/missing", "/does-not-exist", "/../etc/passwd"):
    try:
        request(invalid)
    except urllib.error.HTTPError as error:
        assert error.code == 404
    else:
        raise AssertionError(f"{invalid} must return 404")

print("CozyWeb API 2.1 interface tests: PASS")
