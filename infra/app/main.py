"""
INFRA CLI
---------
Primary operator interface for INFRA.

INFRA speaks only to trusted operators.
INFRA proposes, explains, and waits.
INFRA never executes without confirmation.
"""

from models import Persona, InfraSession
from reasoning_engine import ReasoningEngine

import json
import uuid
from datetime import datetime
from pathlib import Path

DISPATCH_DIR = Path("/home/felix/HANGAR/dispatch/proposed")
DISPATCH_DIR.mkdir(parents=True, exist_ok=True)


def prompt(label: str, options: list) -> str:
    print(f"\n{label}")
    for opt in options:
        print(f" - {opt}")
    return input(">> ").strip()


def emit_job_packet(session, project_name, options):
    job_id = f"job-{datetime.utcnow().strftime('%Y%m%d-%H%M%S')}-{uuid.uuid4().hex[:6]}"

    packet = {
        "job_id": job_id,
        "created_at": datetime.utcnow().isoformat() + "Z",
        "origin": "INFRA",
        "status": "PROPOSED",
        "description": f"Design assistance for project: {project_name}",
        "context": {
            "project_name": project_name,
            "repo_path": "",
            "files_provided": []
        },
        "objectives": [opt.summary() for opt in options],
        "constraints": {
            "no_new_dependencies": True,
            "no_backend_changes": True,
            "no_network_calls": True
        },
        "execution": {
            "allowed_bot": "SMASHMOUTH",
            "requires_human_approval": True
        },
        "notes": session.intent.explain()
    }

    out_file = DISPATCH_DIR / f"{job_id}.json"
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(packet, f, indent=2)

    print(f"\n📦 JOB PACKET EMITTED → {out_file}")

def main():
    persona = Persona()
    session = InfraSession(persona=persona)
    engine = ReasoningEngine()

    print("\n======================================")
    print(" INFRA — Systems Architect Online")
    print("======================================")
    print(persona.describe())

    # --------------------------------------------------
    # Intake
    # --------------------------------------------------

    project_name = input("\nProject name:\n>> ").strip()
    site_type = prompt(
        "Site type:",
        ["landing_page", "portfolio", "business_site", "internal_tool"]
    )
    stack_profile = prompt(
        "Preferred stack:",
        ["static_html_css", "react_tailwind", "nextjs_app_router", "blazor_server", "blazor_wasm"]
    )
    design_system = prompt(
        "Design system:",
        ["minimal", "corporate", "neon_tech", "editorial", "dark_mode"]
    )

    urgency = prompt("Urgency:", ["low", "medium", "high"])
    technical = prompt("Technical depth:", ["non_technical", "mixed", "technical"])
    goal = prompt("Primary goal:", ["revenue", "credibility", "internal_ops"])
    risk = prompt("Risk profile:", ["safe", "balanced", "aggressive"])
    design_bias = prompt("Aesthetic bias:", ["minimal", "corporate", "neon", "dark"])

    # --------------------------------------------------
    # Reasoning
    # --------------------------------------------------

    engine.ingest_signals(
        urgency=urgency,
        technical_depth=technical,
        primary_goal=goal,
        risk_profile=risk,
        design_bias=design_bias,
    )

    options = engine.reason(
        session=session,
        project_name=project_name,
        site_type=site_type,
        stack_profile=stack_profile,
        design_system=design_system,
    )

    # --------------------------------------------------
    # Output
    # --------------------------------------------------

    print("\n--- Intent Assessment ---")
    print(session.intent.explain())

    print("\n--- Proposed Options ---")
    for idx, plan in enumerate(options, start=1):
        print(f"\nOPTION {idx}")
        print(plan.summary())
        print(f"Notes: {plan.notes}")

        for pattern in plan.recommended_patterns:
            print("\n" + pattern.brief())

    # --------------------------------------------------
    # Confirmation Gate
    # --------------------------------------------------

    print("\n--------------------------------------")
    print("No build has occurred.")
    print("If you want INFRA to proceed to artifact generation,")
    print(f"type: {session.confirmation.required_phrase}")
    print("--------------------------------------")

    confirm = input(">> ").strip()
    if session.confirmation.check(confirm):
        emit_job_packet(session, project_name, options)
        print("\nConfirmation received.")
        print("INFRA is cleared to build artifacts in the next phase.")

        # --------------------------------------------------
        # Artifact Generation (Option 2 Only)
        # --------------------------------------------------
        from artifact_builder import ArtifactBuilder

        print("\nProceeding with Option 2 artifact generation...")
        builder = ArtifactBuilder()
        selected_plan = options[1]  # Option 2 (index 1)

        result = builder.generate(selected_plan)

        print("\n--------------------------------------")
        print("INFRA SUMMARY")
        print("Artifacts created:")
        for f in result["files"]:
            print(f"- {f}")

        print("\nLocation:")
        print(f"app/{result['project_dir']}")
        print("--------------------------------------")
    else:
        print("\nNo confirmation received.")
        print("INFRA will stand by.")


if __name__ == "__main__":
    main()
