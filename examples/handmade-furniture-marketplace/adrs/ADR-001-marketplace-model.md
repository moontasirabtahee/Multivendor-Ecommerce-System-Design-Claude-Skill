# ADR-001: Marketplace model

- Status: Selected by user
- Decision level: Foundational
- Date: 2026-11-12
- Decision owner: Founder
- Related requirements: FR-01, FR-04
- Related diagrams: None yet
- Related risks: Commission rate too high for sellers
- Dependencies: None

## Problem and context
How does the platform earn money, and who owns the stock and delivery?

## Strategy fit
Pre-strategy. This decision was made in Stage A, before the strategy was approved; the strategy was later built on it.

## Why this decision matters
Every later decision (payments, payouts, data ownership) depends on it.

## Options considered

### Option A — Commission marketplace
- Plain-language explanation: sellers list for free; the platform takes a percentage of each sale; sellers ship their own goods.
- Advantages: low barrier for sellers; revenue grows with sales.
- Disadvantages: no revenue until sales happen.

### Option B — Listing-fee marketplace
- Plain-language explanation: sellers pay per listing or per month.
- Advantages: predictable revenue.
- Disadvantages: discourages small workshops from joining.

### Option C — Reseller
- Plain-language explanation: the platform buys from makers and resells.
- Advantages: full control of the buyer experience.
- Disadvantages: needs capital, stock and warehousing; not a marketplace.

## User's explicit selection or authorisation
2026-11-12, founder: "Commission, 12%, sellers ship their own goods."

## Rationale
Matches the founder's aim of attracting small workshops with no upfront cost.

## Accepted consequences
Split payments and payouts are required (decided in ADR-003).

## Rejected alternatives and reasons
- B: discourages the small sellers the business targets.
- C: needs capital the business does not have.

## Validation plan
Review the commission rate after six months of sales data.

## Change history
- 2026-11-12 — Created and selected.
