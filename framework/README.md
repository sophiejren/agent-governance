# framework — a runnable governance skeleton (v2)

The *mechanism* from the notes, made runnable. A reference skeleton, not a
product. The structure is provided; the content (your rules, your routing, your
models) is left as slots you fill in.

## Run it

```bash
cd framework
python -m examples.demo
```

No dependencies — pure standard library, Python 3.10+.

## The four layers

| File | Layer | Role | Your slot |
|------|-------|------|-----------|
| `governance/principle.py` | **Governor** | Explicit written standard. Deterministic, no model calls. Certifies work. | `rules()` — your actual rules. Empty by design. |
| `governance/agents.py` | **Work** | Executor produces; Auditor checks output *against the principle*, not its own opinion. | The model call in `Executor.run`; which model each role uses. |
| `governance/debate.py` | **Work (booster)** | Adversarial debate. Raises the quality *ceiling*. Explicitly NOT an audit. | The critic's opposing-view model call. |
| `governance/router.py` | **Scheduler** | Attention/routing. Decides what a task is worth *before* work happens — model tier, whether to debate, retry budget. | `assess()` — how you score a task's worth. |
| `governance/loop.py` | — | Wires it all: route → execute (+debate) → audit → bounded fail-back → human gate → deploy. | `human_gate` — the human in the loop. |

## What the skeleton enforces, on purpose

1. **Attention first.** The router allocates budget before any work happens.
   Spending attention where it's worth it is treated as governance, not a perf
   tweak.
2. **Debate boosts, the principle certifies.** A debate round improves work but
   its output still passes the deterministic audit. Debate raises the ceiling;
   the principle holds the floor. Debate never sits in the audit seat.
3. **Bounded revisions.** The redo cap comes from the attention budget. Work
   that can't pass escalates to a human — never an infinite loop.
4. **A human gate before deploy.** No `human_gate` → the loop stops at
   `ready_for_human` and refuses to auto-deploy.

## What this is NOT

Not my production system. No real rules, prompts, routing logic, or model
choices — those are operational content and stay private. What's here is the
shape anyone can adopt and fill with their own standard.
