#!/usr/bin/env python3
"""
Smashmouth Scout
READ-ONLY inspection engine
NO writes. NO execution. NO network mutation.
"""

from pathlib import Path
from datetime import datetime
import json
import os

TARGET = Path("../phoenixops_target")
LOG_DIR = Path("../logs")
LOG_DIR.mkdir(exist_ok=True)

REPORT = {
    "scanner": "smashmouth",
    "mode": "read-only",
    "timestamp": datetime.utcnow().isoformat() + "Z",
    "summary": {},
    "files": []
}

def scan():
    if not TARGET.exists():
        raise RuntimeError("Target directory missing")

    file_count = 0
    ext_count = {}

    for path in TARGET.rglob("*"):
        if path.is_file():
            file_count += 1
            ext = path.suffix.lower() or "none"
            ext_count[ext] = ext_count.get(ext, 0) + 1

            REPORT["files"].append({
                "path": str(path.relative_to(TARGET)),
                "size": path.stat().st_size
            })

    REPORT["summary"] = {
        "total_files": file_count,
        "extensions": ext_count
    }

def write_report():
    out = LOG_DIR / f"scan_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}.json"
    with open(out, "w") as f:
        json.dump(REPORT, f, indent=2)
    print(f"✔ Scan complete → {out}")

if __name__ == "__main__":
    scan()
    write_report()
