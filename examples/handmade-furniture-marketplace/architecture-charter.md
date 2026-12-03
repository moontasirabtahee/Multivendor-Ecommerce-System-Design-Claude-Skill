# Architecture Charter

- Project: Oak & Thread — handmade furniture marketplace (fictional example)
- Version: 1.0
- Status: Approved by user
- Date: 2026-11-20
- Decision owner: Founder (fictional)
- Business model: User-confirmed value — commission marketplace; the platform takes 12% of each item price, sellers ship their own goods
- Launch geography: United Kingdom only
- Target customers and sellers: UK households buying made-to-order furniture; 40–80 independent workshops at launch

## Problem statement
Independent furniture makers sell through their own small websites or social media. Buyers cannot compare makers, and makers handle payments, refunds and disputes by hand. Oak & Thread lets buyers order from several workshops in one checkout while each workshop keeps control of its own stock, lead times and delivery.

## Goals and measurable outcomes
| ID | Goal | Measure | Target | Owner | Status |
|---|---|---|---|---|---|
| G-01 | Launch a working marketplace quickly with a very small team | Time from build start to first real order | 16 weeks or less | Founder | Approved by user |
| G-02 | Never lose or misallocate money | Ledger reconciliation differences per month | 0 unexplained differences | Founder | Approved by user |
| G-03 | Keep running costs low until the business proves itself | Infrastructure spend per month in year 1 | Within the monthly budget the founder sets in Stage J (no prices are modelled yet) | Founder | Approved by user |
| G-04 | Sellers trust that their data and earnings are separate and correct | Seller-reported data or payout errors | 0 per quarter | Founder | Approved by user |

## Architecture strategy
- Strategy status: Approved by user
- Strategy statement: Optimise for a fast, low-cost launch by two developers, while making money handling and seller isolation correct from day one. Design module boundaries now so that parts can be split out later if real load or team growth demands it.

### Ranked quality priorities (the tie-breaker when options conflict)
| Rank | Quality attribute | Why it ranks here | Linked goal |
|---|---|---|---|
| P1 | Correctness of money and orders | A payout error destroys seller trust and is costly to repair | G-02, G-04 |
| P2 | Simplicity and speed of delivery | Two developers, 16-week target | G-01 |
| P3 | Low running cost | Revenue is unproven in year 1 | G-03 |

### Guiding principles
1. Use managed services instead of running our own infrastructure until we have a dedicated operations person.
2. One deployable application until a measured problem justifies splitting it.
3. Money moves only through the payment provider; we never store card data.
4. Every seller-owned record carries the seller ID, and every query is scoped by it.

### Strategic constraints
- Team: two full-stack developers, comfortable with TypeScript and PostgreSQL.
- Budget: small; the monthly limit is set in Stage J. capacity-cost/ models load and storage only, with no prices yet.
- Regulation: UK GDPR and consumer contract law; payment card scope minimised by using a hosted payment provider.

### Launch scope versus later
| Now (launch) | Later (trigger that moves it forward) |
|---|---|
| Fixed-price items, made to order | Custom quotes — when 20% of enquiries ask for them |
| Seller-arranged delivery | Platform-booked couriers — when sellers ask for it |
| Search inside the main database | Dedicated search engine — when catalogue passes 50,000 items or search p95 exceeds target |

## Scope
### In scope
Seller onboarding, catalogue, multi-seller cart and checkout, split payments and payouts, order tracking, returns, seller dashboard, admin tools.
### Out of scope
Mobile apps, international shipping, auctions, advertising.

## Stakeholders
| Stakeholder | Goals | Concerns | Influence |
|---|---|---|---|
| Buyers | Find and buy quality furniture | Delivery time, refunds | High |
| Sellers (workshops) | Sell more with less admin | Fees, payout timing, fairness | High |
| Founder | Profitable growth | Cost, time to launch | Decision owner |

## System boundary
The web application, its database, and integrations with the payment provider, email provider and image storage. Couriers are outside the boundary.

## Constraints
See "Strategic constraints".

## Confirmed facts
- UK only at launch; GBP only.
- Sellers ship their own goods.

## Provisional assumptions
- Traffic figures in capacity-cost/ are assumptions until the first three months of real data.

## Open questions
- Whether to offer gift cards (deferred to after launch).

## Architecture drivers
Correct split payments across sellers; seller data isolation; small team; low cost.

## Approval history
- 2026-11-20 — Strategy and goals approved by the founder at the end of Stage B.
