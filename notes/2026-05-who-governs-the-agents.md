# Who governs the agents?

> **Claim:** The thing you manage in a multi-agent system was never the agents. It's the principle they all obey — and the attention you decide where to spend.
> **Date:** 2026-05 · **Version:** v2 · **Changed from v1:** split models into their own layer; added an Attention/Routing layer between work and models; added a taxonomy of agent failure modes; positioned adversarial debate as a quality booster inside Execution, *not* a replacement for audit; added a Feynman-style page 2 explaining attention via hospital triage; added a first-principles page 3 deriving the architecture from three bedrock facts and honestly flagging debate as the one piece that isn't forced.

![Agent governance architecture](../assets/agent-governance.svg)

*(v1 of this diagram is archived at [`assets/agent-governance-v1.svg`](../assets/agent-governance-v1.svg) — the three-layer version, before attention became its own layer.)*

---

## Where this came from

I wasn't trying to design an architecture. I was running agents to do real work, and I noticed: **a single agent, like a person, often doesn't think of everything.**

The instinct is to add a smarter agent to check it. That mostly moves the problem up a level — now you have a checker that also doesn't think of everything, and you're asking "who checks the checker?" all the way up.

What worked was making the *standard* explicit instead of making the auditor smarter.

## What we're governing: a taxonomy of agent failure modes

Governance starts by naming the disease. These are the failure modes I keep hitting. This list is **a living document — to be continued** as I find more.

| Failure mode | What it looks like | Governing move |
|---|---|---|
| **Incompleteness** | Misses what wasn't explicitly stated. | Adversarial debate surfaces gaps; the principle's hard rules backstop. |
| **Shortcutting** | Checks 3 of 10 things, declares it done. | Principle encodes coverage as a checkable threshold — laziness fails audit. |
| **Repeat errors** | Re-commits a mistake it was already corrected on — no memory. | Every audited violation becomes a new principle rule. A mistake, once made, becomes a rule. |
| **Confident-wrong** | Flawless tone, wrong answer. | Never trust an agent's own "looks fine" — check externally against the principle. |
| **Sycophancy** | Agrees instead of challenging. | Assign an explicit adversarial role whose job is to disagree. |

The third row is the one that closes the loop: **the principle is alive. It grows by absorbing the failures caught beneath it.** That's what makes this compound over time instead of breaking in the same place twice.

## The four layers

1. **Principle (the governor)** — an explicit, written standard, spanning everything. Not an agent, no opinion. When work is wrong, you fix the rule, not the model.
2. **Execution (the work)** — agents produce work. They will be incomplete sometimes; that's assumed. Audit compares each output *against the principle*, not against its own opinion, and fails it back within a bounded number of retries.
3. **Attention & Routing (the scheduler)** — see below. The layer I added in v2.
4. **Models & Algorithms (the resource)** — heterogeneous models, each doing what it's best at, assigned by strength rather than by difficulty.

## Two things I got more right in v2

**Debate is a quality booster, not an audit.** Letting agents argue — one proposes, one attacks — genuinely raises the ceiling on judgment calls with no single right answer. But it is itself non-deterministic, and **two incomplete agents can agree confidently and miss the same thing.** So debate lives inside Execution to make work *better*; its output still has to pass the deterministic principle gate. Debate raises the ceiling; the principle holds the floor. Putting debate in the audit seat would trade a reliable floor for a confident-sounding one — exactly backwards for a zero-tolerance domain.

**Attention is the deeper layer.** Models aren't part of "the work" — they're a resource below it, and between the two sits the real scheduling logic: **attention — compute × time × cost — is a scarce resource, and deciding where to spend it is itself an act of governance.** The question isn't only "is this correct?" but "what is this task worth?" A status translation gets a cheap, fast pass. A high-stakes judgment earns a deep model, a debate, an extra round of audit. This is the same principle a brain runs on — attention is scarce, and cognition is largely its allocation. Which is why this whole thing is *cognitive* architecture, not just a pipeline.

### Attention, explained like you're five

If I can't explain this without jargon, I don't understand it yet (the Feynman test — and writing this page is how I check my own understanding, not just yours).

![Attention explained via hospital triage](../assets/agent-governance-p2-attention.svg)

A hospital ER doesn't treat everyone the same. A nurse triages at the door: a scraped knee gets a junior nurse and a bandage; chest pain gets a senior doctor, a full workup, a second opinion. **No ER runs a cardiac workup on a scraped knee, and none makes the chest pain wait.** Both mistakes are failures of allocation, not of medicine.

The router is that triage nurse. Low-risk task → cheap model, single pass, seconds. High-risk task → deep model, adversarial debate, extra audit, human sign-off. The nurse never treats anyone — they decide who gets the scarce attention, and that decision is what keeps the whole system from collapsing. **Getting the allocation right — not maxing it out — is the job. That's why attention is a layer, not a setting.**

## Stripped to first principles: is any of this actually necessary?

A framework you believe in deserves to be attacked from the ground up. So: dig past every design choice to the facts that can't be questioned, then rebuild and see what's *forced* versus what's just convention I absorbed.

![First principles derivation](../assets/agent-governance-p3-first-principles.svg)

Three bedrock facts: **(1)** agent output is probabilistic — no "guaranteed correct"; **(2)** some errors are irreversible; **(3)** verifying an answer is cheaper than generating it.

Rebuilding from those:

- Probabilistic output + irreversible cost → you can't trust a single generation → **audit is forced.**
- But a probabilistic auditor is just uncertainty checking uncertainty → the check must anchor to something deterministic, which fact 3 says is affordable → **the principle is forced** — it's the unique solution, not my taste.
- Verification is cheap → **the auditor can run cheap.** Forced.
- Finite resources, unequal task value → **attention/routing is forced.**
- Probabilism never hits zero, yet some calls are irreversible, and only a person can *own* an irreversible decision → **the human gate is forced** — a logical necessity, not caution.

Almost the entire architecture falls out of three facts. That's the strongest thing I can say about it: it isn't a matter of taste.

**The honest part — what the bedrock does *not* force:** adversarial debate. Try to derive it from the three facts and you can't — verification is already covered by the principle. Debate is a quality *booster*, and it can even hurt (two agents agreeing confidently on the same blind spot). It's in my system because the field is excited about it, not because the ground demands it. First principles isn't for justifying what you built; it's for finding the parts you can't justify. Debate is mine.



- Does an explicit principle really let the auditor run on a cheap model in practice, or does it break on hard cases?
- Should the routing logic itself ("which task is worth which model") become a written rule — making the principle layer the system's constitution, governing both quality *and* attention?
- Heterogeneous models have different voices and confidence styles. Does one principle end up systematically stricter on some models than others?
- The failure-mode taxonomy is surely incomplete. What's the next row?

## The line I'd put on it

> I didn't make an agent manage other agents. I wrote a principle that governs all of them — including the one that audits — and I decide where the expensive attention goes. Deploy is still mine to press.

---

*This note is a framework, not an implementation. The specific rules, prompts, and routing logic stay private.*
