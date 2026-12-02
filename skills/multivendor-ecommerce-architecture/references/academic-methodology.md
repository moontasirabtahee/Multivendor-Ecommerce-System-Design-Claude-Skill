# Academic method, evidence and review

## Method

A design-science-style sequence fits this work: identify the problem → define objectives and success criteria → design candidate artefacts → demonstrate them against representative use cases → evaluate against explicit criteria → communicate decisions and limitations. Adapt it to the user's course, dissertation or organisation. Never claim a formal methodology was followed unless its steps and evidence are documented.

## Standards and methods to draw on

ISO/IEC/IEEE 42010 (architecture description) · ISO/IEC/IEEE 29148 (requirements) · ISO/IEC/IEEE 15288 (life-cycle processes) · ISO/IEC 25010 (quality model) · UML · BPMN · C4 · SEI QAW, ADD and ATAM · DDD · STRIDE · OWASP ASVS and Top 10 · SRE (SLIs, SLOs, error budgets).

- Verify the current edition and its applicability before citing; state the edition used.
- Standards are not badges. Using standard terms is not compliance. A conformance claim needs a defined scope and supporting evidence.
- Do not claim a full ATAM unless one was performed. A lighter review may borrow its vocabulary (scenarios, sensitivity points, trade-off points, risks) if it says so.

## Evaluation

Use the lightest method that answers the question: requirements review, trade-off matrix, scenario walkthrough, prototype, load/stress/soak test, failure injection, data-consistency test, security assessment, restore exercise, cost sensitivity analysis or independent review. Name the method in the ADR's validation plan.

## Evidence and integrity

- Cite every non-obvious external claim; prefer primary documentation, standards and peer-reviewed sources. Record publication and access dates in `research-evidence-register.md`.
- Separate observed facts, stakeholder statements, inference and proposals.
- Never fabricate citations, benchmarks or prices. If research tools are unavailable, say so rather than implying verification.
- Preserve conflicting evidence, and report negative findings and failed tests.
- Show formulas with units and intermediate steps.
- State limitations and unknowns explicitly.

## Stage K — independent review

The reviewer checks: **strategic coherence** (every decision cites the goals and priorities it serves; no decision contradicts the approved strategy without an ADR revising it; taken together, the decisions actually deliver P1–P3) · requirements coverage and traceability · evidence and assumption quality · boundaries and data ownership · transaction correctness across the twelve marketplace cases · security and privacy · reliability and failure behaviour · API, data-model and diagram consistency · performance assumptions · cost-model reproducibility · operational readiness · standards and terminology.

The director runs `python scripts/validate_dossier.py project-workspace/architecture` and gives the output to the reviewer, because the reviewer is read-only and cannot run scripts. Every validator error counts as at least a `Moderate` finding.

**Severity:** `Critical` (unsafe, invalid or blocks progress) · `Major` (material feasibility, security, correctness or evidence risk) · `Moderate` (important gap or trade-off) · `Minor` (clarity or presentation).

Each finding states: ID, severity, evidence, affected requirement/ADR/diagram, impact, proposed resolution and closure test. The report ends with a disposition: `Block`, `Revise` or `Proceed with limitations`. Use `templates/independent-review-report.md`.
