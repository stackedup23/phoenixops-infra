import json
import os
import sys
from pathlib import Path

POLICY_PATH = "/home/felix/HANGAR/infra/config/safety_policy.json"

def load_policy():
    with open(POLICY_PATH, "r") as f:
        return json.load(f)

def is_path_allowed(path, allowed_scopes):
    p = Path(path).resolve()
    for scope in allowed_scopes:
        if p.is_relative_to(Path(scope).resolve()):
            return True
    return False

def enforce(action, target_path=None, manifest_present=False, persona=None):
    """
    Central policy enforcement.
    Bounded freedom: actions are allowed inside scope, denied outside.
    """

    policy = load_policy()

    # --------------------------------------------------
    # Persona gate (the lamp)
    # --------------------------------------------------
    if persona is not None:
        if hasattr(persona, "allows"):
            if not persona.allows(action):
                return False, f"Action '{action}' blocked by persona '{persona.name}'"

    # --------------------------------------------------
    # Execution control
    # --------------------------------------------------
    if action == "execute":
        if not policy.get("execution_allowed", False):
            return False, "Execution disabled by policy"
        return True, "CLEARED"

    # --------------------------------------------------
    # Write control
    # --------------------------------------------------
    if action == "write":
        if not target_path:
            return False, "No target path provided"

        if not is_path_allowed(target_path, policy.get("filesystem_write_scope", [])):
            return False, f"Write blocked: {target_path}"

        if policy.get("enforcement", {}).get("require_manifest", False):
            if not manifest_present:
                return False, "Manifest required but missing"

        return True, "CLEARED"

    # --------------------------------------------------
    # Unknown actions — fail closed
    # --------------------------------------------------
    return False, f"Unknown action blocked: {action}"
