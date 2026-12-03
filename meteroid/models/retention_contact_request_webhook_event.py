# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_id import CustomerId
    from .event_id import EventId
    from .event_type import EventType
    from .retention_session_id import RetentionSessionId
    from .subscription_id import SubscriptionId


@dataclasses.dataclass(kw_only=True)
class RetentionContactRequestWebhookEvent(BaseModel):
    """The `RetentionContactRequestWebhookEvent` object."""

    currency: str

    customer_id: CustomerId

    mrr_cents: int
    """The subscription's MRR when the contact was requested, in minor units of `currency`."""

    requested_at: datetime

    session_id: RetentionSessionId

    subscription_id: SubscriptionId

    id: EventId

    timestamp: datetime

    type: EventType

    comment: str | None = None

    offer_title: str | None = None
    """The contact offer's title, as the customer was shown it."""

    reason: str | None = None
    """The reason the customer picked."""
