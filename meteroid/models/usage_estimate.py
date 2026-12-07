# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .event_cost import EventCost
    from .metric_fee_estimate import MetricFeeEstimate


@dataclasses.dataclass(kw_only=True)
class UsageEstimate(BaseModel):
    """What an event would add to the subscription's next invoice, were it ingested now."""

    complete: bool
    """False when a metric's fee could not be estimated: `totals` then leaves it out."""

    computed_at: datetime
    """When the usage it adds to was read."""

    metrics: list[MetricFeeEstimate]
    """The metrics that would bill it; empty when none would: filtered out, outside the
    subscription's scope, or nothing invoiced (a subscription cancelled or paused). Empty means
    "not billed", not "free"."""

    timestamp: datetime
    """The time the event is priced at."""

    totals: list[EventCost]
    """The metrics' fees added up, per currency or credit unit."""
