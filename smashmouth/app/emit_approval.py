from pathlib import Path
import json
import uuid
from datetime import datetime, UTC

INFRA_INBOX = Path.home() / "HANGAR/infra/inbox/approvals"
INFRA_INBOX.mkdir(parents=True, exist_ok=True)

def emit_approval(summary: str, scope: str, risk: str):
    # generate request id once
    req_id = f"req-{uuid.uuid4().hex[:6]}"

    packet = {
        "request_id": req_id,
        "agent": "smashmouth",
        "summary": summary,
        "scope": scope,
        "risk": risk,

        # 👇 THIS IS THE KEY LINE INFRA NEEDS
        "text": f"approve {req_id}",

        "timestamp": datetime.now(UTC).isoformat()
    }

    path = INFRA_INBOX / f"{req_id}.json"
    path.write_text(json.dumps(packet, indent=2))
    return path

# === MANUAL TEST / DEV FIRE ===
if __name__ == "__main__":
    p = emit_approval(
        summary="UI overlap bug detected on mobile",
        scope="frontendcssreview",
        risk="low"
    )
    print(f"Approval request emitted -> {p}")
