#!/usr/bin/env python3
"""
INFRA → Smashmouth Handoff Watcher
Reads completed artifacts from Smashmouth outbox
Moves them into INFRA inbox for validation
NO execution. NO modification.
"""
from policy_guard import enforce
from pathlib import Path
import shutil
import time

SMASH_OUTBOX = Path("/home/felix/HANGAR/smashmouth/outbox")
INFRA_INBOX = Path("/home/felix/HANGAR/infra/inbox")

SMASH_OUTBOX.mkdir(parents=True, exist_ok=True)
INFRA_INBOX.mkdir(parents=True, exist_ok=True)

print("🔎 INFRA Handoff Watcher online")

while True:
    for item in SMASH_OUTBOX.iterdir():

        target = INFRA_INBOX / item.name

        # --- POLICY ENFORCEMENT ---
        allowed, reason = enforce(
            action="write",
            target_path=str(target),
            manifest_present=True
        )

        if not allowed:
            print(f"❌ BLOCKED by policy: {item.name} | {reason}")
            continue

        if not target.exists():
            shutil.move(str(item), str(target))
            print(f"📦 Received from Smashmouth -> {item.name}")

    time.sleep(3)
