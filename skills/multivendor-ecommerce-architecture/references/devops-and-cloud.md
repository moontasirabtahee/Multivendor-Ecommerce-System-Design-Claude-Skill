# DevOps, infrastructure and cloud

## Before naming any tool or provider

Ask the user about preferred or mandated cloud, team skills, existing tooling, budget and regulatory constraints. Tool and provider names are examples until the user chooses.

## Infrastructure decisions (Stage I)

- Compare VMs, containers and serverless by the **operational burden the team takes on** (patching, scaling, on-call, debugging), not only by features.
- Kubernetes, service mesh, multi-cloud, multi-region and GitOps controllers each need a named requirement that justifies their cost. Without one, present the simpler option alongside.
- Infrastructure as Code is expected for anything beyond a prototype; which tool is the user's choice.
- A CI/CD design must include build, test, security scan, release, deploy, post-deploy verification **and rollback**. A pipeline without a rollback path is incomplete.
- Secrets never live in repositories, images or pipeline logs; the secret store is a user decision.
- Observability (logs, metrics, traces) is specified with the reliability design (see the Stage F/G reference in the routing table), not invented here.

## Cloud design patterns

Apply a pattern (deployment stamps/cells, geodes, throttling, health endpoint monitoring, queue-based load levelling, competing consumers, circuit breaker, leader election, scheduler-agent-supervisor) only when you can name the requirement or quality scenario it serves. Write that link into the ADR.

## Provider-neutral first (start of Stage J)

Describe needs in neutral terms first, e.g. "managed relational database with zone-redundant standby, point-in-time restore of N days". Map them to named provider services only when the user asks, or when the cloud decision is reached. Pricing and SKU comparison then follow the Stage J capacity-and-cost reference (see the routing table in SKILL.md).
