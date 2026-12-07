# this file is @generated
from __future__ import annotations

import dataclasses
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class UsageGroup(BaseModel):
    """The usage of one group of a metric's dimensions."""

    dimensions: dict[str, str]
    """The value of each dimension the metric groups by, by dimension."""

    quantity: Decimal
    """The group's usage, aggregated as the metric aggregates."""
