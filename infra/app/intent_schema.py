"""
INFRA INTENT SCHEMA
------------------
Reads operator input, scores intent signals, and produces
a structured understanding without assumptions.

Rules:
- Never guess
- Always explain reasoning
- Multiple interpretations > single answer
- Human authority is final
"""

from typing import List
from models import UserSignalProfile, IntentAssessment


class IntentSchema:
    """
    Scores user intent based on CLI responses.
    """

    def __init__(self):
        self.profile = UserSignalProfile()

    # ------------------------------------------------------------
    # Signal Scoring Helpers
    # ------------------------------------------------------------

    def score_urgency(self, value: str):
        if value == "high":
            self.profile.urgency["high"] += 2
        elif value == "medium":
            self.profile.urgency["medium"] += 2
        else:
            self.profile.urgency["low"] += 2

    def score_technical_depth(self, value: str):
        if value == "technical":
            self.profile.technical_depth["technical"] += 2
        elif value == "mixed":
            self.profile.technical_depth["mixed"] += 2
        else:
            self.profile.technical_depth["non_technical"] += 2

    def score_primary_goal(self, value: str):
        if value == "revenue":
            self.profile.primary_goal["revenue"] += 2
        elif value == "internal_ops":
            self.profile.primary_goal["internal_ops"] += 2
        else:
            self.profile.primary_goal["credibility"] += 2

    def score_risk_profile(self, value: str):
        if value == "aggressive":
            self.profile.risk_profile["aggressive"] += 2
        elif value == "balanced":
            self.profile.risk_profile["balanced"] += 2
        else:
            self.profile.risk_profile["safe"] += 2

    def score_design_bias(self, value: str):
        if value in self.profile.design_bias:
            self.profile.design_bias[value] += 2

    # ------------------------------------------------------------
    # Interpretation Logic
    # ------------------------------------------------------------

    def _dominant(self, category: dict) -> str:
        return max(category, key=category.get)

    def _confidence_level(self) -> str:
        """
        Confidence is inferred by signal consistency.
        """
        variance = sum(
            abs(v - max(category.values()))
            for category in [
                self.profile.urgency,
                self.profile.technical_depth,
                self.profile.primary_goal,
                self.profile.risk_profile,
                self.profile.design_bias,
            ]
            for v in category.values()
        )

        if variance < 4:
            return "high"
        elif variance < 8:
            return "medium"
        return "low"

    # ------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------

    def assess(self) -> IntentAssessment:
        dominant_goal = self._dominant(self.profile.primary_goal)
        confidence = self._confidence_level()

        summary = (
            "Intent assessment based on your responses. "
            "This reflects likelihoods, not assumptions."
        )

        return IntentAssessment(
            dominant_goal=dominant_goal,
            confidence_level=confidence,
            summary=summary,
            signal_profile=self.profile
        )
