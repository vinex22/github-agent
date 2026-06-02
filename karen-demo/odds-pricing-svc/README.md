# odds-pricing-svc

A real-time odds pricing service for the racing-odds team.

> **What this service does:** consumes raw price signals from upstream sources, runs the in-house pricing model on every signal, and publishes updated odds to downstream consumers (web, mobile, settlement) via the internal event bus.

## Runtime profile

| Dimension | Reality |
|-----------|---------|
| Throughput target | ~3,000 price updates / second peak |
| Latency budget | < 50ms p99 from signal-in to event-out |
| Per-signal work | Price calculation, latest snapshot upsert, downstream event publish |
| Persistence | Latest-price snapshot per market/selection, read by key and updated on every accepted signal |
| Failure mode | Stale prices are worse than missing prices |

## What it depends on

- **Internal odds API** (`odds.internal.hkjc/v2`) — read-only, called once at startup and on cache refresh
- **Upstream signal feed** — push-based, JSON over WebSocket (mocked in this repo)
- **Downstream event bus** — for publishing priced odds to consumers

## Local dev

```bash
uv venv
uv sync
uv run uvicorn app.main:app --reload
```

> ⚠ This service has not yet been onboarded to the platform. We're standing it up now.

## Owner

Karen Wong · Pricing & Risk team · `karen.wong@hkjc.example`
