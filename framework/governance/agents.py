"""
agents.py — Execution and Audit.

Two roles:
  - Executor: does the work. May be backed by any model. Will, like a person,
    sometimes not think of everything — that's assumed, not feared.
  - Auditor: checks the executor's output AGAINST the principle. Crucially, it
    does not judge with its own opinion — it asks the principle. That's why it
    can run on a cheap model (or, here, no model at all).

Model calls are left as empty slots. Wire in whatever model you want — and note
that different roles can use different models (assign by strength, not by
difficulty). That routing is your content; the structure is what's provided.
"""

from __future__ import annotations
from .principle import Principle, Verdict


class Executor:
    """Produces work. Backed by a model of your choosing."""

    def __init__(self, model: str = "model-A:reasoning"):
        self.model = model  # slot: which model does this role use?

    def run(self, task, feedback: list[str] | None = None):
        """
        Produce output for `task`. If `feedback` is present, this is a redo —
        the prior attempt failed audit and these are the violations to fix.

        >>> EMPTY by design. <<<
        Wire in your model call here. Returning the task echo so the skeleton
        runs end-to-end out of the box.
        """
        # Example shape (pseudo):
        #   prompt = build_prompt(task, feedback)
        #   return call_model(self.model, prompt)
        return {"task": task, "addressed": list(feedback or []), "by": self.model}


class Auditor:
    """Checks work against the principle. Holds no opinion of its own."""

    def __init__(self, principle: Principle, model: str | None = "model-B:cheap"):
        self.principle = principle
        self.model = model  # often the CHEAP model — the rule holds the intelligence

    def review(self, work) -> Verdict:
        """Delegate the judgment entirely to the principle."""
        return self.principle.check(work)
