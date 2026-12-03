# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_id import CustomerId
    from .retention_session_id import RetentionSessionId
    from .subscription_id import SubscriptionId


@dataclasses.dataclass(kw_only=True)
class RetentionContactRequestEventData(BaseModel):
    """A customer took the cancel flow's contact offer: the subscription is kept, your team is to
    reach out."""

    currency: str

    customer_id: CustomerId

    mrr_cents: int
    """The subscription's MRR when the contact was requested, in minor units of `currency`."""

    requested_at: datetime

    session_id: RetentionSessionId

    subscription_id: SubscriptionId

    comment: str | None = None

    offer_title: str | None = None
    """The contact offer's title, as the customer was shown it."""

    reason: str | None = None
    """The reason the customer picked."""
