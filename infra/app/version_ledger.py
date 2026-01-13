#!/usr/bin/env python3
"""
Version Ledger Builder
Indexes all deployed batches for rollback & audit.
READ-ONLY. NO execution.
"""

import json
from pathlib import Path
from datetime import datetime

DEPLOYED = Path("/home/felix/HANGAR/infra/deployed")
LEDGER = Path("/home/felix/HANGAR/infra/logs/version_ledger.json")

ledger = {
    "generated_at": datetime.utcnow().isoformat() + "Z",
    "batches": []
}

for batch in sorted(DEPLOYED.iterdir()):
    if not batch.is_dir():
        continue

    batch_entry = {
        "batch_id": batch.name,
        "files": []
    }

    for item in batch.iterdir():
        if item.is_file() and not item.name.endswith(".meta.json"):
            meta_path = item.with_suffix(item.suffix + ".meta.json")
            meta = {}

            if meta_path.exists():
                with open(meta_path) as f:
                    meta = json.load(f)

            batch_entry["files"].append({
                "filename": item.name,
                "sha256": meta.get("sha256"),
                "status": meta.get("status"),
                "signed_by": (
                    meta.get("human_signature", {}).get("approved_by")
                ),
                "signed_at": (
                    meta.get("human_signature", {}).get("signed_at")
                )
            })

    ledger["batches"].append(batch_entry)

LEDGER.parent.mkdir(parents=True, exist_ok=True)
with open(LEDGER, "w") as f:
    json.dump(ledger, f, indent=2)

print(f"📘 Version ledger generated → {LEDGER}")
