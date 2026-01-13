import json, datetime, uuid
from pathlib import Path

MANIFEST_DIR = Path("/home/felix/HANGAR/infra/manifests")
MANIFEST_DIR.mkdir(exist_ok=True)

def create_manifest(job_id, model, handled_by, notes=""):
    manifest = {
        "job_id": job_id,
        "created_at": datetime.datetime.utcnow().isoformat() + "Z",
        "handled_by": handled_by,
        "model_used": model,
        "human_approval": True,
        "execution_performed": False,
        "notes": notes
    }

    path = MANIFEST_DIR / f"{job_id}.json"
    with open(path, "w") as f:
        json.dump(manifest, f, indent=2)

    return path
