# agent-governance

### A cognitive-architecture approach to making many agents trustworthy.

The interesting question in AI right now isn't *"will agents replace people?"* — it's **"how do you make many agents and models cohere into something you can trust?"**

This repo is where I research one slice of that: **governance.** How do you keep a fleet of agents — each of which, like a person, sometimes doesn't think of everything — producing work that meets a standard you can stand behind?

Two things live here:

1. **[`/notes`](notes)** — research notes. One idea per file, dated, versioned, revised in place when I change my mind.
2. **[`/framework`](framework)** — a small, runnable reference implementation of the governance pattern the notes describe. Open mechanism, empty rule slots. You bring your own principle.

---

## The core idea

A single agent often doesn't think of everything. The instinct is to add a smarter agent to check it — but that just moves the problem up a level (*who checks the checker?*). 

The pattern I keep coming back to instead:

```
   Principle  ───────────────────────────┐  the governor: an explicit standard,
       │                                   │  spanning every layer below
       ▼                                   │ governs
   Execution (+ adversarial debate) ─► Audit   audit checks output AGAINST the
       │      debate raises the ceiling,    │   principle, not its own opinion
       │      the principle holds the floor │
       ▼                                    │
   Attention & Routing  ───────────────────┘  what is this task worth? spend
       │   compute × time × cost = scarce       deep models / debate / retries
       ▼                                        only where it's earned
   Models & Algorithms                       each model does what it's best at
       │
       ▼
   Human gate ──► deploy
```

**You don't make an agent manage agents. You write a principle that governs all of them — including the one that audits — and you decide where the expensive attention goes.** The intelligence lives in the rule, not in the auditor (which is why the auditor runs cheap). Debate makes work better but never certifies it. And attention — not correctness alone — is the scarce resource the whole system is really allocating.

Full reasoning: **[Who governs the agents?](notes/2026-05-who-governs-the-agents.md)**

---

## Notes index

| Date | Note | Status |
|------|------|--------|
| 2026-05 | [Who governs the agents?](notes/2026-05-who-governs-the-agents.md) | v2 |

*(newest on top)*

---

## The framework

[`/framework`](framework) is a runnable skeleton — not a product. It encodes the *mechanism* (execution → audit-against-principle → fail-back → human gate) and leaves the *content* (your actual rules, your model choices) as slots you fill in.

```bash
cd framework
python -m examples.demo
```

See [`framework/README.md`](framework/README.md) for what each piece does.

## What's public vs. private — on purpose

I build production systems in a zero-tolerance domain. The split is deliberate and worth stating out loud:

- **Public:** the *mechanism* — how governance is structured, the framework skeleton, the reasoning.
- **Private:** the *content* — specific principle rules, prompts, model-routing logic, anything that's operational know-how.

A note or a code file that feels abstract where you expected specifics — that's the line, held intentionally. Open mechanism, private content is, itself, a governance stance.

---

*Maintained by Sophie Ren · building [matterengine.ai](https://matterengine.ai)*
