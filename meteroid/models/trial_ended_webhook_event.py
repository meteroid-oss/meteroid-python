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
    from .trial_end_outcome import TrialEndOutcome


@dataclasses.dataclass(kw_only=True)
class TrialEndedWebhookEvent(BaseModel):
    """The `TrialEndedWebhookEvent` object."""

    customer_id: CustomerId

    ended_at: datetime

    outcome: TrialEndOutcome

    subscription_id: SubscriptionId

    trial_end: date
    """The trial's end, exclusive."""

    id: EventId

    timestamp: datetime

    type: EventType

    trial_offer_id: str | None = None
    """The trial offer it was redeemed from."""
