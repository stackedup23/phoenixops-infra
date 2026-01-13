#!/usr/bin/env python3
"""
Human Attribution + Signature
Binds intentional human approval to artifacts.
NO execution. Metadata only.
"""

import json
from pathlib import Path
from datetime import datetime

APPROVED = Path("/home/felix/HANGAR/infra/approved")
AUDIT_LOG = Path("/home/felix/HANGAR/infra/logs/audit.log")

def audit(msg: str):
    ts = datetime.utcnow().isoformat() + "Z"
    with open(AUDIT_LOG, "a", encoding="utf-8") as f:
        f.write(f"{ts} | {msg}\n")

print("✍️ Human Attribution Required")

operator = input("Enter your name / handle:\n>> ").strip()
role = input("Enter your role (e.g. Operator, Reviewer, Owner):\n>> ").strip()
intent = input("Approval intent (e.g. client demo, internal ops, portfolio):\n>> ").strip()

for artifact in APPROVED.iterdir():
    if artifact.is_file() and not artifact.name.endswith(".meta.json"):
        meta_path = artifact.with_suffix(artifact.suffix + ".meta.json")
        if not meta_path.exists():
            continue

        with open(meta_path) as f:
            meta = json.load(f)

        if meta.get("human_signature"):
            continue  # already signed

        meta["human_signature"] = {
            "approved_by": operator,
            "role": role,
            "intent": intent,
            "signed_at": datetime.utcnow().isoformat() + "Z"
        }

        meta["status"] = "SIGNED"

        with open(meta_path, "w") as f:
            json.dump(meta, f, indent=2)

        audit(f"{artifact.name} | SIGNED | by={operator} role={role}")
        print(f"🖊 Signed → {artifact.name}")

print("✅ Attribution complete")
