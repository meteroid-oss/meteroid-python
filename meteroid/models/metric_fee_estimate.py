# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .event_cost import EventCost
    from .metric_ref import MetricRef


@dataclasses.dataclass(kw_only=True)
class MetricFeeEstimate(BaseModel):
    """What one metric would bill for the event."""

    metric: MetricRef
    """The metric."""

    name: str
    """The metric's name."""

    fees: list[EventCost] | None = None
    """What it adds to the next invoice, by currency or credit unit, before discounts and credits;
    absent with `quantity`."""

    quantity: Decimal | None = None
    """The billed units the event adds (0 without the property it sums, as metering counts it);
    absent when the metric does not add events up (max, latest, mean, unique count)."""
