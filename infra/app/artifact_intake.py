#!/usr/bin/env python3
"""
Artifact Intake + Metadata Sealing
Receives files from smashmouth/outbox
Hashes, seals, and transfers to infra/inbox
NO execution. NO modification.
"""

import hashlib
import json
import shutil
from pathlib import Path
from datetime import datetime

SMASH_OUTBOX = Path("/home/felix/HANGAR/smashmouth/outbox")
INFRA_INBOX = Path("/home/felix/HANGAR/infra/inbox")

INFRA_INBOX.mkdir(parents=True, exist_ok=True)

def sha256sum(file_path: Path):
    h = hashlib.sha256()
    with open(file_path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()

print("📦 Artifact Intake Online")

for artifact in SMASH_OUTBOX.iterdir():
    if artifact.is_file():
        target = INFRA_INBOX / artifact.name

        if target.exists():
            print(f"⚠️ Skipping duplicate: {artifact.name}")
            continue

        hash_val = sha256sum(artifact)

        metadata = {
            "filename": artifact.name,
            "sha256": hash_val,
            "source": "smashmouth",
            "received_at": datetime.utcnow().isoformat() + "Z",
            "status": "RECEIVED",
            "human_review_required": True
        }

        shutil.move(str(artifact), str(target))

        meta_path = target.with_suffix(target.suffix + ".meta.json")
        with open(meta_path, "w") as f:
            json.dump(metadata, f, indent=2)

        print(f"✅ Sealed & received → {artifact.name}")
