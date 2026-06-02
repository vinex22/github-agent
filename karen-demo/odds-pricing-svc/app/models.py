"""Pydantic models for odds-pricing-svc."""

from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, Field


class PriceSignal(BaseModel):
    """Raw price tick from an upstream source."""

    market_id: str = Field(..., description="HKJC market identifier, e.g. 'HV-R3-WIN'")
    selection_id: str = Field(..., description="Horse / runner identifier")
    raw_price: Decimal
    received_at: datetime
    source: str = Field(..., description="Upstream source identifier")


class PricedOdds(BaseModel):
    """Output of the pricing engine — published to the event bus."""

    market_id: str
    selection_id: str
    decimal_odds: Decimal
    confidence: float = Field(..., ge=0.0, le=1.0)
    priced_at: datetime
    model_version: str


class HealthResponse(BaseModel):
    status: str
