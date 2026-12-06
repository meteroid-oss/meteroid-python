# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .metric_ref import MetricRef
    from .usage_amount import UsageAmount
    from .usage_group import UsageGroup


@dataclasses.dataclass(kw_only=True)
class MetricUsage(BaseModel):
    """One metric's usage over the report's range."""

    groups: list[UsageGroup]
    """The usage by the values of the metric's dimensions."""

    metric: MetricRef
    """The metric."""

    name: str
    """The metric's name."""

    quantity: Decimal
    """The usage, aggregated as the metric aggregates."""

    costs: list[UsageAmount] | None = None
    """Beta, on a subscription's current period only: what the usage adds so far to its next
    invoice, before discounts and credits; empty while it bills nothing (a free trial)."""

    projected_costs: list[UsageAmount] | None = None
    """Beta: what `costs` would reach at that pace, each usage window priced whole as its invoice
    prices it (tiers and volumes included). Usage priced in credit counts its credits: the
    money billed once the wallet runs out is not projected."""

    projected_quantity: Decimal | None = None
    """Beta, on a subscription's current period only: `quantity` at its pace so far, at the
    period's end. Sums and counts grow linearly; max, latest, mean and unique counts stay as
    they are. Absent until an hour and 5% of every usage window have elapsed."""
