"""
INFRA PATTERN ATLAS
-------------------
Curated, reusable design & product patterns distilled
from best-in-class SaaS and internal tools.

Rules:
- Patterns explain WHY things work
- Patterns never force decisions
- Patterns always include alternatives
- Patterns are advisory, not executable
"""

from typing import Dict, List
from models import PatternRecommendation


class PatternAtlas:
    """
    Holds architectural and UX patterns derived from
    successful software products.
    """

    def __init__(self):
        self.patterns: Dict[str, Dict] = self._load_patterns()

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def recommend(self, pattern_id: str) -> PatternRecommendation:
        data = self.patterns.get(pattern_id)

        if not data:
            return PatternRecommendation(
                pattern_id="unknown",
                rationale="Pattern not found. Consider a custom approach.",
                strengths=[],
                risks=[],
                alternatives=[]
            )

        return PatternRecommendation(
            pattern_id=pattern_id,
            rationale=data["rationale"],
            strengths=data["strengths"],
            risks=data["risks"],
            alternatives=data["alternatives"]
        )

    def list_available_patterns(self) -> List[str]:
        return list(self.patterns.keys())

    # ------------------------------------------------------------------
    # Internal Pattern Library
    # ------------------------------------------------------------------

    def _load_patterns(self) -> Dict[str, Dict]:
        """
        Patterns are intentionally opinionated but non-binding.
        """

        return {

            # ----------------------------------------------------------
            # Conversion & Trust
            # ----------------------------------------------------------

            "hero_cta": {
                "rationale": (
                    "Clear hero sections reduce cognitive load and guide "
                    "users toward a primary action immediately."
                ),
                "strengths": [
                    "Fast clarity",
                    "High conversion",
                    "Works well for landing pages"
                ],
                "risks": [
                    "Can feel generic",
                    "Overused in saturated markets"
                ],
                "alternatives": [
                    "narrative_scroll",
                    "product_first"
                ]
            },

            "social_proof": {
                "rationale": (
                    "Users trust systems more when they see adoption, "
                    "testimonials, or recognizable signals."
                ),
                "strengths": [
                    "Builds credibility quickly",
                    "Reduces buyer hesitation"
                ],
                "risks": [
                    "Backfires if exaggerated",
                    "Requires authenticity"
                ],
                "alternatives": [
                    "case_studies",
                    "metrics_only"
                ]
            },

            # ----------------------------------------------------------
            # Onboarding & Activation
            # ----------------------------------------------------------

            "progressive_onboarding": {
                "rationale": (
                    "Gradual onboarding prevents overwhelm and increases "
                    "completion rates."
                ),
                "strengths": [
                    "Low friction",
                    "Scales to complex tools"
                ],
                "risks": [
                    "Can hide power features",
                    "Requires good defaults"
                ],
                "alternatives": [
                    "guided_tour",
                    "single_page_intro"
                ]
            },

            "guided_tour": {
                "rationale": (
                    "Explicit walkthroughs help non-technical users "
                    "understand systems quickly."
                ),
                "strengths": [
                    "High clarity",
                    "Good for internal tools"
                ],
                "risks": [
                    "Users may skip",
                    "Maintenance overhead"
                ],
                "alternatives": [
                    "progressive_onboarding",
                    "video_walkthrough"
                ]
            },

            # ----------------------------------------------------------
            # Layout & Structure
            # ----------------------------------------------------------

            "dashboard_layout": {
                "rationale": (
                    "Centralized dashboards give operators visibility "
                    "and control in one place."
                ),
                "strengths": [
                    "Operational clarity",
                    "Scales with features"
                ],
                "risks": [
                    "Can become cluttered",
                    "Requires information hierarchy"
                ],
                "alternatives": [
                    "multi_page_sections",
                    "command_palette"
                ]
            },

            "single_purpose_page": {
                "rationale": (
                    "Focused pages outperform complex layouts when the goal "
                    "is one specific action."
                ),
                "strengths": [
                    "High focus",
                    "Simple to maintain"
                ],
                "risks": [
                    "Limited flexibility",
                    "May require multiple pages later"
                ],
                "alternatives": [
                    "modular_sections",
                    "tabbed_interface"
                ]
            },

            # ----------------------------------------------------------
            # Design Language
            # ----------------------------------------------------------

            "neon_tech_aesthetic": {
                "rationale": (
                    "High-contrast neon themes signal innovation, power, "
                    "and technical authority."
                ),
                "strengths": [
                    "Memorable",
                    "Strong brand identity"
                ],
                "risks": [
                    "Accessibility concerns",
                    "Can feel aggressive to conservative audiences"
                ],
                "alternatives": [
                    "dark_minimal",
                    "corporate_clean"
                ]
            },

            "corporate_clean": {
                "rationale": (
                    "Neutral design builds trust with banks, grants, "
                    "and enterprise partners."
                ),
                "strengths": [
                    "Professional",
                    "Broad appeal"
                ],
                "risks": [
                    "Low differentiation",
                    "Can feel bland"
                ],
                "alternatives": [
                    "editorial",
                    "dark_minimal"
                ]
            }
        }
