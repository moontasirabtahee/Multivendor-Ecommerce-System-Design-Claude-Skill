# ADR-002: Architecture style

- Status: Selected by user
- Decision level: Foundational
- Date: 2026-11-21
- Decision owner: Founder
- Related requirements: FR-01, FR-02, NFR-01
- Related diagrams: C4 container diagram (planned for Stage C)
- Related risks: Modules becoming tangled over time
- Dependencies: ADR-001

## Problem and context
We need to decide how the application is divided and deployed. The team is two developers with a 16-week launch target (G-01). Expected launch traffic is modest (see capacity-cost/).

## Strategy fit
| Option | Serves goals | Effect on P1 (correctness) | Effect on P2 (simplicity, speed) | Effect on P3 (cost) | Conflicts with a principle? |
|---|---|---|---|---|---|
| A Modular monolith | G-01, G-02, G-03 | Positive: orders, payments and ledger can change in one database transaction | Strongly positive: one codebase, one deployment | Positive: one small service to run | No |
| B Microservices | G-04 | Negative: money changes span services and need sagas | Strongly negative: many deployments for two people | Negative: many services to run and monitor | Yes: principle 2 |
| C Serverless functions | G-03 | Neutral | Mixed: little infrastructure, but many small parts to wire | Positive at low traffic | Partly: principle 2 |

## Why this decision matters
It decides how fast the team can build, how money changes stay consistent, and how hard it is to split the system later. It is expensive to reverse after launch.

## Options considered

### Option A — Modular monolith
- Plain-language explanation: one application, internally divided into modules (Catalogue, Orders, Payments, Ledger, Payouts, Sellers) with strict boundaries between them.
- Advantages: fastest to build and deploy; one database transaction can update an order and the ledger together.
- Disadvantages: the whole application scales as one unit; boundaries need discipline.
- Performance/scaling: comfortably handles launch load; scale by adding instances.
- Data correctness: strong — local transactions.
- Availability/failure behaviour: one failing module can affect the whole application.
- Security/privacy: one access-control layer to get right.
- Cost drivers: one application and one database.
- Operational burden: low.
- Lock-in/migration: modules can be extracted later if boundaries are kept.

### Option B — Microservices
- Plain-language explanation: each module becomes a separate service with its own deployment and database.
- Advantages: independent scaling and deployment; failures can be isolated.
- Disadvantages: distributed transactions, network failures, much more operational work.
- Performance/scaling: excellent at large scale; unnecessary at launch.
- Data correctness: harder — needs sagas and idempotent messaging for every money flow.
- Availability/failure behaviour: better isolation, more failure points.
- Security/privacy: many service-to-service connections to secure.
- Cost drivers: many services, a message broker, more monitoring.
- Operational burden: high.
- Lock-in/migration: low lock-in, high complexity.

### Option C — Serverless functions
- Plain-language explanation: small functions run by the cloud provider on demand.
- Advantages: pay only for use; no servers to manage.
- Disadvantages: cold starts; money flows spread across many functions; provider lock-in.
- Performance/scaling: scales automatically; cold starts affect latency.
- Data correctness: needs careful idempotency.
- Availability/failure behaviour: managed by the provider.
- Security/privacy: many permissions to manage.
- Cost drivers: per-invocation pricing, cheap at low traffic.
- Operational burden: low infrastructure, higher wiring complexity.
- Lock-in/migration: high.

## User's explicit selection or authorisation
2026-11-21, founder: "Modular monolith — we are two people, and I want the money to be right."

## Rationale
Option A best serves P1 and P2 together, which the strategy ranks highest. Microservices would solve a scaling problem we do not have yet.

## Accepted consequences
- Module boundaries are enforced by code structure and automated checks.
- The whole application is deployed together.

## Rejected alternatives and reasons
- B: conflicts with principle 2 and harms P1 and P2.
- C: spreads money flows across many parts; lock-in.

## Validation plan
Automated check that modules only call each other through their public interfaces; review again if a module needs to scale independently.

## Change history
- 2026-11-21 — Created and selected.
