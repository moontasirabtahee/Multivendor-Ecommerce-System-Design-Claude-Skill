# Changelog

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
