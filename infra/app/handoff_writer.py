import json
from datetime import datetime, timezone
from pathlib import Path
import uuid

HANDOFF_PATH = Path("/home/felix/HANGAR/shared/handoff/handoff.json")

def write_handoff(project_name, summary, instructions):
    payload = {
        "handoff_id": str(uuid.uuid4()),
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "origin": "INFRA",
        "status": "PROPOSED",
        "requires_human_approval": True,
        "project": {
            "name": project_name,
            "description": summary,
            "primary_goal": "Design-guided implementation",
            "constraints": [
                "NO external network access",
                "NO money handling",
                "NO system modification outside assigned workspace",
                "READ-ONLY unless approved"
            ]
        },
        "analysis": {
            "design_summary": summary,
            "risk_level": "low",
            "estimated_effort": "medium",
            "files_touched": []
        },
        "instructions_for_smashmouth": instructions,
        "approval": {
            "approved_by": "",
            "approved_at": "",
            "approval_token": ""
        }
    }

    HANDOFF_PATH.write_text(json.dumps(payload, indent=2))
    print("🛰️ INFRA → handoff written (awaiting approval)")
