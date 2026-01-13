#!/usr/bin/env python3
"""
INFRA Approval Packet Generator
Creates human-readable approval contracts.
"""

import json
from pathlib import Path
from datetime import datetime, timezone

APPROVED = Path("/home/felix/HANGAR/infra/approved")
PENDING = Path("/home/felix/HANGAR/infra/manifests")

PENDING.mkdir(parents=True, exist_ok=True)

def utc_now():
    return datetime.now(timezone.utc).isoformat()

for file in APPROVED.glob("*.json"):
    signal = json.loads(file.read_text())

    packet = {
        "packet_id": signal["signal"]["id"],
        "created_at": utc_now(),
        "summary": signal["signal"]["problem"]["summary"],
        "scope": signal["signal"]["problem"]["scope_estimate"],
        "constraints": signal["signal"]["constraints"],
        "recommended_handler": signal["signal"]["recommended_handler"],
        "approval_required": True,
        "status": "awaiting_human_approval"
    }

    out = PENDING / f"{signal['signal']['id']}_approval.json"
    out.write_text(json.dumps(packet, indent=2))

    print(f"📝 Approval packet created → {out.name}")
