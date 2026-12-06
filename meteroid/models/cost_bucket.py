# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .usage_amount import UsageAmount


@dataclasses.dataclass(kw_only=True)
class CostBucket(BaseModel):
    """A bucket of usage and what it costs, priced as its invoice line prices it."""

    exact: bool
    """False when the price depends on the whole period's usage (tiers, volume, packages,
    levels): the cost is then what the bucket adds to the period's price so far."""

    quantity: Decimal
    """The bucket's usage, aggregated as the metric aggregates."""

    start: datetime
    """When the bucket starts; it lasts the read's `granularity`."""

    cost: UsageAmount | None = None
    """Rounded to the minor unit, so a period's buckets add up to what it invoices. Absent when
    the aggregation cannot be priced per bucket."""

    group: str | None = None
    """The value of `group_by`; absent when not grouped, or for usage without the property."""
