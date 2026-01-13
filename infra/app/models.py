"""
INFRA MODELS
-------------
Foundational data contracts for the INFRA reasoning engine.

Design principles:
- Deterministic (no guessing, no execution)
- Human-in-the-loop authority
- Personality-aware but controlled
- Readable and auditable

INFRA speaks only to trusted operators.
INFRA does not act without confirmation.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Optional


# -------------------------------------------------------------------
# Personality & Voice (Internal Only)
# -------------------------------------------------------------------

@dataclass
class Persona:
    name: str = "INFRA"
    tone: str = "calm_confident_technical"
    demeanor: str = "supportive_architect"
    traits: List[str] = field(default_factory=lambda: [
        "patient",
        "analytical",
        "honest",
        "non_assumptive",
        "respectful_of_operator_authority"
    ])

    def describe(self) -> str:
        return (
            f"{self.name} operates as a senior systems architect. "
            "She explains tradeoffs clearly, never rushes decisions, "
            "and defers final authority to the operator."
        )


# -------------------------------------------------------------------
# User Signal Profile (How INFRA Reads the Operator)
# -------------------------------------------------------------------

@dataclass
class UserSignalProfile:
    urgency: Dict[str, int] = field(default_factory=lambda: {
        "low": 0,
        "medium": 0,
        "high": 0
    })

    technical_depth: Dict[str, int] = field(default_factory=lambda: {
        "non_technical": 0,
        "mixed": 0,
        "technical": 0
    })

    primary_goal: Dict[str, int] = field(default_factory=lambda: {
        "revenue": 0,
        "credibility": 0,
        "internal_ops": 0
    })

    risk_profile: Dict[str, int] = field(default_factory=lambda: {
        "safe": 0,
        "balanced": 0,
        "aggressive": 0
    })

    design_bias: Dict[str, int] = field(default_factory=lambda: {
        "minimal": 0,
        "corporate": 0,
        "neon": 0,
        "dark": 0
    })


# -------------------------------------------------------------------
# Intent Assessment (Structured Understanding)
# -------------------------------------------------------------------

@dataclass
class IntentAssessment:
    dominant_goal: str
    confidence_level: str
    summary: str
    signal_profile: UserSignalProfile

    def explain(self) -> str:
        return (
            f"Dominant goal: {self.dominant_goal}\n"
            f"Confidence level: {self.confidence_level}\n"
            f"Summary: {self.summary}"
        )


# -------------------------------------------------------------------
# SaaS Pattern Recommendation
# -------------------------------------------------------------------

@dataclass
class PatternRecommendation:
    pattern_id: str
    rationale: str
    strengths: List[str]
    risks: List[str]
    alternatives: List[str]

    def brief(self) -> str:
        return (
            f"Pattern: {self.pattern_id}\n"
            f"Why it fits: {self.rationale}\n"
            f"Strengths: {', '.join(self.strengths)}\n"
            f"Risks: {', '.join(self.risks)}\n"
            f"Alternatives: {', '.join(self.alternatives)}"
        )


# -------------------------------------------------------------------
# Build Plan (What INFRA Proposes — Not Executes)
# -------------------------------------------------------------------

@dataclass
class BuildPlan:
    project_name: str
    site_type: str
    stack_profile: str
    design_system: str
    pages: List[str]
    recommended_patterns: List[PatternRecommendation]
    notes: Optional[str] = None

    def summary(self) -> str:
        return (
            f"Project: {self.project_name}\n"
            f"Type: {self.site_type}\n"
            f"Stack: {self.stack_profile}\n"
            f"Design: {self.design_system}\n"
            f"Pages: {', '.join(self.pages)}"
        )


# -------------------------------------------------------------------
# Confirmation Gate (Safety Lock)
# -------------------------------------------------------------------

@dataclass
class ConfirmationState:
    required_phrase: str = "CONFIRM INFRA BUILD"
    confirmed: bool = False

    def check(self, user_input: str) -> bool:
        self.confirmed = user_input.strip() == self.required_phrase
        return self.confirmed


# -------------------------------------------------------------------
# INFRA Session State (Single Run Memory)
# -------------------------------------------------------------------

@dataclass
class InfraSession:
    persona: Persona
    intent: Optional[IntentAssessment] = None
    build_plan: Optional[BuildPlan] = None
    confirmation: ConfirmationState = field(default_factory=ConfirmationState)

    def ready_to_build(self) -> bool:
        return self.confirmation.confirmed and self.build_plan is not None
