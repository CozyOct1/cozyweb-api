#!/usr/bin/env python3
"""Generate a least-privilege, read-only host snapshot for CozyWeb API."""

from __future__ import annotations

import json
import os
import platform
import shutil
import subprocess
import time
from datetime import UTC, datetime
from pathlib import Path


STATE_DIR = Path("/var/lib/cozyweb-api")
SNAPSHOT = STATE_DIR / "snapshot.json"
HISTORY = STATE_DIR / "history.jsonl"
MAX_HISTORY = 2016  # seven days at five-minute resolution


def utc_now() -> str:
    return datetime.now(UTC).isoformat()


def read_key_values(path: str, separator: str = ":") -> dict[str, str]:
    values: dict[str, str] = {}
    for line in Path(path).read_text(errors="replace").splitlines():
        if separator in line:
            key, value = line.split(separator, 1)
            values[key.strip()] = value.strip().strip('"')
    return values


def mem_bytes(value: str) -> int:
    return int(value.split()[0]) * 1024


def cpu_sample() -> tuple[int, int]:
    fields = [int(value) for value in Path("/proc/stat").read_text().splitlines()[0].split()[1:]]
    idle = fields[3] + fields[4]
    return sum(fields), idle


def cpu_percent() -> float:
    total_1, idle_1 = cpu_sample()
    time.sleep(0.12)
    total_2, idle_2 = cpu_sample()
    delta_total = total_2 - total_1
    return round(100 * (1 - ((idle_2 - idle_1) / delta_total)), 1) if delta_total else 0.0


def network_totals() -> dict[str, int]:
    received = transmitted = 0
    for line in Path("/proc/net/dev").read_text().splitlines()[2:]:
        name, values = line.split(":", 1)
        if name.strip() == "lo":
            continue
        fields = values.split()
        received += int(fields[0])
        transmitted += int(fields[8])
    return {"received_bytes": received, "transmitted_bytes": transmitted}


def docker_containers() -> list[dict[str, object]]:
    command = ["docker", "ps", "-a", "--format", "{{json .}}"]
    result = subprocess.run(command, capture_output=True, text=True, timeout=10, check=True)
    containers = []
    for line in result.stdout.splitlines():
        item = json.loads(line)
        state = item.get("State", "unknown").lower()
        status_text = item.get("Status", "")
        health = "healthy" if "(healthy)" in status_text else "unhealthy" if "(unhealthy)" in status_text else None
        containers.append(
            {
                "name": item.get("Names"),
                "image": item.get("Image"),
                "state": state,
                "health": health,
                "status": status_text,
            }
        )
    return sorted(containers, key=lambda value: str(value["name"]))


def timer_status() -> dict[str, object]:
    properties = subprocess.run(
        [
            "systemctl",
            "show",
            "homelab-github-backup.timer",
            "--property=ActiveState,UnitFileState,LastTriggerUSec,NextElapseUSecRealtime",
        ],
        capture_output=True,
        text=True,
        timeout=10,
        check=True,
    )
    values = dict(line.split("=", 1) for line in properties.stdout.splitlines() if "=" in line)
    return {
        "unit": "homelab-github-backup.timer",
        "enabled": values.get("UnitFileState") == "enabled",
        "active": values.get("ActiveState") == "active",
        "last_trigger": values.get("LastTriggerUSec") or None,
        "next_trigger": values.get("NextElapseUSecRealtime") or None,
    }


def latest_backup() -> dict[str, object] | None:
    root = Path("/var/lib/homelab-github-backup/volumes")
    checksum_files = sorted(root.glob("*/backups/backup-*.sha256"), key=lambda path: path.stat().st_mtime, reverse=True)
    if not checksum_files:
        return None
    checksum_file = checksum_files[0]
    fields = checksum_file.read_text().strip().split()
    sha256 = fields[0] if fields else None
    archive_name = fields[-1].lstrip("*") if len(fields) > 1 else checksum_file.name.removesuffix(".sha256") + ".tar.gz.age"
    archive = checksum_file.parent / Path(archive_name).name
    return {
        "archive": archive.name,
        "volume": checksum_file.parents[1].name,
        "size_bytes": archive.stat().st_size if archive.exists() else None,
        "sha256": sha256,
        "created_at": datetime.fromtimestamp(checksum_file.stat().st_mtime, UTC).isoformat(),
        "encrypted": archive.suffix == ".age",
    }


