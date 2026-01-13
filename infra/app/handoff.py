import json
from pathlib import Path
from datetime import datetime

OUTBOX = Path("../../overwatch/state")
OUTBOX.mkdir(parents=True, exist_ok=True)

def emit_handoff(design_summary, patterns, constraints, files):
    packet = {
        "packet_type": "design_handoff",
        "from": "INFRA",
        "to": "SMASHMOUTH",
        "design_summary": design_summary,
        "approved_patterns": patterns,
        "constraints": constraints,
        "files_in_scope": files,
        "confirmation_phrase": "EXECUTE_APPROVED_DESIGN_ONLY",
        "human_review_required": True,
        "timestamp": datetime.utcnow().isoformat()
    }
    path = OUTBOX / "handoff_infra_to_smashmouth.json"
    with open(path, "w") as f:
        json.dump(packet, f, indent=2)
    return str(path)

