import json
from pathlib import Path

HANDOFF_PATH = Path("/home/felix/HANGAR/shared/handoff/handoff.json")

def load_handoff():
    if not HANDOFF_PATH.exists():
        raise RuntimeError("No handoff file found")

    data = json.loads(HANDOFF_PATH.read_text())

    if data.get("status") != "APPROVED":
        print("⛔ Smashmouth standing by — approval required")
        return None

    print("⚙️ Smashmouth received approved task")
    return data
