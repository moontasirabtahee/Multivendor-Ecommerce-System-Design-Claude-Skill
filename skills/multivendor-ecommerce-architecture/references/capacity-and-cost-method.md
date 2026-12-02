# Capacity and cost

## Use the calculator

Produce every capacity, storage, transfer and cost number with the script. Never calculate by hand.

```bash
python scripts/capacity_calc.py --example > project-workspace/architecture/capacity-cost/model.json
# edit model.json with the user's inputs, then:
python scripts/capacity_calc.py project-workspace/architecture/capacity-cost/model.json > project-workspace/architecture/capacity-cost/capacity-model.md
```

The script reports missing inputs as `Not yet known` instead of defaulting them, carries `approved` / `provisional` status through to every output, shows GB and GiB side by side, refuses unlabelled prices, and never outputs an instance count. If it rejects an input, fix the input; do not work around the script.

Inputs it does not model yet (seller counts, read/write mix, search indexing load, media volume, database connections and IOPS) are reasoned about separately in prose, with formulas and units written out, and are labelled `Modelled estimate`.

## Rules

- Unknown inputs stay unknown or are marked provisional. Never silently promote an assumption to approved.
- Never derive VM or container counts from RPS. Use a throughput benchmark at the agreed latency and error targets, plus failover and deployment headroom. Size web/API, workers, search and media jobs separately.
- For databases, consider CPU, memory, connections, transaction rate, IOPS, throughput, HA standby, read replicas, backups, retention and cross-zone/region transfer. An HA standby is not automatically a read replica.

## Scenarios

At minimum: baseline, low demand, growth, peak, cache degradation, database growth, zone failure, and regional recovery if multi-region is in scope. Put them in the `scenarios` block of the model file.

## Provider comparison (Stage J)

Name provider services only once the user asks or the cloud decision is reached. For each line item record: region · service and exact tier/SKU · CPU/memory · storage/IOPS/throughput · request and operation volume · egress · availability topology · backups and retention · billing mode · price date and currency · discounts, support and taxes · source · operational burden and lock-in.

If a regional price cannot be verified, use `Unverified placeholder` and say "provider calculator required".

## Cost labels

Every money figure carries exactly one label: `Provider quote`, `Public list-price estimate`, `Modelled estimate` or `Unverified placeholder`. A total takes the weakest label of its parts. Never present a modelled estimate as a bill or quote. The dossier validator rejects unlabelled money figures in `capacity-cost/`.

## Unit economics and exclusions

Where useful: infrastructure cost per successful order, per active customer, per 1,000 requests, storage per active product, CDN cost per delivered GB, and the incremental cost of growth. Exclude payment processing, tax, payroll, support, third-party SaaS and engineering labour unless the scope explicitly includes them, and say so beside the figure.
