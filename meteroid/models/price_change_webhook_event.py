# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date, datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_id import CustomerId
    from .event_id import EventId
    from .event_type import EventType
    from .price_change_line import PriceChangeLine
    from .rollout_id import RolloutId
    from .subscription_id import SubscriptionId


@dataclasses.dataclass(kw_only=True)
class PriceChangeWebhookEvent(BaseModel):
    """The `PriceChangeWebhookEvent` object."""

    currency: str

    customer_id: CustomerId

    effective_date: date
    """When the whole change is in force: a renewal, or a contract's term end."""

    lines: list[PriceChangeLine]

    occurred_at: datetime

    period_months: int
    """Months in the billing period the amounts are of."""

    rollout_id: RolloutId

    subscription_id: SubscriptionId

    id: EventId

    timestamp: datetime

    type: EventType

    after_amount: int | None = None
    """The same after the change."""

    before_amount: int | None = None
    """A billing period's recurring amount before the change, in minor units, coupons taken off
    and usage aside; absent when the date is past what can be projected."""

    first_step_amount: int | None = None
    """The same at a ramp's first step."""

    ramp_from: date | None = None
    """A ramp's first step, half of each price change, before `effective_date`."""
