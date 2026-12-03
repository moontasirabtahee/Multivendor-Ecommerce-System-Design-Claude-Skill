# Changelog

## v3.3.0 — 2026-12-03

Fewer questions, faster start, design that grows with the build.

- **Autopilot mode.** Claude asks only one-way-door decisions (hard or costly to reverse: business model, architecture style, database category, payments, identity, hosting, costly targets) and decides two-way doors and details itself under a standing delegation (`SD-01`) that the user grants. Each such decision gets an ADR saying "Decided by Claude under SD-01", the reason and how to reverse it, and appears in a *Decided for you* digest the user can overrule.
- **Three-question kickoff.** What, team and deadline, and mode, in one message. Claude then drafts the assumptions and the strategy (including a proposed priority ranking) for the user to approve or correct in one reply, instead of interviewing field by field.
- **Just-in-time decisions.** Each decision has *Needed by* (a milestone or trigger). Only the current milestone's decisions are shown and asked; the rest wait.
- **Milestone handoff.** Stage L runs per milestone, so coding starts after Milestone 1's decisions; the full Stage K review is still required before the baseline is approved.
- **Validator:** new `DELEGATION` check. A decision Claude made must be a two-way door, not Foundational, made after the strategy was approved, under a delegation recorded as Active.
- Templates: ADR gains `Reversibility` and `Needed by`; project state gains *Standing delegations*, *Decided for you* and `Current milestone`.
- Acceptance tests T33–T37 added; T01, T25, T28 and T31 updated.

## v3.2.1 — 2026-12-03

- Added `examples/handmade-furniture-marketplace/`: a fictional worked example (strategy, seven ADRs, requirements, capacity model, provisional build plan) that passes `validate_dossier.py` with no errors.
- README: one-line summary, quick start at the top, example section, changelog link.

## v3.2.0 — first public release

**Design a multi-vendor marketplace architecture with Claude, one explained decision at a time.**

- **Progressive disclosure:** a lean `SKILL.md` controller with 11 reference files loaded only when needed, and 13 dossier templates.
- **Strategy first, tactics second:** you approve an architecture strategy (goals, ranked priorities P1–P3, principles); every later decision is scored against it.
- **You decide; Claude informs:** each material decision is explained with options and trade-offs and recorded as an ADR in your own words. No silent defaults.
- **Guided and Fast modes** with a decision budget: about 10–15 key decisions asked one at a time; small settings arrive as batches of proposed defaults.
- **A–L task list**, saved in `project-state.md`, so the next session resumes where you stopped.
- **Build handoff (Stage L):** a build plan (walking skeleton first) and proposed architecture rules for your project's `CLAUDE.md`, with a stop rule for undecided choices.
- **Scripts (Python standard library, no network):** `validate_dossier.py` checks the dossier against the rules; `capacity_calc.py` produces a reproducible capacity model.
- **Optional architecture team:** six read-only specialist subagents for Claude Code.
- **32 acceptance tests** in `evaluations/`.
