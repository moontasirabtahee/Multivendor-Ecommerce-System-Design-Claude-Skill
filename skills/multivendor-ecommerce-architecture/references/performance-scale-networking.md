# Performance, scale and networking

## Performance and scale (Stage E)

- Express targets as percentiles (p95/p99) under a named workload, never as averages or adjectives.
- Peak load comes from a stated traffic profile (time of day, seasonality, campaigns). A single peak multiplier is a labelled planning simplification.
- Never derive server, VM or container counts from daily active users or RPS alone. Sizing needs a measured throughput benchmark at the agreed latency and error-rate targets, plus failover and deployment headroom.
- Little's Law (L = λW) is valid only with a stated system boundary and stable-flow assumption.
- Produce every number with `scripts/capacity_calc.py`, never by mental arithmetic.
- Identify the first likely bottleneck for each critical journey (browse, search, checkout) and how load testing will confirm it.
- Overload behaviour is part of the design: rate limits, throttling, back-pressure, and queue-based load levelling for work that can be deferred.

## Caching

For **every** cache (browser, CDN, reverse proxy, application, database), state:
1. what is cached and its key;
2. who invalidates it and when;
3. the maximum acceptable staleness, in user-visible terms (e.g. "a price change may show the old price for up to N minutes");
4. what happens on a cold cache, a failed cache and a stampede.

Prices, stock and anything money-related need an explicit staleness decision from the user.

## Networking and delivery (Stage H)

- Show which components are publicly reachable and why; everything else sits behind a trust boundary on the network diagram.
- Layer 4 vs Layer 7 load balancing, CDN pull vs push, and WAF placement are user decisions; present them with trade-offs.
- Seller bulk feeds (SFTP, API, file upload) are an integration and security decision, not a networking detail.
- Use the OSI model only as a teaching and troubleshooting aid, not as an architecture.
- Unchosen components stay neutral on diagrams, e.g. `Layer 7 load balancer — product pending`.
