#!/usr/bin/env python3
"""
Public Signal Intake – LAB Stub
Simulates detection of public work signals.
READ-ONLY. NO networking. NO execution.
"""

import json
import uuid
from pathlib import Path
from datetime import datetime, timezone

# -----------------------------------------------------------------------------
# Paths
# -----------------------------------------------------------------------------
OUTPUT_DIR = Path("/home/felix/HANGAR/infra/lab/signals")
SCHEMA_PATH = Path("/home/felix/HANGAR/infra/config/schemas/work_signal.schema.json")

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# -----------------------------------------------------------------------------
# Helpers
# -----------------------------------------------------------------------------
def utc_now_iso():
    return datetime.now(timezone.utc).isoformat()

def utc_now_slug():
    return datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")

# -----------------------------------------------------------------------------
# Signal Generator
# -----------------------------------------------------------------------------
def generate_signal():
    timestamp = utc_now_iso()

    return {
        "signal": {
            "id": str(uuid.uuid4()),
            "detected_at": timestamp,
            "source": {
                "platform": "github",
                "url": "https://github.com/example/repo/issues/123",
                "visibility": "public_only"
            },
            "problem": {
                "type": "ui_fix",
                "summary": "Button alignment broken on mobile",
                "stack": ["react", "tailwind"],
                "scope_estimate": "small"
            },
            "confidence": {
                "score": 0.82,
                "reasoning": "Isolated UI issue with clear reproduction steps"
            },
            "constraints": {
                "no_auth": True,
                "no_payment": True,
                "no_client_contact": True,
                "read_only_source": True
            },
            "recommended_handler": "smashmouth",
            "approval_required": True
        }
    }

# -----------------------------------------------------------------------------
# Emit Signal
# -----------------------------------------------------------------------------
signal = generate_signal()
slug = utc_now_slug()
out_file = OUTPUT_DIR / f"signal_{slug}.json"

with open(out_file, "w", encoding="utf-8") as f:
    json.dump(signal, f, indent=2)

print(f"📡 LAB signal generated → {out_file}")
