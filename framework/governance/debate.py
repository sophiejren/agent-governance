"""
debate.py — Adversarial debate. A quality booster inside Execution.

One agent proposes, another argues against it, and the work is revised in light
of the critique. This raises the quality CEILING on judgment calls that have no
single right answer.

What it is NOT: an audit. Debate is non-deterministic, and two incomplete
agents can agree confidently and miss the same thing. So debate makes work
*better*, but its output STILL passes the deterministic principle gate
afterward. Ceiling vs. floor: debate raises the ceiling, the principle holds
the floor. Never let debate sit in the audit seat.
"""

from __future__ import annotations
from .agents import Executor


class Debate:
    """An optional adversarial round. Improves work; does not certify it."""

    def __init__(self, proposer: Executor, critic: Executor, rounds: int = 1):
        self.proposer = proposer
        self.critic = critic
        self.rounds = rounds

    def run(self, task):
        """
        Propose -> critique -> revise, for N rounds. Returns improved work.

        >>> The critic's model call is an EMPTY slot. <<<
        Here the critic returns a generic challenge so the skeleton runs. Wire
        in a real opposing-view prompt for genuine adversarial pressure.
        """
        work = self.proposer.run(task)
        for _ in range(self.rounds):
            critique = self._critique(work)          # slot: real opposing view
            work = self.proposer.run(task, feedback=[critique])
        return work

    def _critique(self, work) -> str:
        # Placeholder critique. Replace with a real adversarial model call.
        return "challenge: what did this miss or assume?"
