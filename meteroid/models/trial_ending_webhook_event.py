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
    from .subscription_id import SubscriptionId


@dataclasses.dataclass(kw_only=True)
class TrialEndingWebhookEvent(BaseModel):
    """The `TrialEndingWebhookEvent` object."""

    customer_id: CustomerId

    free: bool
    """Whether the trial billed nothing: always for a trial started now."""

    subscription_id: SubscriptionId

    trial_end: date
    """The trial's end, exclusive."""

    id: EventId

    timestamp: datetime

    type: EventType

    billing_starts_on: date | None = None
    """When billing starts, the trial converting at its end; absent when its end cancels the
    subscription or waits for a decision."""

    has_payment_method: bool | None = None
    """Whether the subscription has a payment method it is charged or invoiced with."""

    trial_offer_id: str | None = None
    """The trial offer it was redeemed from."""
