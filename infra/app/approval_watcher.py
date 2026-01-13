#!/usr/bin/env python3
import os
import time
import json
import re
from pathlib import Path
from datetime import datetime, UTC, timedelta

# TTL POLICY
# - Dev / manual testing: large TTL to avoid false expirations
# - Production: reduced TTL enforced via config
TTL_MINUTES = int(
    os.getenv("INFRA_APPROVAL_TTL_MINUTES", "9999")
)

BASE = Path("/home/felix/HANGAR/infra")

# CANONICAL PIN:
# Approvals originate from infra/inbox/approvals
INBOX = BASE / "inbox/approvals"
OUTBOX = BASE / "output/decisions"
ARCHIVE = BASE / "output/decisions/consumed"
PROCESSED = BASE / "output/decisions/processed"

INBOX.mkdir(parents=True, exist_ok=True)
OUTBOX.mkdir(parents=True, exist_ok=True)
ARCHIVE.mkdir(parents=True, exist_ok=True)
PROCESSED.mkdir(parents=True, exist_ok=True)

APPROVE_RE = re.compile(r"approve\s+(req-[a-z0-9]+)", re.I)
REJECT_RE = re.compile(r"reject\s+(req-[a-z0-9]+)", re.I)

def process_file(path: Path):
    # === DE-DUP GUARD ===
    if (PROCESSED / path.name).exists():
        return

    # load payload
    data = json.loads(path.read_text())
    text = data.get("text", "")

    # parse timestamp safely (expects ISO-8601)
    created_raw = data.get("timestamp")
    if not created_raw:
        return

    try:
        created = datetime.fromisoformat(created_raw)
        if created.tzinfo is None:
            created = created.replace(tzinfo=UTC)
    except Exception:
        return

    now = datetime.now(UTC)

    # TTL enforcement
    if now - created > timedelta(minutes=TTL_MINUTES):
        path.rename(ARCHIVE / f"expired_{path.name}")
        print(f"[INFRA] Approval expired -> {path.name}")
        return

    approve_match = APPROVE_RE.search(text)
    reject_match = REJECT_RE.search(text)

    if approve_match:
        decision = "approved"
        req_id = approve_match.group(1)
    elif reject_match:
        decision = "rejected"
        req_id = reject_match.group(1)
    else:
        return

    decision_packet = {
        "request_id": req_id,
        "decision": decision,
        "timestamp": now.isoformat(),
        "mode": "one-shot"
    }

    out = OUTBOX / f"{req_id}.{decision}.json"
    out.write_text(json.dumps(decision_packet, indent=2))

    # mirror decision into smashmouth inbox
    SMASH_INBOX = Path("../../smashmouth/inbox/decisions")
    SMASH_INBOX.mkdir(parents=True, exist_ok=True)
    (SMASH_INBOX / out.name).write_text(out.read_text())

    path.rename(ARCHIVE / path.name)
    (PROCESSED / path.name).write_text("locked")


def run():
    print("[INFRA] Approval watcher online (daemon)")
    last_heartbeat = time.time()

    while True:
        for path in INBOX.glob("*.json"):
            process_file(path)

        # heartbeat every 300s
        if time.time() - last_heartbeat > 300:
            print("[INFRA] Heartbeat OK")
            last_heartbeat = time.time()

        time.sleep(2)


if __name__ == "__main__":
    run()
