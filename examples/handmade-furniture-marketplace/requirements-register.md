# Requirements Register

| ID | Type (FR/NFR/constraint) | Requirement statement | Source/rationale | Fit criterion | Validation | Dependencies | Status |
|---|---|---|---|---|---|---|---|
| FR-01 | FR | A buyer can check out items from several sellers in one payment | Founder interview, Stage A | One payment creates one sub-order per seller | Automated end-to-end test | ADR-003 | Approved by user |
| FR-02 | FR | Each seller sees and manages only their own products and sub-orders | Seller isolation goal | A seller can never read another seller's records | Automated access tests for every seller endpoint | ADR-004 | Approved by user |
| FR-03 | FR | A buyer can cancel or return one item without affecting the rest of the order | Consumer law, Stage A | Refund equals the item price plus its share of delivery | Ledger test | ADR-003 | Approved by user |
| FR-04 | FR | Sellers are paid out automatically 7 days after delivery is confirmed | Founder decision, Stage A | Payout amount equals sales minus commission minus refunds | Reconciliation report | ADR-003 | Approved by user |
| NFR-01 | NFR | Checkout succeeds for at least 99.5% of attempts each month, excluding payment-provider declines | P1 correctness | Monthly checkout success rate | Monitoring dashboard | ADR-005 | Approved by user |
| NFR-02 | NFR | Product pages load in under 2 seconds at the 95th percentile on a typical UK broadband connection | Buyer experience | p95 page load time | Synthetic monitoring | ADR-005 | Approved by user |
| NFR-03 | NFR | No card data is stored or processed by our servers | Principle 3 | Payment card scope limited to the hosted provider | Architecture review | ADR-003 | Approved by user |

## Traceability
| Requirement | ADR | Component/diagram | Test/evidence | Status |
|---|---|---|---|---|
| FR-01 | ADR-003 | Checkout module | E2E test "multi-seller checkout" | Planned |
| FR-02 | ADR-004 | All seller-facing modules | Access test suite | Planned |
| FR-03 | ADR-003 | Orders and Ledger modules | Ledger test "partial refund" | Planned |
| FR-04 | ADR-003 | Payouts module | Reconciliation report | Planned |
| NFR-01 | ADR-005 | Platform | Monitoring | Planned |
| NFR-02 | ADR-005 | Platform and CDN | Synthetic monitoring | Planned |
| NFR-03 | ADR-003 | Checkout module | Architecture review | Planned |
