# Example: Oak & Thread — handmade furniture marketplace

> **Fictional example.** The business, the founder and every decision here are invented to show what the skill produces. They are not advice for your project.

A UK marketplace where 40–80 independent workshops sell made-to-order furniture. Two developers, a 16-week launch target, a small budget. The session ran in **Fast** mode and has reached **Stage E (Performance and scale)**.

## What to look at

| File | Why it is interesting |
|---|---|
| [architecture-charter.md](architecture-charter.md) | The approved strategy: goals G-01…G-04, ranked priorities (P1 correctness of money, P2 simplicity, P3 cost) and guiding principles |
| [adrs/ADR-002-architecture-style.md](adrs/ADR-002-architecture-style.md) | A Foundational decision: three options, each scored against the strategy, then the founder's own words |
| [adrs/ADR-003-payments-and-payouts.md](adrs/ADR-003-payments-and-payouts.md) | How split payments across sellers were decided |
| [adrs/ADR-001-marketplace-model.md](adrs/ADR-001-marketplace-model.md) | A decision made before the strategy existed, marked "Pre-strategy" |
| [adrs/ADR-006-operational-defaults-batch-1.md](adrs/ADR-006-operational-defaults-batch-1.md) | A detail batch: eight proposed defaults accepted together, one changed by the founder |
| [adrs/ADR-007-gift-cards.md](adrs/ADR-007-gift-cards.md) | A decision the founder deferred |
| [decision-register.md](decision-register.md) | Every decision, its options and the founder's choice in one table |
| [capacity-cost/capacity-model.md](capacity-cost/capacity-model.md) | Output of `capacity_calc.py`: load and storage with formulas, every input labelled provisional or approved |
| [build-plan.md](build-plan.md) | A provisional build plan: walking skeleton first, blocked work listed against the decisions it waits for |
| [project-state.md](project-state.md) | The A–L task list the next session resumes from |

## What a decision looks like in the conversation

An excerpt (Fast mode) of how ADR-002 was presented:

```text
Claude: Decision 3 of about 12 — Architecture style (Foundational).
        Your strategy ranks P1 correctness of money, P2 simplicity, P3 cost.

        A  Modular monolith   one app, strict internal modules
           P1 +  orders and ledger change in one transaction
           P2 ++ one codebase, one deployment
           P3 +  one small service to run
        B  Microservices      separate services per module
           P1 -  money changes span services   P2 --   P3 -
           Conflicts with your principle 2 ("one deployable app until measured need")
        C  Serverless functions
           P1 0   P2 +/-   P3 +   high provider lock-in

        Which do you choose: A, B, C, or ask for more detail?

Founder: Modular monolith — we are two people, and I want the money to be right.

Claude: Recorded as ADR-002 (Selected by user). Validator: 0 errors.
        Task list: C System foundations ✔. Next: payments and payouts.
```

## Validate it

```bash
python skills/multivendor-ecommerce-architecture/scripts/validate_dossier.py examples/handmade-furniture-marketplace
```

Expected result: `0 error(s), 0 warning(s)`.
