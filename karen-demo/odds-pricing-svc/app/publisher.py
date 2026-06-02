"""Publishes priced odds to the downstream event bus (Service Bus).

Every successful pricing run produces one event. At peak (~3k/s) this is
the dominant write workload of the service.
"""

import json
import os

import structlog
from azure.identity.aio import DefaultAzureCredential
from azure.servicebus.aio import ServiceBusClient
from azure.servicebus import ServiceBusMessage

from app.models import PricedOdds

log = structlog.get_logger()

TOPIC_NAME = "priced-odds"
NAMESPACE_FQDN = os.getenv("SERVICEBUS_FQDN", "TBD-on-onboarding.servicebus.windows.net")


class OddsPublisher:
    def __init__(self) -> None:
        self._credential = DefaultAzureCredential()
        self._client = ServiceBusClient(
            fully_qualified_namespace=NAMESPACE_FQDN,
            credential=self._credential,
        )
        self._sender = self._client.get_topic_sender(topic_name=TOPIC_NAME)

    async def publish(self, priced: PricedOdds) -> None:
        msg = ServiceBusMessage(
            body=priced.model_dump_json(),
            content_type="application/json",
            subject=f"{priced.market_id}:{priced.selection_id}",
        )
        await self._sender.send_messages(msg)

    async def aclose(self) -> None:
        await self._sender.close()
        await self._client.close()
        await self._credential.close()
