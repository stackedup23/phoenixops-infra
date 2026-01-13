import json
from pathlib import Path

INFRA_DECISIONS = Path("~/HANGAR/infra/output/decisions").expanduser()

def wait_for_approval(request_id: str):
    approve = INFRA_DECISIONS / f"{request_id}.approved.json"
    reject = INFRA_DECISIONS / f"{request_id}.rejected.json"

    if approve.exists():
        return "approved"
    if reject.exists():
        return "rejected"

    return None
