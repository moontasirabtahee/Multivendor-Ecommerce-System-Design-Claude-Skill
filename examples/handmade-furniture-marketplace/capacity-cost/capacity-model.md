# Capacity model: Oak & Thread — launch year

**System boundary:** Web application behind the CDN; excludes CDN-served images

All outputs are `Modelled estimate`s. No instance or container count is derived: sizing requires a throughput benchmark at the agreed latency and error-rate targets.

## Inputs

| Input | Value | Unit | Status | Source |
|---|---|---|---|---|
| sessions_per_day | 3000 | sessions/day | provisional | Founder estimate from seller social-media audiences |
| journeys_per_session | 2 | journeys/session | provisional | Assumed |
| requests_per_journey | 15 | requests/journey | provisional | Assumed |
| peak_to_average_ratio | 5 | ratio | provisional | Evening and weekend peaks, assumed |
| time_in_system_s | 0.3 | s | provisional | No benchmark yet |
| records_per_day | 400 | records/day | provisional | Orders, events and ledger entries, assumed |
| avg_record_bytes | 4096 | bytes | provisional | Assumed |
| retention_days | 2555 | days | approved | 7 years, approved by founder for accounting records |
| storage_overhead_factor | 3 | multiplier | provisional | Indexes, replica and backups, assumed |
| avg_response_bytes | 60000 | bytes | provisional | Assumed |
| cdn_cache_hit_ratio | 0.85 | 0..1 | provisional | Assumed |

## Baseline outputs

| Output | Value | Formula | Status |
|---|---|---|---|
| Requests per day | 90,000 req/day | sessions/day × journeys/session × requests/journey | provisional |
| Average RPS | 1.04 req/s | requests/day ÷ 86,400 s | provisional |
| Peak RPS (planning simplification) | 5.21 req/s | average RPS × peak-to-average ratio | provisional |
| Peak in-flight requests (Little's Law L = λW) | 1.56 requests | peak RPS × time in system (s); valid only for the stated boundary at stable flow | provisional |
| Retained storage incl. overhead | 12.56 GB (11.70 GiB) | records/day × bytes/record × retention days × overhead factor | provisional |
| Storage growth incl. overhead | 0.15 GB/month (0.14 GiB/month) | records/day × bytes/record × overhead × 30.4375 days ÷ 10^9 | provisional |
| Total delivered transfer | 164.36 GB/month (153.07 GiB/month) | requests/day × bytes/response × 30.4375 ÷ 10^9 | provisional |
| Origin egress after CDN | 24.65 GB/month (22.96 GiB/month) | delivered GB/month × (1 − cache hit ratio) | provisional |

## Scenarios

| Output | baseline | Christmas peak |
|---|---|---|
| Requests per day | 90,000 req/day | 360,000 req/day |
| Average RPS | 1.04 req/s | 4.17 req/s |
| Peak RPS (planning simplification) | 5.21 req/s | 33.33 req/s |
| Peak in-flight requests (Little's Law L = λW) | 1.56 requests | 10.00 requests |
| Retained storage incl. overhead | 12.56 GB (11.70 GiB) | 12.56 GB (11.70 GiB) |
| Storage growth incl. overhead | 0.15 GB/month (0.14 GiB/month) | 0.15 GB/month (0.14 GiB/month) |
| Total delivered transfer | 164.36 GB/month (153.07 GiB/month) | 657.45 GB/month (612.30 GiB/month) |
| Origin egress after CDN | 24.65 GB/month (22.96 GiB/month) | 98.62 GB/month (91.84 GiB/month) |

Scenario overrides are always provisional.
