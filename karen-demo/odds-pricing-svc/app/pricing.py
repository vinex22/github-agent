"""Core pricing engine for the signal pricing path.

Every PriceSignal in:
  1. is enriched against the latest market context (from the in-memory cache,
     refreshed periodically from the internal odds API),
  2. is run through the pricing model,
  3. has its latest snapshot persisted,
  4. is published to the downstream event bus.
"""

from datetime import datetime, timezone
from decimal import Decimal

import structlog

from app.models import PriceSignal, PricedOdds
from app.odds_client import OddsAPIClient
from app.publisher import OddsPublisher
from app.snapshot_store import SnapshotStore

log = structlog.get_logger()

MODEL_VERSION = "pricing-2026.04"


class PricingEngine:
    def __init__(
        self,
        odds_api: OddsAPIClient,
        snapshots: SnapshotStore,
        publisher: OddsPublisher,
    ):
        self._odds_api = odds_api
        self._snapshots = snapshots
        self._publisher = publisher

    async def price(self, signal: PriceSignal) -> PricedOdds:
        market = self._odds_api.get_cached_market(signal.market_id)
        # Simplified pricing: weight raw signal against the cached market floor.
        floor = market.get("floor_price", Decimal("1.01"))
        weighted = max(Decimal(str(signal.raw_price)) * Decimal("0.97"), floor)

        priced = PricedOdds(
            market_id=signal.market_id,
            selection_id=signal.selection_id,
            decimal_odds=weighted,
            confidence=0.92,
            priced_at=datetime.now(timezone.utc),
            model_version=MODEL_VERSION,
        )

        # Latest snapshot per (market, selection).
        await self._snapshots.upsert(priced)

        # Fan out to downstream consumers via the event bus.
        await self._publisher.publish(priced)

        return priced
