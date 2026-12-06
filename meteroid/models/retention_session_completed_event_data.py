# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date, datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_ref import CustomerRef
    from .retention_offer import RetentionOffer
    from .retention_outcome import RetentionOutcome
    from .retention_session_id import RetentionSessionId
    from .subscription import Subscription


@dataclasses.dataclass(kw_only=True)
class RetentionSessionCompletedEventData(BaseModel):
    """A customer finished the portal cancel flow: kept by an offer, asking to be contacted, or
    cancelled."""

    completed_at: datetime

    customer: CustomerRef

    outcome: RetentionOutcome

    session: RetentionSessionId
    """The cancel flow's session."""

    subscription: Subscription
    """The subscription, as `GET /subscriptions/{id}` reads it."""

    comment: str | None = None

    effective_date: date | None = None
    """When the accepted offer or the cancellation takes effect."""

    reason: str | None = None
    """The reason the customer picked."""

    retention_offer: RetentionOffer | None = None
    """The cancel flow's offer accepted, or the one declined before cancelling."""
