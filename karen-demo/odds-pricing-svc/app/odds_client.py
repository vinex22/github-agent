"""Client for the internal odds API. Read-only.

Called once at startup to warm a local cache of market metadata
(floor prices, market state, selection lists). Refreshed periodically.
"""

import asyncio
import os
from decimal import Decimal

import httpx
import structlog

log = structlog.get_logger()

ODDS_API_BASE = os.getenv("ODDS_API_BASE", "https://odds.internal.hkjc/v2")
REFRESH_INTERVAL_SECONDS = 60


class OddsAPIClient:
    def __init__(self) -> None:
        self._http = httpx.AsyncClient(base_url=ODDS_API_BASE, timeout=5.0)
        self._cache: dict[str, dict] = {}
        self._refresh_task: asyncio.Task | None = None

    async def warm_cache(self) -> None:
        await self._refresh()
        self._refresh_task = asyncio.create_task(self._refresh_loop())

    async def _refresh_loop(self) -> None:
        while True:
            await asyncio.sleep(REFRESH_INTERVAL_SECONDS)
            try:
                await self._refresh()
            except Exception:
                log.exception("odds_api.refresh_failed")

    async def _refresh(self) -> None:
        resp = await self._http.get("/markets/active")
        resp.raise_for_status()
        for market in resp.json()["markets"]:
            self._cache[market["id"]] = {
                "floor_price": Decimal(market["floor_price"]),
                "state": market["state"],
            }

    def get_cached_market(self, market_id: str) -> dict:
        return self._cache.get(market_id, {"floor_price": Decimal("1.01"), "state": "unknown"})

    async def aclose(self) -> None:
        if self._refresh_task:
            self._refresh_task.cancel()
        await self._http.aclose()
