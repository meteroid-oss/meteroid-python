# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .event_cost import EventCost


@dataclasses.dataclass(kw_only=True)
class UsageEvent(BaseModel):
    """A usage event a metric read, as metering keeps it."""

    id: str
    """The id the event was ingested with."""

    properties: dict[str, str]
    """Its properties, each value as text."""

    timestamp: datetime
    """When it happened: the `timestamp` it was ingested with."""

    cost: EventCost | None = None
    """Per-unit prices and rates by dimension only: absent for prices depending on the whole
    period's usage, and for a metric whose unit conversion rounds."""

    quantity: Decimal | None = None
    """The billed units it adds; absent when the aggregation cannot be split per event, or the
    event does not count."""
