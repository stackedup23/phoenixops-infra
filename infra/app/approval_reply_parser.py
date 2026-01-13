import re
from pathlib import Path
from datetime import datetime, UTC
import json

APPROVAL_INBOX = Path("../inbox/approvals")
APPROVAL_OUTBOX = Path("../outbox/approvals")

APPROVAL_INBOX.mkdir(parents=True, exist_ok=True)
APPROVAL_OUTBOX.mkdir(parents=True, exist_ok=True)

APPROVE_RE = re.compile(r"^approve\s+(req-\d+)$", re.I)
REJECT_RE = re.compile(r"^reject\s+(req-\d+)(?:\s+reason:\s*(.+))?$", re.I)

def parse_reply(text: str):
    ts = datetime.now(UTC).isoformat()
    if m := APPROVE_RE.match(text.strip()):
        return {
            "decision": "approved",
            "request_id": m.group(1),
            "timestamp": ts
        }
    if m := REJECT_RE.match(text.strip()):
        return {
            "decision": "rejected",
            "request_id": m.group(1),
            "reason": m.group(2) or "unspecified",
            "timestamp": ts
        }
    return None

def write_approval(packet: dict):
    path = APPROVAL_OUTBOX / f"{packet['request_id']}_{packet['decision']}.json"
    path.write_text(json.dumps(packet, indent=2))
    return path
