#!/usr/bin/env python3
"""Reproducible capacity and cost model for the marketplace.

Usage:
    python scripts/capacity_calc.py INPUT.json            # markdown report to stdout
    python scripts/capacity_calc.py --example > model.json # write a starter input file

Standard library only. Exit code 0 = report produced, 1 = invalid input.

Rules this script enforces (from references/capacity-and-cost-method.md):
- A missing input is reported as missing. It is never filled with a default.
- Every input carries status "approved" or "provisional"; any output that
  depends on a provisional input is itself provisional.
- Storage and transfer are shown in both decimal (GB, 10^9 bytes) and
  binary (GiB, 2^30 bytes) units, because providers bill in either.
- No VM/container count is produced. Instance sizing needs a measured
  throughput benchmark, which is outside this model.
- Every unit price needs one of the four cost labels, a currency, a price
  date and a source. The total takes the weakest label of its parts.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

SECONDS_PER_DAY = 86_400
DAYS_PER_MONTH = 30.4375  # 365.25 / 12, stated so the monthly figure is reproducible
GB, GIB = 10**9, 2**30
COST_LABELS = ["Provider quote", "Public list-price estimate", "Modelled estimate", "Unverified placeholder"]

# name: (unit, meaning)
INPUTS = {
    "sessions_per_day": ("sessions/day", "customer + seller sessions on an average day"),
    "journeys_per_session": ("journeys/session", "browse, search, checkout... per session"),
    "requests_per_journey": ("requests/journey", "backend requests per journey (after client caching)"),
    "peak_to_average_ratio": ("ratio", "peak-interval RPS / average RPS from the stated traffic profile"),
    "time_in_system_s": ("s", "mean time a request spends inside the stated system boundary (Little's Law W)"),
    "records_per_day": ("records/day", "new durable records per day (orders, lines, events...)"),
    "avg_record_bytes": ("bytes", "average stored bytes per record"),
    "retention_days": ("days", "how long records are retained"),
    "storage_overhead_factor": ("multiplier", "indexes + replicas + backups + versions (1.0 = none)"),
    "avg_response_bytes": ("bytes", "average delivered bytes per request"),
    "cdn_cache_hit_ratio": ("0..1", "share of delivered bytes served from the CDN edge"),
}

EXAMPLE = {
    "model": "Example marketplace — baseline",
    "system_boundary": "Public HTTP API behind the load balancer; excludes CDN-served static assets",
    "inputs": {
        "sessions_per_day": {"value": 20000, "status": "provisional", "source": "Assumed for illustration"},
        "journeys_per_session": {"value": 3, "status": "provisional", "source": "Assumed for illustration"},
        "requests_per_journey": {"value": 12, "status": "provisional", "source": "Assumed for illustration"},
        "peak_to_average_ratio": {"value": 4, "status": "provisional", "source": "Planning simplification, no traffic profile yet"},
        "time_in_system_s": {"value": 0.25, "status": "provisional", "source": "No benchmark yet"},
        "records_per_day": {"value": 5000, "status": "provisional", "source": "Assumed"},
        "avg_record_bytes": {"value": 2048, "status": "provisional", "source": "Assumed"},
        "retention_days": {"value": 2555, "status": "provisional", "source": "7 years, pending accounting advice"},
        "storage_overhead_factor": {"value": 3, "status": "provisional", "source": "1 index + 1 replica + backups, assumed"},
        "avg_response_bytes": {"value": 40000, "status": "provisional", "source": "Assumed"},
        "cdn_cache_hit_ratio": {"value": 0.8, "status": "provisional", "source": "Assumed"},
    },
    "scenarios": {
        "peak season": {"sessions_per_day": 60000, "peak_to_average_ratio": 6},
        "cache degradation": {"cdn_cache_hit_ratio": 0.4},
    },
    "unit_prices": [
        {"metric": "origin_egress_gb_per_month", "price": 0.0, "currency": "GBP",
         "label": "Unverified placeholder", "date": "YYYY-MM-DD", "source": "Provider calculator required"}
    ],
}


class InputError(Exception):
    pass


def load_inputs(raw: dict) -> dict[str, dict]:
    inputs = raw.get("inputs")
    if not isinstance(inputs, dict):
        raise InputError("'inputs' must be an object; run with --example to see the format")
    out = {}
    for name, spec in inputs.items():
        if name not in INPUTS:
            raise InputError(f"unknown input '{name}'. Known inputs: {', '.join(INPUTS)}")
        if not isinstance(spec, dict) or "value" not in spec:
            raise InputError(f"input '{name}' must be an object with 'value', 'status' and 'source'")
        if spec.get("status") not in {"approved", "provisional"}:
            raise InputError(f"input '{name}' needs status 'approved' or 'provisional', got {spec.get('status')!r}")
        v = spec["value"]
        if not isinstance(v, (int, float)) or v < 0:
            raise InputError(f"input '{name}' must be a non-negative number, got {v!r}")
        if name == "cdn_cache_hit_ratio" and v > 1:
            raise InputError(f"cdn_cache_hit_ratio must be between 0 and 1, got {v}")
        out[name] = {"value": float(v), "status": spec["status"], "source": spec.get("source", "Not stated")}
    return out


def compute(inp: dict[str, dict]) -> list[dict]:
    """Return derived metrics. Each has key, label, value|None, unit, formula, depends, status, missing."""
    results: list[dict] = []
    values: dict[str, float] = {}

    def derive(key, label, unit, formula, depends, fn):
        missing = [d for d in depends if d not in inp and d not in values]
        provisional = any(
            (inp[d]["status"] == "provisional") if d in inp else (_status(results, d) == "provisional")
            for d in depends if d not in missing
        )
        value = None
        if not missing:
            args = {d: (inp[d]["value"] if d in inp else values[d]) for d in depends}
            value = fn(**args)
            values[key] = value
        results.append({"key": key, "label": label, "value": value, "unit": unit, "formula": formula,
                        "depends": depends, "missing": missing,
                        "status": "Not yet known" if missing else ("provisional" if provisional else "approved")})

    derive("requests_per_day", "Requests per day", "req/day",
           "sessions/day × journeys/session × requests/journey",
           ["sessions_per_day", "journeys_per_session", "requests_per_journey"],
           lambda sessions_per_day, journeys_per_session, requests_per_journey:
           sessions_per_day * journeys_per_session * requests_per_journey)
    derive("avg_rps", "Average RPS", "req/s", "requests/day ÷ 86,400 s",
           ["requests_per_day"], lambda requests_per_day: requests_per_day / SECONDS_PER_DAY)
    derive("peak_rps", "Peak RPS (planning simplification)", "req/s", "average RPS × peak-to-average ratio",
           ["avg_rps", "peak_to_average_ratio"], lambda avg_rps, peak_to_average_ratio: avg_rps * peak_to_average_ratio)
    derive("peak_concurrency", "Peak in-flight requests (Little's Law L = λW)", "requests",
           "peak RPS × time in system (s); valid only for the stated boundary at stable flow",
           ["peak_rps", "time_in_system_s"], lambda peak_rps, time_in_system_s: peak_rps * time_in_system_s)
    derive("stored_bytes", "Retained storage incl. overhead", "bytes",
           "records/day × bytes/record × retention days × overhead factor",
           ["records_per_day", "avg_record_bytes", "retention_days", "storage_overhead_factor"],
           lambda records_per_day, avg_record_bytes, retention_days, storage_overhead_factor:
           records_per_day * avg_record_bytes * retention_days * storage_overhead_factor)
    derive("storage_growth_gb_per_month", "Storage growth incl. overhead", "GB/month",
           "records/day × bytes/record × overhead × 30.4375 days ÷ 10^9",
           ["records_per_day", "avg_record_bytes", "storage_overhead_factor"],
           lambda records_per_day, avg_record_bytes, storage_overhead_factor:
           records_per_day * avg_record_bytes * storage_overhead_factor * DAYS_PER_MONTH / GB)
    derive("delivered_gb_per_month", "Total delivered transfer", "GB/month",
           "requests/day × bytes/response × 30.4375 ÷ 10^9",
           ["requests_per_day", "avg_response_bytes"],
           lambda requests_per_day, avg_response_bytes: requests_per_day * avg_response_bytes * DAYS_PER_MONTH / GB)
    derive("origin_egress_gb_per_month", "Origin egress after CDN", "GB/month",
           "delivered GB/month × (1 − cache hit ratio)",
           ["delivered_gb_per_month", "cdn_cache_hit_ratio"],
           lambda delivered_gb_per_month, cdn_cache_hit_ratio: delivered_gb_per_month * (1 - cdn_cache_hit_ratio))
    return results


def _status(results, key):
    return next((r["status"] for r in results if r["key"] == key), "Not yet known")


def fmt(value: float | None, unit: str) -> str:
    if value is None:
        return "—"
    if unit == "bytes":
        return f"{value / GB:,.2f} GB ({value / GIB:,.2f} GiB)"
    if unit.startswith("GB"):
        return f"{value:,.2f} {unit} ({value * GB / GIB:,.2f} GiB{unit[2:]})"
    return f"{value:,.2f} {unit}" if value < 1000 else f"{value:,.0f} {unit}"


def cost_section(prices: list, results: list[dict]) -> list[str]:
    lines = ["", "## Cost", "", "| Metric | Quantity | Unit price | Monthly cost | Label | Price date | Source |",
             "|---|---|---|---|---|---|---|"]
    by_key = {r["key"]: r for r in results}
    totals: dict[str, float] = {}
    weakest = 0
    for p in prices:
        for field in ("metric", "price", "currency", "label", "date", "source"):
            if field not in p:
                raise InputError(f"unit price entry {p} is missing '{field}'")
        if p["label"] not in COST_LABELS:
            raise InputError(f"unit price label {p['label']!r} must be one of: {', '.join(COST_LABELS)}")
        metric = by_key.get(p["metric"])
        if metric is None:
            raise InputError(f"unit price metric {p['metric']!r} unknown; priceable metrics: "
                             + ", ".join(k for k in by_key if k.endswith('_per_month')))
        if metric["value"] is None:
            lines.append(f"| {metric['label']} | Not yet known | {p['price']} {p['currency']} | Not yet known | "
                         f"{p['label']} | {p['date']} | {p['source']} |")
            continue
        cost = metric["value"] * p["price"]
        totals[p["currency"]] = totals.get(p["currency"], 0) + cost
        # A total built from modelled quantities can never be better than "Modelled estimate" (index 2).
        weakest = max(weakest, COST_LABELS.index(p["label"]), 2)
        lines.append(f"| {metric['label']} | {fmt(metric['value'], metric['unit'])} | {p['price']} {p['currency']}/GB | "
                     f"{cost:,.2f} {p['currency']} | {p['label']} | {p['date']} | {p['source']} |")
    for cur, total in totals.items():
        lines.append(f"\n**Total (priced items only): {total:,.2f} {cur}/month — {COST_LABELS[weakest]}.** "
                     "Computed from modelled quantities, so it is never better than a Modelled estimate. "
                     "Excludes payment processing, tax, support, SaaS and labour unless listed above.")
    return lines


def report(raw: dict) -> str:
    base = load_inputs(raw)
    out = [f"# Capacity model: {raw.get('model', 'Untitled')}", "",
           f"**System boundary:** {raw.get('system_boundary', 'NOT STATED — Little’s Law result is not valid until a boundary is stated')}",
           "", "All outputs are `Modelled estimate`s. No instance or container count is derived: sizing requires a "
           "throughput benchmark at the agreed latency and error-rate targets.", "", "## Inputs", "",
           "| Input | Value | Unit | Status | Source |", "|---|---|---|---|---|"]
    for name, (unit, meaning) in INPUTS.items():
        if name in base:
            b = base[name]
            out.append(f"| {name} | {b['value']:g} | {unit} | {b['status']} | {b['source']} |")
        else:
            out.append(f"| {name} | **Not yet known** | {unit} | missing | {meaning} |")

    results = compute(base)
    out += ["", "## Baseline outputs", "", "| Output | Value | Formula | Status |", "|---|---|---|---|"]
    for r in results:
        status = r["status"] if not r["missing"] else "Not yet known — missing " + ", ".join(r["missing"])
        out.append(f"| {r['label']} | {fmt(r['value'], r['unit'])} | {r['formula']} | {status} |")

    scenarios = raw.get("scenarios") or {}
    if scenarios:
        keys = [r["key"] for r in results]
        out += ["", "## Scenarios", "", "| Output | baseline | " + " | ".join(scenarios) + " |",
                "|---|---" + "|---" * len(scenarios) + "|"]
        runs = []
        for name, overrides in scenarios.items():
            inp = {k: dict(v) for k, v in base.items()}
            for k, v in overrides.items():
                if k not in INPUTS:
                    raise InputError(f"scenario '{name}' overrides unknown input '{k}'")
                inp[k] = {"value": float(v), "status": "provisional", "source": f"scenario '{name}'"}
            runs.append({r["key"]: r for r in compute(inp)})
        for i, k in enumerate(keys):
            row = [fmt(results[i]["value"], results[i]["unit"])] + [fmt(run[k]["value"], run[k]["unit"]) for run in runs]
            out.append(f"| {results[i]['label']} | " + " | ".join(row) + " |")
        out.append("\nScenario overrides are always provisional.")

    if raw.get("unit_prices"):
        out += cost_section(raw["unit_prices"], results)
    return "\n".join(out) + "\n"


def main(argv: list[str]) -> int:
    sys.stdout.reconfigure(encoding="utf-8")  # Windows consoles default to cp1252
    if len(argv) == 2 and argv[1] == "--example":
        print(json.dumps(EXAMPLE, indent=2, ensure_ascii=False))
        return 0
    if len(argv) != 2 or argv[1] in {"-h", "--help"}:
        print(__doc__)
        return 1
    try:
        raw = json.loads(Path(argv[1]).read_text(encoding="utf-8-sig"))  # -sig tolerates a PowerShell BOM
        print(report(raw), end="")
        return 0
    except FileNotFoundError:
        print(f"Input file not found: {argv[1]}. Create one with: python scripts/capacity_calc.py --example > model.json")
    except json.JSONDecodeError as e:
        print(f"Input is not valid JSON: {e}")
    except InputError as e:
        print(f"Invalid input: {e}")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
