#!/usr/bin/env python3
"""
Human Review Queue
Requires explicit human decision for every artifact.
NO execution. Routing only.
"""

import json
import shutil
from pathlib import Path

INBOX = Path("/home/felix/HANGAR/infra/inbox")
APPROVED = Path("/home/felix/HANGAR/infra/approved")
REJECTED = Path("/home/felix/HANGAR/infra/rejected")
DEPLOYED = Path("/home/felix/HANGAR/infra/deployed")

for p in [APPROVED, REJECTED, DEPLOYED]:
    p.mkdir(parents=True, exist_ok=True)

def load_meta(file_path: Path):
    meta_path = file_path.with_suffix(file_path.suffix + ".meta.json")
    if not meta_path.exists():
        return None
    with open(meta_path) as f:
        return json.load(f), meta_path

for item in INBOX.iterdir():
    if item.is_file() and not item.name.endswith(".meta.json"):
        meta_data, meta_path = load_meta(item)
        if not meta_data:
            print(f"⚠️ Missing metadata for {item.name}, skipping")
            continue

        print(f"\n🧾 Artifact: {item.name}")
        print(f"   SHA256: {meta_data['sha256']}")
        print(f"   Source: {meta_data['source']}")
        print(f"   Received: {meta_data['received_at']}")

        decision = input("\nApprove (a) / Reject (r) / Hold (h): ").lower().strip()

        if decision == "a":
            meta_data["status"] = "APPROVED"
            shutil.move(item, APPROVED / item.name)
            shutil.move(meta_path, APPROVED / meta_path.name)
            print("✅ Approved → infra/approved")

        elif decision == "r":
            meta_data["status"] = "REJECTED"
            shutil.move(item, REJECTED / item.name)
            shutil.move(meta_path, REJECTED / meta_path.name)
            print("❌ Rejected → infra/rejected")

        elif decision == "h":
            print("⏸️ Held for later review")
            continue

        else:
            print("⚠️ Invalid input — no action taken")
