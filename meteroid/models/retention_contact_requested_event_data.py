# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_ref import CustomerRef
    from .money import Money
    from .retention_offer import RetentionOffer
    from .retention_session_id import RetentionSessionId
    from .subscription import Subscription


@dataclasses.dataclass(kw_only=True)
class RetentionContactRequestedEventData(BaseModel):
    """A customer in the portal cancel flow asked to be contacted instead of cancelling: the
    subscription is kept."""

    customer: CustomerRef

    mrr: Money
    """The subscription's monthly recurring revenue when the contact was requested."""

    requested_at: datetime

    retention_offer: RetentionOffer
    """The contact offer the customer took, as shown."""

    session: RetentionSessionId
    """The cancel flow's session."""

    subscription: Subscription
    """The subscription, as `GET /subscriptions/{id}` reads it."""

    comment: str | None = None

    reason: str | None = None
    """The reason the customer picked."""
