#!/usr/bin/env python3
"""
INFRA Deploy
Moves approved artifacts to deployment directory
"""

from pathlib import Path
import shutil

APPROVED = Path("/home/felix/HANGAR/infra/approved")
DEPLOYED = Path("/home/felix/HANGAR/infra/deployed")

DEPLOYED.mkdir(exist_ok=True)

for item in APPROVED.iterdir():
    shutil.move(item, DEPLOYED / item.name)
    print(f"🚀 Deployed: {item.name}")
