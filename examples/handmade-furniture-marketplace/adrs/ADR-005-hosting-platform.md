# ADR-005: Hosting platform

- Status: Selected by user
- Decision level: Significant
- Date: 2026-11-24
- Decision owner: Founder
- Related requirements: NFR-01, NFR-02
- Related diagrams: Deployment diagram (planned for Stage I)
- Related risks: Platform price increases
- Dependencies: ADR-002

## Problem and context
Where does the single application (ADR-002) and its database (ADR-004) run?

## Strategy fit
| Option | Serves goals | Effect on P1 | Effect on P2 | Effect on P3 | Conflicts with a principle? |
|---|---|---|---|---|---|
| A Managed application platform (PaaS) with managed PostgreSQL | G-01, G-03 | Neutral | Strongly positive: deploy from Git, no servers | Positive at launch scale | No |
| B Managed containers | G-03 | Neutral | Negative: more setup | Neutral | No |
| C Self-managed virtual machines | G-03 | Negative: backups and patching are on us | Strongly negative | Positive on paper, negative in staff time | Yes: principle 1 |

## Why this decision matters
It decides how much operations work the two developers carry.

## Options considered

### Option A — Managed application platform
- Plain-language explanation: the provider runs the application and database; we push code.
- Advantages: least operations work; built-in scaling and backups.
- Disadvantages: higher unit price at large scale; some lock-in.

### Option B — Managed containers
- Plain-language explanation: we package the app as a container; the cloud runs it.
- Advantages: portable; cheaper at scale.
- Disadvantages: more configuration and networking to learn.

### Option C — Self-managed virtual machines
- Plain-language explanation: we rent servers and run everything ourselves.
- Advantages: full control.
- Disadvantages: patching, backups and monitoring are all ours.

## User's explicit selection or authorisation
2026-11-24, founder: "Managed platform. Revisit when we hire an operations person."

## Rationale
Principle 1 and P2 point clearly to Option A.

## Accepted consequences
Re-evaluate hosting when monthly spend passes the year-1 budget or an operations person joins.

## Rejected alternatives and reasons
- B: more setup than the team can afford now.
- C: conflicts with principle 1.

## Validation plan
Monthly cost review against capacity-cost/.

## Change history
- 2026-11-24 — Created and selected.
