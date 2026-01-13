#!/usr/bin/env python3
"""
INFRA Intake Guard
Validates incoming work signals against schema.
No execution. No inference. Deterministic only.
"""

import json
from pathlib import Path
from datetime import datetime, timezone
from jsonschema import validate, ValidationError

INBOX = Path("/home/felix/HANGAR/infra/inbox")
REJECTED = Path("/home/felix/HANGAR/infra/rejected")
SCHEMA = Path("/home/felix/HANGAR/infra/config/schemas/work_signal.schema.json")

INBOX.mkdir(parents=True, exist_ok=True)
REJECTED.mkdir(parents=True, exist_ok=True)

schema = json.loads(SCHEMA.read_text())

def utc_now():
    return datetime.now(timezone.utc).isoformat()

for signal_file in INBOX.glob("*.json"):
    try:
        signal = json.loads(signal_file.read_text())
        validate(instance=signal, schema=schema)

        signal["infra_received_at"] = utc_now()
        signal_file.write_text(json.dumps(signal, indent=2))

        print(f"✅ Accepted signal → {signal_file.name}")

    except (ValidationError, json.JSONDecodeError) as e:
        rejected_path = REJECTED / signal_file.name
        rejected_path.write_text(signal_file.read_text())
        signal_file.unlink()

        print(f"❌ Rejected signal → {signal_file.name}")
        print(f"   Reason: {str(e)}")
