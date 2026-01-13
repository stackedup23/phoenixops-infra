import json
from pathlib import Path

CONTRACT_PATH = Path("../config/execution_contract.json")

def load_contract():
    if not CONTRACT_PATH.exists():
        raise RuntimeError("Execution contract missing — aborting.")

    with open(CONTRACT_PATH, "r") as f:
        return json.load(f)

def validate_handoff(handoff_packet):
    contract = load_contract()

    if not handoff_packet.get("confirmation_phrase"):
        raise RuntimeError("No confirmation phrase — execution denied.")

    if contract["input_requirements"]["design_packet_required"]:
        if not handoff_packet.get("approved_patterns"):
            raise RuntimeError("Design not approved — execution denied.")

    return True
