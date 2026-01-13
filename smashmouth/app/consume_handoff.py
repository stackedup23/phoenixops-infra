import json
from pathlib import Path
from contract_reader import validate_handoff

INBOX = Path("../../overwatch/state")
HANDOFF = INBOX / "handoff_infra_to_smashmouth.json"

def load_handoff():
    if not HANDOFF.exists():
        raise RuntimeError("No handoff present.")
    with open(HANDOFF, "r") as f:
        packet = json.load(f)
    validate_handoff(packet)
    return packet

if __name__ == "__main__":
    pkt = load_handoff()
    print("SMASHMOUTH CLEARED")
    print(f"Design summary: {pkt.get('design_summary')}")
