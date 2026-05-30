"""
demo.py — A runnable end-to-end example (v2).

Shows the full four-layer loop: attention routing -> execution (with an
adversarial debate round on high-worth tasks) -> audit against a principle ->
bounded fail-back -> human gate.

The principle here is a TOY (two trivial rules) — a placeholder for YOUR real
one. Run it:

    python -m examples.demo
"""

from governance import (
    Principle, Executor, Auditor, Router, Budget, governed_run,
)


# --- YOUR CONTENT: a real principle replaces this toy one --------------------
class ToyPrinciple(Principle):
    name = "toy-principle"
    version = "v1"

    def rules(self):
        def must_have_summary(work):
            return None if work.get("summary") else "missing: summary"

        def summary_not_empty(work):
            s = work.get("summary") or ""
            return None if len(s.strip()) >= 10 else "summary too short"

        return [must_have_summary, summary_not_empty]


# A toy executor that "learns" from feedback, to show fail-back.
class ToyExecutor(Executor):
    def run(self, task, feedback=None):
        feedback = feedback or []
        if not feedback:
            return {"task": task}  # first attempt: incomplete -> triggers redo
        return {"task": task, "summary": f"A complete summary of: {task}", "by": self.model}


# A toy router that treats this demo task as high-worth (earns debate + deep model).
class ToyRouter(Router):
    def assess(self, task):
        return 0.9  # high stakes -> Budget(deep model, debate on, more retries)


def human_gate(work) -> bool:
    print(f"  [human gate] reviewing: {work.get('summary')!r} -> approving")
    return True


def main():
    principle = ToyPrinciple()
    auditor = Auditor(principle, model="model-B:cheap")
    router = ToyRouter()

    outcome = governed_run(
        task="explain the governance loop",
        auditor=auditor,
        router=router,
        proposer=ToyExecutor(),
        critic=ToyExecutor(),   # the adversarial voice in debate
        human_gate=human_gate,
    )

    b: Budget = outcome.budget
    print(f"\nattention budget : model={b.model}, debate={b.use_debate}, max_revisions={b.max_revisions}")
    print(f"status           : {outcome.status}")
    print(f"attempts         : {outcome.attempts}")
    print(f"complies         : {outcome.last_verdict.passed}")
    print(f"work             : {outcome.work}")


if __name__ == "__main__":
    main()
