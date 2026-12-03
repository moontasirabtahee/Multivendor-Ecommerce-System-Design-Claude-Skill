# ADR-004: Data storage and seller isolation

- Status: Selected by user
- Decision level: Significant
- Date: 2026-11-23
- Decision owner: Founder
- Related requirements: FR-02, FR-01
- Related diagrams: Data ownership diagram (planned for Stage D)
- Related risks: A query that forgets the seller filter
- Dependencies: ADR-002

## Problem and context
The modular monolith (ADR-002) needs a storage design that keeps money changes consistent and keeps each seller's data separate.

## Strategy fit
| Option | Serves goals | Effect on P1 | Effect on P2 | Effect on P3 | Conflicts with a principle? |
|---|---|---|---|---|---|
| A One PostgreSQL database, schema per module, seller ID on every row, row-level security | G-02, G-04, G-01, G-03 | Positive: transactions across order and ledger; database enforces seller isolation | Positive: one database the team knows | Positive: one managed database | No |
| B Database per module | G-04 | Negative: money changes span databases | Negative | Negative: several databases | Partly: principle 2 |
| C Document database | G-01 | Negative: weaker multi-record transactions for the ledger | Neutral | Neutral | No |

## Why this decision matters
Seller isolation (marketplace case 10) and ledger correctness (case 6) both depend on it.

## Options considered

### Option A — One PostgreSQL database with a schema per module
- Plain-language explanation: one database; each module owns its own tables in its own schema; the database itself refuses to return rows belonging to another seller.
- Advantages: strong transactions; isolation enforced in two places (code and database).
- Disadvantages: one database to scale; needs discipline about schema ownership.

### Option B — Database per module
- Plain-language explanation: each module has its own database.
- Advantages: ready for later service extraction.
- Disadvantages: no transactions across modules; more to run.

### Option C — Document database
- Plain-language explanation: store records as flexible documents.
- Advantages: flexible product attributes.
- Disadvantages: the ledger needs strict multi-record transactions.

## User's explicit selection or authorisation
2026-11-23, founder: "One PostgreSQL database with schemas, and turn on row-level security."

## Rationale
Serves P1 and P2 together; the team already knows PostgreSQL.

## Accepted consequences
- A module never reads another module's tables directly.
- Automated tests prove one seller cannot read another seller's rows (FR-02).

## Rejected alternatives and reasons
- B: breaks transactions needed for P1.
- C: weaker fit for the ledger.

## Validation plan
Access test suite for every seller endpoint; review if the database passes 70% sustained CPU at peak.

## Change history
- 2026-11-23 — Created and selected.
