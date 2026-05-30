"""
principle.py — The governor.

A Principle is an explicit, written standard. It is NOT an agent and has no
opinions of its own. It answers exactly one question about a piece of work:
does this comply, yes or no, and if not, why.

This file ships the *mechanism*. The actual rules are intentionally empty —
you subclass Principle and fill in your own. The whole point of the pattern is
that when something is wrong, you fix the rule here, not the model.
"""

from __future__ import annotations
from dataclasses import dataclass, field


@dataclass
class Verdict:
    """The result of checking one piece of work against the principle."""
    complies: bool
    violations: list[str] = field(default_factory=list)

    @property
    def passed(self) -> bool:
        return self.complies and not self.violations


class Principle:
    """
    Base class for a governing standard.

    Subclass this and implement `rules`. Each rule is a callable that takes the
    work and returns either None (compliant) or a short string describing the
    violation. Keep rules explicit and readable — they are the asset.
    """

    name: str = "unnamed-principle"
    version: str = "v0"

    def rules(self) -> list:
        """
        Return a list of rule callables: (work) -> str | None.

        >>> EMPTY by design. <<<
        This is the slot you fill in. Example of the shape (not real rules):

            def _must_cite_source(work):
                return None if work.get("source") else "missing source"

            return [_must_cite_source]
        """
        raise NotImplementedError(
            "Define your own rules by subclassing Principle. "
            "The mechanism is provided; the content is yours."
        )

    def check(self, work) -> Verdict:
        """Run every rule against the work. Pure, deterministic, no model calls."""
        violations = [msg for rule in self.rules() if (msg := rule(work)) is not None]
        return Verdict(complies=not violations, violations=violations)
