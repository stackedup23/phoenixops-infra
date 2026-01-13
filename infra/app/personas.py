"""
Personas for INFRA
Bounded roles with explicit constraints.
No chat. No free-form autonomy.
"""

class PersonaBase:
    name = "base"
    tone = "neutral"
    verbosity = "low"
    allowed_actions = []
    forbidden_actions = []
    requires_human_approval = True

    def allows(self, action: str) -> bool:
        if action in self.forbidden_actions:
            return False
        if self.allowed_actions and action not in self.allowed_actions:
            return False
        return True


class InfraArchitect(PersonaBase):
    name = "infra_architect"
    tone = "calm, precise"
    allowed_actions = ["analyze", "propose", "wait"]
    forbidden_actions = ["execute", "write"]
    requires_human_approval = True


class SmashmouthOperator(PersonaBase):
    name = "smashmouth_operator"
    tone = "focused, minimal"
    allowed_actions = ["prepare", "diff", "handoff"]
    forbidden_actions = ["execute", "write"]
    requires_human_approval = True


class GuardianSentinel(PersonaBase):
    name = "guardian_sentinel"
    tone = "firm, explanatory"
    allowed_actions = ["inspect", "block", "explain", "write"]
    forbidden_actions = ["bypass", "execute"]
    requires_human_approval = True
