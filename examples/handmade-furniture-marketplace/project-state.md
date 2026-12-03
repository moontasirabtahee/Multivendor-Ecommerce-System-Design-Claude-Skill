# Project State

- Project: Oak & Thread — handmade furniture marketplace (fictional example)
- Current architecture version: 0.6
- Last updated: 2026-11-25
- Current stage: E Performance and scale
- Mode: Fast
- Overall status: Provisional

## Task list
- [x] A Business discovery
  - [x] (Foundational) Marketplace model — ADR-001
- [x] B Requirements and strategy
  - [x] Requirements baseline FR-01…FR-04, NFR-01…NFR-03
  - [x] Architecture strategy approved (G-01…G-04, P1–P3)
- [x] C System foundations
  - [x] (Foundational) Architecture style — ADR-002
- [x] D Data and integration
  - [x] (Foundational) Payments and payouts — ADR-003
  - [x] (Significant) Data storage and seller isolation — ADR-004
  - [x] (Significant) Gift cards — ADR-007, deferred by user
- [ ] E Performance and scale
  - [x] Capacity model (capacity-cost/capacity-model.md)
  - [ ] (Significant) Caching approach
  - [ ] (Significant) Search approach
- [ ] F Reliability
- [ ] G Security and privacy
- [ ] H Networking and delivery
- [ ] I DevOps and infrastructure
  - [x] (Significant) Hosting platform — ADR-005 (decided early because the user asked)
  - [x] (Detail batch) Operational defaults — ADR-006
- [ ] J Cloud and economics
- [ ] K Independent review
- [ ] L Build handoff (draft build plan started; provisional until K is complete)

## Confirmed facts
- UK only, GBP only, sellers ship their own goods, 12% commission.

## User-approved decisions
ADR-001, ADR-002, ADR-003, ADR-004, ADR-005.

## User-authorised recommendations
ADR-006 (operational defaults, backups changed to 35 days).

## Provisional assumptions (not approved)
- All traffic figures in capacity-cost/capacity-input.json except retention.

## Pending decisions
| ID | Decision | Level | Status | Why pending | What it blocks |
|---|---|---|---|---|---|
| — | Caching approach | Significant | Not presented | Next in Stage E | Product page performance work |
| — | Search approach | Significant | Not presented | Next in Stage E | Catalogue search milestone |

## Risks and review findings
- A query that forgets the seller filter (mitigated by row-level security, ADR-004).
- Payment provider outage stops checkout (accepted in ADR-003).

## Current diagrams and editable sources
None yet; C4 and sequence diagrams are planned.

## Requirements baseline
Approved by user on 2026-11-20 (see requirements-register.md).

## Next single best action
Present the caching decision (Stage E) with options scored against P1–P3.

## Facts already supplied — do not ask again
- Team of two TypeScript/PostgreSQL developers; 16-week target; UK only.
