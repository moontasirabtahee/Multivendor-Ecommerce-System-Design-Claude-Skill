# Domains, architecture style and marketplace correctness

## Architecture style (Stage C)

- Always include a **modular monolith** among the options and evaluate it seriously. Never present microservices, event-driven or serverless as the default.
- A list of domains is **not** a list of services. Domains can be modules inside one deployable.
- Compare styles against the confirmed quality scenarios, team size and operational capacity, not against fashion.

## Candidate domains (vocabulary, not a decomposition)

Use these names consistently across diagrams, APIs and data models:

Identity & access · Seller management · Catalogue · Offers & pricing · Search & discovery · Basket · Inventory · Checkout · Order management · Payments · Ledger & settlement · Fulfilment · Returns · Promotions · Reviews & trust · Notifications · Customer support · Risk & fraud · Content & media · Analytics · Platform administration.

## Service boundary test

Propose a separate deployable only if most answers are "yes", and show the answers to the user:

1. Is it an independent business capability?
2. Does it own its own data and invariants?
3. Does it change for different reasons than its neighbours?
4. Does it need independent scaling, release or availability?
5. Is there a clear team or operational owner?
6. Do those benefits outweigh the network, deployment and consistency costs?
7. Would a module inside a modular monolith fail today's needs?

## The twelve marketplace correctness cases

Each must be explicitly designed. Drawing a box does not solve it. For each, define the **state transitions, transaction boundary, idempotency, reconciliation and failure path**.

| # | Case | What the design must show |
|---|---|---|
| 1 | One order, many sellers | One customer-facing order can create several seller fulfilment orders; payment, allocation, shipment and settlement are modelled separately where requirements need it. |
| 2 | Partial fulfilment | Sellers dispatch at different times; one order → many shipments and parcels. Never assume one order = one shipment. |
| 3 | Inventory races | How two buyers of the last unit are resolved, and what prevents overselling. |
| 4 | Reservation lifecycle | On-hand vs sellable vs reserved vs safety stock; hold, commit, release and expiry; the source of truth. |
| 5 | Payment lifecycle | Initiation, authorisation, capture, failure, refund and chargeback are distinct states. |
| 6 | Financial ledger | Totals, discounts, tax, commission, shipping, refunds and seller payables reconcile, with auditable postings. |
| 7 | Seller settlement | Payouts are auditable and linked to ledger records. |
| 8 | Partial cancel / return | One line can be cancelled, returned or refunded without touching the rest of the order. |
| 9 | Webhook reliability | Provider callbacks may be duplicated, delayed, reordered or replayed; effects must be idempotent. |
| 10 | Seller isolation | Enforced in API authorisation, application logic, queries, caches, object storage, logs and analytics. A client-supplied seller ID is never proof of permission. |
| 11 | Search freshness | Indexes are eventually consistent; state what a customer sees after a price or stock change and for how long. |
| 12 | Independent failure | Payment, stock, delivery, messaging and notification dependencies can each fail alone; define the degraded behaviour for each. |

Where a database change and an outgoing message must both happen, evaluate the transactional outbox/inbox pattern. For long multi-step flows (checkout → payment → reservation commit), evaluate sagas with compensating actions, and show the compensation for each step.
