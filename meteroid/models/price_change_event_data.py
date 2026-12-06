# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_ref import CustomerRef
    from .price_change import PriceChange
    from .subscription import Subscription


@dataclasses.dataclass(kw_only=True)
class PriceChangeEventData(BaseModel):
    """A rollout's price change on a subscription: written on it to apply on its date
    (`subscription.price_change.scheduled`), in force (`.applied`), or withdrawn before it
    (`.withdrawn`; a ramp withdrawn after its first step stays at that step's prices)."""

    customer: CustomerRef

    occurred_at: datetime

    price_change: PriceChange

    subscription: Subscription
    """The subscription, as `GET /subscriptions/{id}` reads it."""
