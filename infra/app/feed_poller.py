#!/usr/bin/env python3
"""
Public Feed Poller – READ ONLY
Detects public work signals and emits LAB signals.
NO auth. NO execution. NO network mutation.
"""

import json
from pathlib import Path
from datetime import datetime, timezone
import uuid

FEEDS = Path("/home/felix/HANGAR/infra/config/feeds/public_feeds.json")
OUT = Path("/home/felix/HANGAR/infra/inbox")

OUT.mkdir(parents=True, exist_ok=True)

def emit_signal(source_name, summary, url):
    signal = {
        "signal": {
            "id": str(uuid.uuid4()),
            "detected_at": datetime.now(timezone.utc).isoformat(),
            "source": {
                "platform": "public_feed",
                "name": source_name,
                "url": url,
                "visibility": "public_only"
            },
            "problem": {
                "type": "ui_fix",
                "summary": summary,
                "scope_estimate": "small"
            },
            "constraints": {
                "no_auth": True,
                "no_payment": True,
                "no_client_contact": True,
                "read_only_source": True
            },
            "approval_required": True
        }
    }

    out_file = OUT / f"signal_{datetime.now(timezone.utc).strftime('%Y%m%d_%H%M%S')}.json"
    with open(out_file, "w") as f:
        json.dump(signal, f, indent=2)

    print(f"📡 Signal emitted → {out_file}")

# STUB: simulate one public signal
emit_signal(
    source_name="github_issues_ui",
    summary="Public repo reports broken mobile button alignment",
    url="https://github.com/example/repo/issues/123"
)