def create_snapshot() -> dict[str, object]:
    mem = read_key_values("/proc/meminfo")
    os_release = read_key_values("/etc/os-release", "=")
    disk = shutil.disk_usage("/")
    load_1, load_5, load_15 = os.getloadavg()
    containers = docker_containers()
    return {
        "schema_version": 1,
        "generated_at": utc_now(),
        "system": {
            "hostname": platform.node(),
            "os": os_release.get("PRETTY_NAME", "Linux"),
            "kernel": platform.release(),
            "architecture": platform.machine(),
            "cpu_count": os.cpu_count() or 0,
            "cpu_percent": cpu_percent(),
            "load_average": {"one": round(load_1, 2), "five": round(load_5, 2), "fifteen": round(load_15, 2)},
            "uptime_seconds": int(float(Path("/proc/uptime").read_text().split()[0])),
            "memory": {
                "total_bytes": mem_bytes(mem["MemTotal"]),
                "available_bytes": mem_bytes(mem["MemAvailable"]),
                "used_bytes": mem_bytes(mem["MemTotal"]) - mem_bytes(mem["MemAvailable"]),
            },
            "swap": {
                "total_bytes": mem_bytes(mem["SwapTotal"]),
                "free_bytes": mem_bytes(mem["SwapFree"]),
                "used_bytes": mem_bytes(mem["SwapTotal"]) - mem_bytes(mem["SwapFree"]),
            },
            "disk": {"total_bytes": disk.total, "used_bytes": disk.used, "free_bytes": disk.free},
            "network": network_totals(),
        },
        "containers": containers,
        "container_summary": {
            "total": len(containers),
            "running": sum(item["state"] == "running" for item in containers),
            "healthy": sum(item["health"] == "healthy" for item in containers),
            "unhealthy": sum(item["health"] == "unhealthy" for item in containers),
            "stopped": sum(item["state"] != "running" for item in containers),
        },
        "backup": latest_backup(),
        "automation": {"backup_timer": timer_status()},
    }


def atomic_write(path: Path, content: str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(content)
    os.chmod(temporary, 0o644)
    temporary.replace(path)


def update_history(snapshot: dict[str, object]) -> None:
    lines = HISTORY.read_text().splitlines() if HISTORY.exists() else []
    if lines:
        previous = json.loads(lines[-1])
        age = datetime.now(UTC) - datetime.fromisoformat(previous["generated_at"])
        if age.total_seconds() < 270:
            return
    system = snapshot["system"]
    entry = {
        "generated_at": snapshot["generated_at"],
        "cpu_percent": system["cpu_percent"],
        "memory_available_bytes": system["memory"]["available_bytes"],
        "swap_used_bytes": system["swap"]["used_bytes"],
        "disk_free_bytes": system["disk"]["free_bytes"],
        "load_one": system["load_average"]["one"],
        "containers_running": snapshot["container_summary"]["running"],
    }
    lines.append(json.dumps(entry, separators=(",", ":")))
    atomic_write(HISTORY, "\n".join(lines[-MAX_HISTORY:]) + "\n")


def main() -> None:
    STATE_DIR.mkdir(mode=0o755, parents=True, exist_ok=True)
    snapshot = create_snapshot()
    atomic_write(SNAPSHOT, json.dumps(snapshot, ensure_ascii=False, separators=(",", ":")) + "\n")
    update_history(snapshot)


if __name__ == "__main__":
    main()
