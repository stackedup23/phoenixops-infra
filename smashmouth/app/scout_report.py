from datetime import datetime, UTC
from pathlib import Path
import json
import hashlib

OUTBOX = Path("../outbox")
LEDGER = Path("../outbox/.fingerprints.json")

OUTBOX.mkdir(parents=True, exist_ok=True)

if not LEDGER.exists():
    LEDGER.write_text(json.dumps([], indent=2))


def fingerprint(payload: dict) -> str:
    raw = json.dumps(payload, sort_keys=True).encode()
    return hashlib.sha256(raw).hexdigest()


def load_fingerprints() -> set:
    return set(json.loads(LEDGER.read_text()))


def save_fingerprints(fps: set):
    LEDGER.write_text(json.dumps(sorted(fps), indent=2))


def generate_report(summary: dict):
    now = datetime.now(UTC)

    report = {
        "agent": "smashmouth",
        "timestamp": now.isoformat(),
        "summary": summary,
        "mode": "read-only",
    }

    fp = fingerprint(report)
    seen = load_fingerprints()

    if fp in seen:
        print("[SMASHMOUTH] Duplicate report suppressed")
        return None

    seen.add(fp)
    save_fingerprints(seen)

    path = OUTBOX / f"report_{int(now.timestamp())}.json"
    path.write_text(json.dumps(report, indent=2))
    print(f"[SMASHMOUTH] Scout report written -> {path.name}")
    return path


if __name__ == "__main__":
    # Replace this with real scan output later
    sample_summary = {
        "issue": "UI overlap bug detected on mobile",
        "scope": "frontendcssreview",
        "risk": "low",
    }

    generate_report(sample_summary)
