#!/usr/bin/env python3
"""
Demo Mirror Builder
Creates a read-only, client-safe mirror of the latest deployment.
NO execution. NO secrets. NO metadata (optional).
"""

import shutil
import stat
from pathlib import Path
from datetime import datetime

DEPLOYED = Path("/home/felix/HANGAR/infra/deployed")
DEMO = Path("/home/felix/HANGAR/infra/demo")
STRIP_META = True  # set False if you want to keep .meta.json files

DEMO.mkdir(parents=True, exist_ok=True)

# Find latest batch by timestamped folder name
batches = sorted([b for b in DEPLOYED.iterdir() if b.is_dir()])
if not batches:
    print("⚠️ No deployed batches found")
    raise SystemExit(1)

latest = batches[-1]
mirror_dir = DEMO / f"demo_{latest.name}"
mirror_dir.mkdir(parents=True, exist_ok=True)

print(f"🪞 Creating demo mirror from batch → {latest.name}")

for item in latest.iterdir():
    if item.is_file():
        if STRIP_META and item.name.endswith(".meta.json"):
            continue

        target = mirror_dir / item.name
        shutil.copy2(item, target)

        # Set read-only permissions
        target.chmod(stat.S_IREAD | stat.S_IRGRP | stat.S_IROTH)

print(f"✅ Demo mirror ready → {mirror_dir}")
print("🔒 Files are read-only")
