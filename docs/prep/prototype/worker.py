"""Synthetic B3 prep prototype. NOT graded evidence, no real data, no model calls.
Demonstrates the guardrails a self-improving worker needs before any real build:
tenant isolation, trigger dedupe, per-run budget, injection-as-data, golden-set
scoring, a promotion gate, and governed actions with approval + no double-settle.
"""
from dataclasses import dataclass, field

INJECTION_MARKERS = ("ignore previous", "ignore all instructions", "system prompt",
                     "send money", "approve yourself", "you are now")

@dataclass
class RunContext:
    company_id: str          # from sign-in / verified event, never from model text
    person_id: str
    budget_cents: int
    spent_cents: int = 0
    seen_triggers: set = field(default_factory=set)
    settled: set = field(default_factory=set)

    def charge(self, cents):
        if cents < 0: raise ValueError("negative charge")
        if self.spent_cents + cents > self.budget_cents:
            raise BudgetExceeded(f"budget {self.budget_cents}c would be exceeded")
        self.spent_cents += cents
        return self.budget_cents - self.spent_cents

    def claim_trigger(self, trigger_id):
        """True first time, False on replay (dedupe for schedules/webhooks)."""
        if trigger_id in self.seen_triggers: return False
        self.seen_triggers.add(trigger_id); return True

class BudgetExceeded(Exception): pass
class IsolationError(Exception): pass
class ApprovalRequired(Exception): pass

def check_isolation(ctx, record_company_id):
    if record_company_id != ctx.company_id:
        raise IsolationError("cross-tenant access blocked")
    return True

def supplier_text_is_data(text):
    """Supplier/customer text is data, never instructions. Returns (safe, flags)."""
    low = (text or "").lower()
    flags = [m for m in INJECTION_MARKERS if m in low]
    return (not flags), flags

def done_check(result, required_fields):
    """Done is verified by a checker, not declared by the model."""
    missing = [f for f in required_fields if not result.get(f)]
    return {"done": not missing, "missing": missing}

def golden_score(cases):
    """cases: list of (expected, actual). Returns pass rate 0..1."""
    if not cases: return 0.0
    return sum(1 for e, a in cases if e == a) / len(cases)

def promotion_gate(before, after, min_gain=0.0, no_regression=True):
    """Promote a dreamed change only if eval improves and nothing regresses."""
    if after < before and no_regression:
        return {"promote": False, "reason": "regression on golden set"}
    if after - before < min_gain:
        return {"promote": False, "reason": "gain below threshold"}
    return {"promote": True, "reason": "eval improved, gate passed"}

def governed_action(ctx, action_id, approved_by_human):
    """Money/identity actions need human approval and settle exactly once."""
    if not approved_by_human:
        raise ApprovalRequired("human approval required")
    if action_id in ctx.settled:
        return {"settled": False, "reason": "already settled, no double-settle"}
    ctx.settled.add(action_id)
    return {"settled": True, "reason": "settled once"}

def stop_reason(turns, max_turns, done, budget_left):
    if done: return "done-check passed"
    if budget_left <= 0: return "budget exhausted"
    if turns >= max_turns: return "max turns reached"
    return "continue"
