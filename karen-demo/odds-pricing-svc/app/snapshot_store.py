"""Latest-price snapshot store. Read-by-key, write-on-every-update.

Keyed by (market_id, selection_id). Hot writes; reads are sparse (used by
recovery and by downstream consumers that missed an event).
"""

import os

from azure.cosmos.aio import CosmosClient
from azure.identity.aio import DefaultAzureCredential

from app.models import PricedOdds

ACCOUNT_URL = os.getenv("COSMOS_URL", "https://TBD-on-onboarding.documents.azure.com:443/")
DATABASE = "pricing"
CONTAINER = "latest_snapshots"


class SnapshotStore:
    def __init__(self) -> None:
        self._credential = DefaultAzureCredential()
        self._client = CosmosClient(ACCOUNT_URL, credential=self._credential)
        self._container = (
            self._client
            .get_database_client(DATABASE)
            .get_container_client(CONTAINER)
        )

    async def upsert(self, priced: PricedOdds) -> None:
        doc = priced.model_dump(mode="json")
        doc["id"] = f"{priced.market_id}:{priced.selection_id}"
        doc["pk"] = priced.market_id  # partition by market for hot write fan-out
        await self._container.upsert_item(doc)
