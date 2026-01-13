#!/usr/bin/env python3
"""
INFRA Scope Classifier
Rule-based classification only.
"""

import json
from pathlib import Path

INBOX = Path("/home/felix/HANGAR/infra/inbox")
APPROVED = Path("/home/felix/HANGAR/infra/approved")
REJECTED = Path("/home/felix/HANGAR/infra/rejected")

APPROVED.mkdir(parents=True, exist_ok=True)
REJECTED.mkdir(parents=True, exist_ok=True)

def classify(signal):
    constraints = signal["signal"]["constraints"]
    confidence = signal["signal"]["confidence"]["score"]
    scope = signal["signal"]["problem"]["scope_estimate"]

    if not all(constraints.values()):
        return "reject", "constraint_violation"

    if confidence < 0.7:
        return "reject", "low_confidence"

    if scope not in ["small"]:
        return "manual", "scope_too_large"

    return "approve", "low_risk"

for file in INBOX.glob("*.json"):
    data = json.loads(file.read_text())
    decision, reason = classify(data)

    data["infra_decision"] = {
        "decision": decision,
        "reason": reason
    }

    if decision == "approve":
        target = APPROVED / file.name
    else:
        target = REJECTED / file.name

    target.write_text(json.dumps(data, indent=2))
    file.unlink()

    print(f"📦 {file.name} → {decision.upper()} ({reason})")

