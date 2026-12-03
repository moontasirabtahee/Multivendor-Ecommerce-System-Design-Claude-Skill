# Architecture Decision Register

| ID | Decision | Level | Options presented | User selection / authorisation | Status | Dependencies | Date |
|---|---|---|---|---|---|---|---|
| ADR-001 | Marketplace model | Foundational | Commission marketplace; listing-fee marketplace; reseller (buy and resell) | "Commission, 12%, sellers ship their own goods" | Selected by user | — | 2026-11-12 |
| ADR-002 | Architecture style | Foundational | Modular monolith; microservices; serverless functions | "Modular monolith — we are two people" | Selected by user | ADR-001 | 2026-11-21 |
| ADR-003 | Payments and payouts | Foundational | Payment provider with split payouts; collect then pay sellers manually; each seller uses their own payment account | "Provider with split payouts" | Selected by user | ADR-001 | 2026-11-22 |
| ADR-004 | Data storage and seller isolation | Significant | One PostgreSQL database, one schema per module, seller ID on every row; database per module; document database | "One PostgreSQL database with schemas" | Selected by user | ADR-002 | 2026-11-23 |
| ADR-005 | Hosting platform | Significant | Managed application platform (PaaS); managed containers; self-managed virtual machines | "Managed platform" | Selected by user | ADR-002 | 2026-11-24 |
| ADR-006 | Operational defaults (detail batch 1) | Implementation detail | 8 proposed defaults, listed in the ADR | "Accept all except backups: keep 35 days, not 14" | User-authorised recommendation | ADR-004, ADR-005 | 2026-11-25 |
| ADR-007 | Gift cards | Significant | Build now; defer until after launch | "Defer — not needed for launch" | Deferred by user | ADR-003 | 2026-11-25 |
