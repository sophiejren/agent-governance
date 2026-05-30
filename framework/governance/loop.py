"""
loop.py — The governance loop (v2).

Wires the layers into the full flow:

    route (attention) -> execute (+ optional debate) -> audit (vs principle)
        -> pass? -> human gate -> deploy
                 -> fail -> redo (bounded by the attention budget) -^

Non-negotiables encoded here:
  1. Attention first. The router decides what the task is worth BEFORE any work
     happens — which model, whether to debate, how many retries it earns.
  2. Bounded revisions. The redo cap comes from the attention budget. Work that
     can't pass escalates to a human; it never spins forever.
  3. Debate boosts, the principle certifies. A debate round (if the budget
     grants one) improves the work, but its output still passes the
     deterministic audit. Debate never replaces the principle gate.
  4. A human gate before deploy. Without one, the loop stops at
     "ready_for_human" and refuses to auto-deploy.
"""

from __future__ import annotations
from dataclasses import dataclass
from .agents import Executor, Auditor
from .principle import Verdict
from .router import Router
from .debate import Debate


@dataclass
class Outcome:
    status: str            # deployed | held_by_human | ready_for_human | escalated
    work: object
    attempts: int
    last_verdict: Verdict
    budget: object = None


def governed_run(
    task,
    auditor: Auditor,
    router: Router | None = None,
    proposer: Executor | None = None,
    critic: Executor | None = None,
    human_gate=None,
) -> Outcome:
    """
    Run a task through the full governance loop.

    Attention is allocated first (router), then work is produced (with a debate
    round if the budget grants one), then audited against the principle, with
    bounded fail-back, then offered to the human gate.
    """
    router = router or Router()
    proposer = proposer or Executor()

    # 1. Attention: decide what the task is worth, before doing anything.
    budget = router.route(task)
    proposer.model = budget.model

    feedback: list[str] = []
    verdict = Verdict(complies=False)
    work = None

    for attempt in range(1, budget.max_revisions + 1):
        # 2. Execute — with an adversarial debate round if the budget grants it.
        if budget.use_debate and critic is not None and not feedback:
            work = Debate(proposer, critic).run(task)
        else:
            work = proposer.run(task, feedback)

        # 3. Audit against the principle (NOT against debate consensus).
        verdict = auditor.review(work)
        if verdict.passed:
            break
        feedback = verdict.violations
    else:
        return Outcome("escalated", work, budget.max_revisions, verdict, budget)

    # 4. Human gate — never straight to deploy.
    if human_gate is None:
        return Outcome("ready_for_human", work, attempt, verdict, budget)
    if human_gate(work):
        return Outcome("deployed", work, attempt, verdict, budget)
    return Outcome("held_by_human", work, attempt, verdict, budget)
