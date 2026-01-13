"""
INFRA REASONING ENGINE
---------------------
Combines intent assessment and SaaS patterns to produce
multiple build options with clear tradeoffs.

Rules:
- Always offer options
- Never force a single path
- Explain reasoning like a senior architect
- No execution, no file writes
"""

from typing import List
from models import (
    BuildPlan,
    PatternRecommendation,
    InfraSession,
)
from intent_schema import IntentSchema
from pattern_atlas import PatternAtlas


class ReasoningEngine:
    """
    Core synthesis engine for INFRA.
    """

    def __init__(self):
        self.intent_schema = IntentSchema()
        self.pattern_atlas = PatternAtlas()

    # ------------------------------------------------------------
    # CLI Intake (Signals)
    # ------------------------------------------------------------

    def ingest_signals(
        self,
        urgency: str,
        technical_depth: str,
        primary_goal: str,
        risk_profile: str,
        design_bias: str,
    ):
        """
        Feed operator signals into the intent schema.
        """
        self.intent_schema.score_urgency(urgency)
        self.intent_schema.score_technical_depth(technical_depth)
        self.intent_schema.score_primary_goal(primary_goal)
        self.intent_schema.score_risk_profile(risk_profile)
        self.intent_schema.score_design_bias(design_bias)

    # ------------------------------------------------------------
    # Option Generation
    # ------------------------------------------------------------

    def generate_options(
        self,
        project_name: str,
        site_type: str,
        stack_profile: str,
        design_system: str,
    ) -> List[BuildPlan]:
        """
        Generate multiple architectural options.
        """

        # Pattern selection logic (simple, expandable)
        core_patterns = [
            self.pattern_atlas.recommend("hero_cta"),
            self.pattern_atlas.recommend("social_proof"),
        ]

        ops_patterns = [
            self.pattern_atlas.recommend("dashboard_layout"),
            self.pattern_atlas.recommend("progressive_onboarding"),
        ]

        aesthetic_patterns = [
            self.pattern_atlas.recommend("neon_tech_aesthetic")
            if design_system == "neon_tech"
            else self.pattern_atlas.recommend("corporate_clean")
        ]

        # Option A — Fast & Focused
        option_a = BuildPlan(
            project_name=project_name,
            site_type=site_type,
            stack_profile=stack_profile,
            design_system=design_system,
            pages=["Home", "Services", "Contact"],
            recommended_patterns=core_patterns,
            notes="Optimized for speed, clarity, and early validation."
        )

        # Option B — Balanced & Professional
        option_b = BuildPlan(
            project_name=project_name,
            site_type=site_type,
            stack_profile=stack_profile,
            design_system=design_system,
            pages=["Home", "Services", "About", "Contact"],
            recommended_patterns=core_patterns + aesthetic_patterns,
            notes="Balances credibility, branding, and conversion."
        )

        # Option C — Scalable & Operational
        option_c = BuildPlan(
            project_name=project_name,
            site_type=site_type,
            stack_profile=stack_profile,
            design_system=design_system,
            pages=["Home", "Dashboard", "Settings", "Contact"],
            recommended_patterns=ops_patterns + aesthetic_patterns,
            notes="Designed for future growth and internal operations."
        )

        return [option_a, option_b, option_c]

    # ------------------------------------------------------------
    # Full Reasoning Pass
    # ------------------------------------------------------------

    def reason(
        self,
        session: InfraSession,
        project_name: str,
        site_type: str,
        stack_profile: str,
        design_system: str,
    ) -> List[BuildPlan]:
        """
        Perform full reasoning pass and attach intent to session.
        """

        session.intent = self.intent_schema.assess()

        options = self.generate_options(
            project_name=project_name,
            site_type=site_type,
            stack_profile=stack_profile,
            design_system=design_system,
        )

        return options
