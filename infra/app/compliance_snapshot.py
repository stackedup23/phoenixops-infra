#!/usr/bin/env python3
"""
Compliance Snapshot Exporter
Packages audit, ledger, metadata, and demo mirror into one ZIP.
READ-ONLY. NO execution.
"""

import zipfile
from pathlib import Path
from datetime import datetime

BASE = Path("/home/felix/HANGAR/infra")
LOGS = BASE / "logs"
DEPLOYED = BASE / "deployed"
DEMO = BASE / "demo"
SNAPSHOTS = BASE / "snapshots"

SNAPSHOTS.mkdir(parents=True, exist_ok=True)

timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
zip_path = SNAPSHOTS / f"compliance_snapshot_{timestamp}.zip"

def add_tree(zipf, root: Path, arc_prefix: str):
    if not root.exists():
        return
    for path in root.rglob("*"):
        if path.is_file():
            zipf.write(path, arc_prefix + "/" + str(path.relative_to(root)))

with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
    add_tree(zipf, LOGS, "logs")
    add_tree(zipf, DEPLOYED, "deployed")
    add_tree(zipf, DEMO, "demo")

print(f"📦 Compliance snapshot created → {zip_path}")
