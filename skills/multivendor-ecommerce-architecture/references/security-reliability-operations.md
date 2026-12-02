# Security, reliability and operations

Security is considered at every stage, not only at Stage G.

## Security and privacy (Stage G)

- Threat-model actors, assets, trust boundaries, entry points and abuse cases. STRIDE is a prompt for finding threats, not a complete assessment.
- Keep authentication and authorisation separate. Choose RBAC, ABAC or a mix per resource, and show the user the trade-off.
- **Seller isolation is enforced server-side at every layer:** API, application logic, database queries, caches, object storage, logs and analytics. A seller ID supplied by the client is never proof of permission.
- Apply least privilege and separation of duties to staff and service identities, especially for refunds, payouts and admin actions.
- Define secret storage, key rotation and revocation; encrypt in transit and at rest.
- Collect and retain the minimum personal data; record each retention period with its reason.
- Audit-log every privileged and financial action.
- Keep card data out of platform systems by using an appropriate payment-provider integration. PCI scope must be validated by a qualified assessor; never assert it.
- Check current OWASP guidance (ASVS, Top 10) and state the edition consulted.

## UK legal flags

Identify, but never answer, questions on UK GDPR and the Data Protection Act, consumer rights, VAT and marketplace tax, accessibility, product safety and payment-services regulation. List each one in the risk register as needing qualified legal or accounting review. Never claim compliance from architecture prose.

## Reliability (Stage F)

- Treat availability, reliability, durability and resilience as different properties with different measures.
- Use CAP only for behaviour **during a network partition**, not as a general database-choice menu. State the consistency model (strong, eventual, session, read-after-write) per data flow.
- RTO and RPO are set by the business owner (the user), never by the architect.
- HA standby, read replica, backup and DR copy are four different things; name which one is meant.
- Retries are bounded, with timeouts and jitter. Show how retry storms and unbounded queues are prevented.
- Business effects (charge, refund, stock change, payout) are idempotent with durable deduplication.
- Active-active and active-passive are user decisions with cost and consistency consequences; present both where multi-zone or multi-region is in scope.
- Define graceful degradation for each dependency in the twelve marketplace cases.
- Failover, restore, degraded operation and reconciliation are **tested**, not only described.

## Observability

- Logs are structured, redacted (no personal or payment data) and correlated with trace IDs across sync and async hops.
- Define SLIs and SLOs for customer journeys (browse, search, checkout, seller payout), not only infrastructure uptime.
- Every alert is actionable and has an owner.
- Track business signals: checkout conversion, payment failure rate, reservation conflicts, dispatch delay, refunds and settlement reconciliation mismatches.

## Incident operations

Define severity levels, roles, escalation, customer and seller communications, runbooks, rollback and feature flags, evidence preservation, post-incident review and owners for corrective actions.
