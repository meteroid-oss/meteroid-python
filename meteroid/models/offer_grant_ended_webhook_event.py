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
    from .offer_grant_end_reason import OfferGrantEndReason
    from .offer_grant_id import OfferGrantId
    from .offer_grant_type import OfferGrantType
    from .offer_id import OfferId
    from .subscription_id import SubscriptionId


@dataclasses.dataclass(kw_only=True)
class OfferGrantEndedWebhookEvent(BaseModel):
    """The `OfferGrantEndedWebhookEvent` object."""

    customer_id: CustomerId

    ended_at: datetime

    grant_id: OfferGrantId

    offer_id: OfferId

    reason: OfferGrantEndReason

    subscription_id: SubscriptionId

    id: EventId

    timestamp: datetime

    type: EventType

    kind: OfferGrantType | None = None
    """What it gave; absent for a kind this version does not know."""
