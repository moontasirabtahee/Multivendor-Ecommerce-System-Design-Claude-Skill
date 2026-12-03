# Build Plan

- Status: Provisional — decisions outstanding
- Based on decision register as of: 2026-11-25
- Open decisions (if provisional): caching approach, search approach, Stages F–K

## Milestone 1 — Walking skeleton
- Goal: one seller lists one product, one customer buys it, the seller is notified
- Implements: ADR-002 · ADR-003 · ADR-004 · ADR-005 · FR-01 · FR-02 · NFR-03
- Marketplace cases covered: 1, 5, 9, 10
- Done when (from fit criteria / quality scenarios): a test buyer pays once through the provider's test mode; one sub-order is created for the seller; the webhook is stored and processed exactly once; a second test seller cannot see the order
- Out of scope for this milestone: returns, payouts, search

## Milestone 2 — Money correctness
- Goal: partial cancellations, refunds and automatic seller payouts
- Implements: ADR-003 · FR-03 · FR-04
- Marketplace cases covered: 2, 6, 7, 8
- Done when: ledger tests for partial refunds pass; the daily reconciliation report shows zero unexplained differences against the provider's test data

## Blocked — waiting for a decision
| Work item | Blocked by decision | Decision status |
|---|---|---|
| Product page caching | Caching approach | Not presented |
| Catalogue search | Search approach | Not presented |
| Gift cards | ADR-007 | Deferred by user |

## Marketplace case coverage
| Case | Milestone | Test |
|---|---|---|
| 1 One order, many sellers | 1 | E2E "multi-seller checkout" |
| 2 Partial fulfilment | 2 | Order state tests |
| 3 Inventory races | Blocked | Needs Stage E decision |
| 4 Reservation lifecycle | Blocked | Needs Stage E decision |
| 5 Payment lifecycle | 1 | Provider test-mode flow |
| 6 Financial ledger | 2 | Ledger tests |
| 7 Seller settlement | 2 | Payout calculation tests |
| 8 Partial cancel / return | 2 | Partial refund test |
| 9 Webhook reliability | 1 | Duplicate webhook test |
| 10 Seller isolation | 1 | Access test suite |
| 11 Search freshness | Blocked | Search approach |
| 12 Independent failure | Blocked | Stage F |
