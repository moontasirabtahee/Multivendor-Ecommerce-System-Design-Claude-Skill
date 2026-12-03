# Build handoff (Stage L)

The design is only useful if the code obeys it. This stage turns decided ADRs into two things the coding work will follow: a build plan, and architecture rules in the project's `CLAUDE.md`. It runs **once per milestone**, so coding starts after Milestone 1's decisions rather than after the whole design.

## Entry conditions (per milestone)

- Every decision the milestone needs is closed (`Selected by user`, `User-authorised recommendation`, or `Deferred by user` with the work moved out of the milestone).
- `validate_dossier.py` reports zero errors.
- A focused review of the milestone's ADRs by `independent-architecture-reviewer` (or a labelled self-review if the agent is missing) shows no unresolved `Critical` finding.
- The *Decided for you* digest for the milestone has been shown to the user.
- Until the full Stage K review is done, head the plan `Provisional — decisions outstanding` and list the open later decisions.

## Output 1 — `project-workspace/architecture/build-plan.md`

Use `templates/build-plan.md`. Rules:

- **Build from decided ADRs only.** Every milestone cites the ADR and requirement IDs (`ADR-…`, `FR-…`, `NFR-…`) it implements. Proposals and assumptions never become build tasks.
- **Walking skeleton first.** Milestone 1 is the thinnest end-to-end path: one seller lists one product, one customer buys it, the seller is notified. It runs on the chosen architecture style and data stores, so the core decisions are proven early.
- **Then grow by marketplace case.** Order the later milestones so the twelve correctness cases arrive deliberately (multi-seller order, reservation, payment states, partial refund, settlement, webhook idempotency…). Each milestone names the cases it covers.
- **Acceptance tests come from fit criteria.** Each milestone's "done when" is taken from the requirements' fit criteria and the quality scenarios, not invented.
- **Plan one milestone ahead.** Detail only the current milestone; list later milestones by name and the decisions they will need.
- **Blocked work is visible.** Anything that depends on a `Deferred by user` or `Awaiting user choice` decision is listed under *Blocked*, with the decision ID, and is never scheduled.

## Output 2 — architecture rules in the project's `CLAUDE.md`

Coding sessions read `CLAUDE.md` automatically, so this is how the decisions reach the code.

- **Never overwrite** existing `CLAUDE.md` content. Add or replace only one section: `## Architecture rules (from approved ADRs)`.
- **Show the user the exact text and wait for approval** before writing it.
- Keep it short and imperative (aim for under 60 lines). Point to the dossier for the reasons instead of copying them.
- Include:
  0. One line stating the strategy and the ranked priorities (P1–P3), so coding trade-offs follow the same order as design trade-offs.
  1. The chosen stack and style, each with its ADR ID (e.g. "Modular monolith, one deployable — ADR-004").
  2. Module boundaries and data ownership ("Only the Inventory module writes stock tables; others call its API").
  3. Non-negotiable marketplace rules (idempotency keys on state-changing calls, server-side seller scoping on every query, money in integer minor units, and so on), but only those backed by an ADR or requirement.
  4. Forbidden shortcuts that would break a decision (e.g. cross-module database writes, client-trusted seller IDs).
  5. **The stop rule:** "If a task needs a choice that no ADR covers: if it is a one-way door, or no standing delegation is active, stop and ask the user. Otherwise decide it under the delegation and record an ADR before writing the code. Never decide it only in code. Use the multivendor-ecommerce-architecture skill to record it."
  6. Where the dossier lives (`project-workspace/architecture/`).

## Keeping design and code in step

- When implementation exposes a missing or wrong decision, return to the decision workflow: new ADR, register, validator. Then update the build plan and the `CLAUDE.md` rules in the same change.
- When an ADR is superseded, update or remove every `CLAUDE.md` rule that cites it.
- Record the handoff, and every later change to the rules, in `change-log.md`.
