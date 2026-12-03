# ADR-003: Payments and payouts

- Status: Selected by user
- Decision level: Foundational
- Date: 2026-11-22
- Decision owner: Founder
- Related requirements: FR-01, FR-03, FR-04, NFR-03
- Related diagrams: Checkout sequence diagram (planned for Stage D)
- Related risks: Payment provider outage; webhook loss
- Dependencies: ADR-001

## Problem and context
One buyer payment may cover items from several sellers. The platform keeps a 12% commission (ADR-001) and must pay each seller their share, minus refunds, 7 days after delivery (FR-04). We must never store card data (NFR-03).

## Strategy fit
| Option | Serves goals | Effect on P1 (correctness) | Effect on P2 (simplicity, speed) | Effect on P3 (cost) | Conflicts with a principle? |
|---|---|---|---|---|---|
| A Provider with split payouts | G-02, G-04, G-01 | Positive: the provider holds funds and pays sellers; our ledger records every movement | Positive: provider handles seller verification and payouts | Neutral: provider fees per transaction | No |
| B Collect, then pay sellers manually | G-03 | Negative: manual transfers invite errors; we hold seller money | Negative: manual finance work grows with sales | Positive at very low volume | Yes: principle 3 |
| C Each seller uses their own payment account | G-03 | Negative: one cart cannot be paid in one payment | Negative: breaks FR-01 | Positive | No, but fails FR-01 |

## Why this decision matters
It decides whether money is handled correctly and legally, and it shapes checkout, refunds and payouts. Changing it after launch means migrating every seller.

## Options considered

### Option A — Payment provider with split payouts
- Plain-language explanation: the buyer pays once; the provider divides the money between sellers and the platform and pays each seller to their bank account.
- Advantages: one payment for a multi-seller cart; the provider verifies sellers; no card data touches our servers.
- Disadvantages: provider fees; dependence on one provider.
- Performance/scaling: handled by the provider.
- Data correctness: strong if every provider event is recorded once in our ledger (idempotent webhook handling).
- Availability/failure behaviour: checkout stops if the provider is down; orders already paid are unaffected.
- Security/privacy: card data stays with the provider.
- Cost drivers: per-transaction and payout fees.
- Operational burden: low.
- Lock-in/migration: moderate — seller accounts live at the provider.

### Option B — Collect, then pay sellers manually
- Plain-language explanation: the platform receives all money and transfers each seller's share by bank transfer.
- Advantages: cheapest provider setup.
- Disadvantages: we hold other people's money (regulatory risk); manual errors.
- Performance/scaling: does not scale beyond a few sellers.
- Data correctness: weak — manual.
- Availability/failure behaviour: depends on staff.
- Security/privacy: more financial data handled by us.
- Cost drivers: staff time.
- Operational burden: high.
- Lock-in/migration: low.

### Option C — Each seller uses their own payment account
- Plain-language explanation: each seller connects their own payment account; the buyer pays each seller separately.
- Advantages: no money passes through the platform.
- Disadvantages: buyer pays several times for one cart; commission collection is hard.
- Performance/scaling: fine.
- Data correctness: commission tracking is fragile.
- Availability/failure behaviour: depends on each seller's account.
- Security/privacy: fine.
- Cost drivers: low.
- Operational burden: medium.
- Lock-in/migration: low.

## User's explicit selection or authorisation
2026-11-22, founder: "Provider with split payouts. I don't want to hold sellers' money."

## Rationale
Option A is the only option that satisfies FR-01, keeps card data out of scope (NFR-03) and serves P1.

## Accepted consequences
- Our ledger is the record of what we expect; the provider's reports are reconciled against it daily.
- Webhooks are stored first and processed once (marketplace case 9).

## Rejected alternatives and reasons
- B: conflicts with principle 3 and P1.
- C: fails FR-01.

## Validation plan
Daily reconciliation report with zero unexplained differences (G-02); ledger tests for partial refunds (FR-03).

## Change history
- 2026-11-22 — Created and selected.
