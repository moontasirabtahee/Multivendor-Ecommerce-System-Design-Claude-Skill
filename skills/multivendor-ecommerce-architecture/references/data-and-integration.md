# Data and integration

## Choosing storage (Stage D)

- Decide per **responsibility** (orders, catalogue, search, media, ledger, analytics…), not one database for everything by default.
- Decide the **category** (relational, document, key-value, wide-column, graph, search index, object store, warehouse) before any **product**. These are separate decisions, asked separately.
- Graph, wide-column and event-store options need a stated requirement that justifies them.
- A read replica is not an HA standby, and neither is a backup. Name which one is meant.
- For the ledger, orders and inventory, state the transaction boundary and isolation level, and say how concurrent updates are resolved.

## Ownership rules

- Every data store has exactly one owning module and a stated source-of-truth status.
- Search indexes, caches and analytics stores are derived projections, never authoritative. State their maximum staleness.
- No module writes directly into another module's store. Cross-module access goes through an API or event.
- Tenant (seller) scoping is part of every query design, not only the API layer.

## Integration contracts

For every API: style (REST / GraphQL / gRPC / webhook), owner, versioning and compatibility policy, authentication, idempotency key where it changes state, and error semantics.

For every asynchronous path (queue, pub/sub, stream, webhook, scheduled job), state:
- the ordering guarantee, or that there is none;
- delivery semantics and retry policy;
- deduplication and consumer idempotency;
- dead-letter handling and who watches it;
- event schema owner and versioning;
- back-pressure behaviour when consumers fall behind.

**Never claim a broker gives exactly-once business processing.** Explain how idempotent business effects and durable deduplication achieve the same outcome.

When a database write and a message must both happen, evaluate the transactional outbox/inbox pattern.

## Outputs

Record entities and owners with `templates/data-dictionary.md` and contracts with `templates/api-event-catalogue.md`. Schema migration, retention, backup and restore are part of the data design, not afterthoughts.
