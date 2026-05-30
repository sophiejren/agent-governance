"""
router.py — Attention & Routing. The scheduler.

Attention — compute x time x cost — is a scarce resource. This layer answers
the question that comes BEFORE "is it correct?": *what is this task worth?*

A cheap, low-risk task gets a fast model and no debate. A high-stakes task
earns a deep model, an adversarial debate round, and extra scrutiny. Deciding
where to spend attention is itself an act of governance — not a performance
tweak bolted on afterward.

The risk-assessment itself is a slot. How you score a task's worth is your
content; that scoring being the pivot of the system is the structure.
"""

from __future__ import annotations
from dataclasses import dataclass


@dataclass
class Budget:
    """How much attention a task has earned."""
    model: str          # which resource tier to use
    use_debate: bool    # is this worth an adversarial round?
    max_revisions: int  # how many redo attempts it's worth


class Router:
    """Allocates attention to a task based on what it's worth."""

    def assess(self, task) -> float:
        """
        Return a task's worth/risk in [0, 1].

        >>> EMPTY by design. <<<
        This is your content. Real scoring might weigh: blast radius if wrong,
        reversibility, regulatory exposure, dollar value. Here we return a
        neutral mid value so the skeleton runs.
        """
        return 0.5

    def route(self, task) -> Budget:
        """Turn worth into a concrete attention budget."""
        worth = self.assess(task)
        if worth >= 0.7:
            return Budget(model="model-A:reasoning", use_debate=True, max_revisions=4)
        if worth >= 0.3:
            return Budget(model="model-C:generation", use_debate=False, max_revisions=3)
        return Budget(model="model-B:cheap", use_debate=False, max_revisions=1)
