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
    from .retention_offer_kind import RetentionOfferKind
    from .retention_outcome import RetentionOutcome
    from .retention_session_id import RetentionSessionId
    from .subscription_id import SubscriptionId


@dataclasses.dataclass(kw_only=True)
class RetentionSessionWebhookEvent(BaseModel):
    """The `RetentionSessionWebhookEvent` object."""

    completed_at: datetime

    customer_id: CustomerId

    outcome: RetentionOutcome

    session_id: RetentionSessionId

    subscription_id: SubscriptionId

    id: EventId

    timestamp: datetime

    type: EventType

    comment: str | None = None

    effective_date: date | None = None
    """When the accepted offer or the cancellation takes effect."""

    offer_kind: RetentionOfferKind | None = None
    """The offer accepted, or the one declined before cancelling."""

    offer_title: str | None = None

    reason: str | None = None
    """The reason the customer picked."""
