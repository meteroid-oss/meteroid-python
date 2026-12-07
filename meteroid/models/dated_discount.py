# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .subscription_price_component_id import SubscriptionPriceComponentId
    from .timeline_item_id import TimelineItemId


@dataclasses.dataclass(kw_only=True)
class DatedDiscount(BaseModel):
    """A percentage off one charge for a window."""

    charge: SubscriptionPriceComponentId

    end_date: date
    """Exclusive."""

    id: TimelineItemId

    label: str | None

    name: str | None

    percent: Decimal
    """Above 0, at most 100: `"20"` is 20%."""

    prorated: bool

    reason: str | None

    start_date: date
