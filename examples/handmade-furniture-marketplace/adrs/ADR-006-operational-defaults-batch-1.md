# ADR-006: Operational defaults (detail batch 1)

- Status: User-authorised recommendation
- Decision level: Implementation detail
- Date: 2026-11-25
- Decision owner: Founder
- Related requirements: NFR-01
- Related diagrams: None
- Related risks: None new
- Dependencies: ADR-004, ADR-005

## Problem and context
Small settings that follow from earlier decisions, presented together as proposed defaults (Fast mode, decision budget).

## Strategy fit
All defaults serve G-01 (speed) and G-03 (cost) and keep P1 intact. Backup retention was raised by the user to strengthen G-02.

## Why this decision matters
Each setting is low-risk alone; together they define day-to-day operation.

## Options considered

### Option A — Accept the proposed defaults
| # | Setting | Proposed default — awaiting your acceptance | User's answer |
|---|---|---|---|
| 1 | Session lifetime | 30 days with refresh | Accepted |
| 2 | Image storage | Object storage behind the CDN | Accepted |
| 3 | Email provider | Managed transactional email service | Accepted |
| 4 | Database backups | Daily, keep 14 days | Changed: keep 35 days |
| 5 | Log retention | 30 days | Accepted |
| 6 | Time zone | Store UTC, display Europe/London | Accepted |
| 7 | Currency storage | Integer pence | Accepted |
| 8 | Order numbers | Readable prefix plus random part | Accepted |

### Option B — Discuss each setting separately
- Plain-language explanation: turn each setting into its own decision.
- Disadvantages: slower; little benefit for low-risk settings.

## User's explicit selection or authorisation
2026-11-25, founder: "Accept all except backups: keep 35 days, not 14."

## Rationale
Low-risk settings accepted as a batch to protect the decision budget.

## Accepted consequences
Slightly higher backup storage cost.

## Rejected alternatives and reasons
- B: not needed for low-risk settings.

## Validation plan
Restore test from a backup once a month.

## Change history
- 2026-11-25 — Created and authorised.
