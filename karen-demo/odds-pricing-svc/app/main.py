"""odds-pricing-svc — entry point.

Consumes upstream price signals, prices each one against the in-house model,
persists the latest snapshot per market, and publishes priced odds to the
internal event bus for downstream consumers.
"""

from contextlib import asynccontextmanager

import structlog
from fastapi import FastAPI

from app.models import HealthResponse, PriceSignal, PricedOdds
from app.odds_client import OddsAPIClient
from app.pricing import PricingEngine
from app.publisher import OddsPublisher
from app.snapshot_store import SnapshotStore

log = structlog.get_logger()


@asynccontextmanager
async def lifespan(app: FastAPI):
    log.info("odds_pricing_svc.starting")
    app.state.odds_api = OddsAPIClient()
    app.state.snapshots = SnapshotStore()
    app.state.publisher = OddsPublisher()
    app.state.engine = PricingEngine(
        odds_api=app.state.odds_api,
        snapshots=app.state.snapshots,
        publisher=app.state.publisher,
    )
    await app.state.odds_api.warm_cache()
    yield
    log.info("odds_pricing_svc.shutting_down")
    await app.state.publisher.aclose()
    await app.state.odds_api.aclose()


app = FastAPI(title="odds-pricing-svc", lifespan=lifespan)


@app.get("/healthz", response_model=HealthResponse)
async def healthz() -> HealthResponse:
    return HealthResponse(status="ok")


@app.post("/signal", response_model=PricedOdds)
async def ingest_signal(signal: PriceSignal) -> PricedOdds:
    """Hot path. Called for every upstream price tick (~3k/s peak)."""
    priced = await app.state.engine.price(signal)
    return priced
