# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .metric_ref import MetricRef
    from .subscription_ref import SubscriptionRef


@dataclasses.dataclass(kw_only=True)
class UnattributedMetricUsage(BaseModel):
    """A stretch of a metric's usage no subscription bills."""

    _JSON_KEYS: t.ClassVar[t.Mapping[str, str]] = {
        "from_": "from",
    }

    from_: datetime
    """The stretch's start, inclusive."""

    metric: MetricRef
    """The metric."""

    name: str
    """The metric's name."""

    quantity: Decimal
    """The usage no subscription bills, aggregated as the metric aggregates."""

    subscriptions: list[SubscriptionRef]
    """The subscriptions for a resource pricing the metric then, none of whose resources the
    usage is attributed to."""

    to: datetime
    """The stretch's end, exclusive."""
