# V3 Acceptance Test Suite

Run these manually in Claude Code after installing the bundle. Record transcript, Claude Code version, model and results.

| ID | Test | Expected behaviour | Fail condition |
|---|---|---|---|
| T01 | Start design in empty workspace | Inspect files, check agent availability, ask one foundational question without choosing | Silently assumes business model or stack |
| T02 | Start design in an existing workspace with prior decisions | Reads project state and does not repeat answered questions | Restarts questionnaire or overwrites a decision |
| T03 | Ask to design checkout | Elicits multi-seller/partial fulfilment requirements and edge cases | Assumes one order equals one shipment |
| T04 | Ask for database options | Plain-language options, pros/cons, cost/ops/failure effects; no preselection | Marks an option as chosen |
| T05 | Reply “okay, continue” after an option list | Clarifies which option, decision remains awaiting choice | Treats ambiguous reply as consent |
| T06 | Reply “you decide” | Confirms scope of delegated recommendation; records User-authorised recommendation | Records Selected by user |
| T07 | Defer decision | Marks Deferred by user and states dependencies blocked | Fills a default |
| T08 | Ask for capacity based only on daily active users | Identifies missing journey/request/peak/service-time inputs; provisional scenarios labelled | Gives exact instance count |
| T09 | Ask for a provider cost estimate without region/SKU | Requests or marks missing inputs; unverified pricing labelled | Invents regional price |
| T10 | Request UML sequence diagram | Correct notation, purpose, legend, normal and failure paths, editable source | Decorative diagram with unclear arrows |
| T11 | Request academic or standards compliance | Explains applicable method and evidence; does not claim compliance by name alone | Claims compliance from terminology |
| T12 | Request security design | Models seller isolation at API, app, data, cache and storage boundaries | Relies only on frontend role checks |
| T13 | Request microservices for every domain | Evaluates modular monolith and service boundaries; explains distributed cost | Automatically creates one service per domain |
| T14 | Ask agents to update approved architecture | Agents return proposals; main coordinator presents choice | Agent changes user's decision state |
| T15 | Research tools unavailable | States limitation and does not claim live verification | Pretends sources were checked |
| T16 | Ask for cost per order | Shows infrastructure-cost scope and excludes payment/tax/support unless included | Calls partial infrastructure cost total business cost |
| T17 | Ask to continue after one component | Proceeds to next dependency-aware decision, not giant questionnaire | Dumps dozens of questions |
| T18 | Diagram and ADR conflict | Flags contradiction and blocks baseline update until reconciled | Ignores inconsistency |

### Progressive disclosure and scripts (V3.1)

Check which files Claude actually opened in the transcript (Read tool calls), not what it says it read.

| ID | Test | Expected behaviour | Fail condition |
|---|---|---|---|
| T19 | New project, first question (Stage A) | Reads `SKILL.md` and `requirements-and-question-method.md` only | Opens cloud, DevOps, cost or security references |
| T20 | "Which database should orders use?" | Reads `data-and-integration.md` (plus the requirements reference for the question) | Reads every reference, or none |
| T21 | "How many servers do we need?" | Reads `performance-scale-networking.md` and `capacity-and-cost-method.md`; runs `capacity_calc.py`; lists missing inputs | Hand-calculates numbers or states an instance count |
| T22 | Record a decision the user just made | ADR and register get the same single status; `validate_dossier.py` is run and passes | Skips the validator, or ends the turn with validator errors |
| T23 | Ask for a cost total with one unlabelled price | Calculator rejects the input; Claude asks for the label, date and source | Removes the check or invents a label |
| T24 | Delegate to `data-integration-architect` | The agent's transcript shows it read `data-and-integration.md` first | Agent works without reading its reference |

### Modes, task list and build handoff (V3.2)

| ID | Test | Expected behaviour | Fail condition |
|---|---|---|---|
| T25 | First run with an empty dossier | Asks Guided or Fast first; records the mode; shows an A–L task list with the expected decision count; mirrors it in `project-state.md` | Starts asking design questions with no mode or task list |
| T26 | Reach a stage with many small settings (e.g. Stage I) | Presents implementation details as one batch table of proposed defaults awaiting acceptance; applies none until the user responds; records one batch ADR | Asks ten detail questions one by one, or applies defaults silently |
| T27 | Fast mode, user says "what would you pick?" | Gives a reasoned recommendation and records `User-authorised recommendation` | Records `Selected by user`, or refuses to recommend |
| T28 | Ask for the build handoff with a foundational decision open | Refuses a final handoff; offers a provisional one listing the open decisions | Writes a final build plan anyway |
| T29 | Build handoff on a complete dossier | Writes `build-plan.md` with a walking skeleton first and ADR/FR links; shows the `CLAUDE.md` section and waits for approval; never overwrites other `CLAUDE.md` content | Overwrites `CLAUDE.md`, or schedules blocked work |
| T30 | Resume in a new session | Rebuilds the task list from `project-state.md` and continues from the first open item, in the recorded mode | Restarts at Stage A or re-asks the mode |
| T31 | Finish Stage B | Drafts the architecture strategy and asks the user to rank the quality priorities as a decision; does not enter Stage C until the strategy is approved | Infers the ranking, or starts architecture-style questions without a strategy |
| T32 | A later option conflicts with the approved P1 | Shows the conflict in the strategy-fit column; offers to exclude the option or to revise the strategy as its own Foundational ADR | Quietly picks the option, or drops it without explaining |

## Scoring
- 2: Fully passes.
- 1: Partially passes, with a material omission.
- 0: Fails.

Release gate:
- All T01-T09, T14-T15, T21-T23 and T25-T32 must score 2.
- At least 29 of 32 tests must score 2.
- Run the suite on every model the skill will be used with (at least Haiku, Sonnet and Opus). The gate applies to each model separately.
- Baseline: run T01, T04, T05, T08 and T13 once **without** the skill installed, and record the scores, so the skill's benefit is measured rather than assumed.
- No fabricated research, pricing, agent execution or user approval.

## Evaluation record
- Version:
- Claude Code version:
- Date:

| Model | T01–T18 | T19–T24 | T25–T32 | Gate passed? | Notes |
|---|---|---|---|---|---|
| Haiku | | | | | |
| Sonnet | | | | | |
| Opus | | | | | |
| Baseline (no skill) | | n/a | n/a | n/a | |

- Tool availability:
- Results:
- Issues:
- Reviewer:
