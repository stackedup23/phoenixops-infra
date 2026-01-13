#!/usr/bin/env python3
"""
Deployment Guard
Read-only validation + append-only deploy.
NO execution. NO overwrite. NO mutation.
"""

import json
import hashlib
import shutil
from pathlib import Path
from datetime import datetime, timezone

# === PATHS ===
APPROVED = Path("/home/felix/HANGAR/infra/approved")
DEPLOYED = Path("/home/felix/HANGAR/infra/deployed")
AUDIT_LOG = Path("/home/felix/HANGAR/infra/logs/audit.log")

DEPLOYED.mkdir(parents=True, exist_ok=True)
AUDIT_LOG.parent.mkdir(parents=True, exist_ok=True)

# === HELPERS ===
def utc_now():
    return datetime.now(timezone.utc).isoformat()

def sha256sum(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()

def audit(message: str):
    with open(AUDIT_LOG, "a", encoding="utf-8") as f:
        f.write(f"{utc_now()} | {message}\n")

# === BATCH SETUP ===
batch_name = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
deploy_batch = DEPLOYED / batch_name
deploy_batch.mkdir()

print(f"🛡️ Deployment Guard active → batch {batch_name}")
audit(f"BATCH_START | {batch_name}")

# === PROCESS APPROVED ARTIFACTS ===
for artifact in APPROVED.iterdir():
    if not artifact.is_file() or artifact.name.endswith(".meta.json"):
        continue

    meta_path = artifact.with_suffix(artifact.suffix + ".meta.json")

    if not meta_path.exists():
        audit(f"{artifact.name} | SKIPPED | missing metadata")
        print(f"⚠️ Missing metadata → {artifact.name}")
        continue

    try:
        meta = json.loads(meta_path.read_text())
    except json.JSONDecodeError:
        audit(f"{artifact.name} | BLOCKED | invalid metadata JSON")
        print(f"❌ Invalid metadata → {artifact.name}")
        continue

    actual_hash = sha256sum(artifact)
    expected_hash = meta.get("sha256")

    if actual_hash != expected_hash:
        audit(f"{artifact.name} | BLOCKED | hash mismatch")
        print(f"❌ HASH MISMATCH → {artifact.name}")
        continue

    target_artifact = deploy_batch / artifact.name
    target_meta = deploy_batch / meta_path.name

    shutil.copy2(artifact, target_artifact)
    shutil.copy2(meta_path, target_meta)

    audit(f"{artifact.name} | DEPLOYED | batch={batch_name}")
    print(f"✅ Deployed → {artifact.name}")

audit(f"BATCH_COMPLETE | {batch_name}")
print("🧊 Deployment complete — no execution occurred")
