#!/usr/bin/env python3
"""
Artifact Metadata Generator
Creates a .meta.json file for every incoming artifact
NO execution. NO modification. Traceability only.
"""

import json
import hashlib
import time
from pathlib import Path

def file_hash(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()

def generate_metadata(file_path: Path, source="smashmouth"):
    meta = {
        "filename": file_path.name,
        "source": source,
        "received_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "sha256": file_hash(file_path),
        "reviewer_required": True,
        "status": "PENDING_REVIEW"
    }

    meta_path = file_path.with_suffix(file_path.suffix + ".meta.json")
    with open(meta_path, "w") as f:
        json.dump(meta, f, indent=2)

    print(f"📎 Metadata created → {meta_path.name}")

if __name__ == "__main__":
    INBOX = Path("/home/felix/HANGAR/infra/inbox")

    for item in INBOX.iterdir():
        if item.is_file() and not item.name.endswith(".meta.json"):
            meta_file = item.with_suffix(item.suffix + ".meta.json")
            if not meta_file.exists():
                generate_metadata(item)
