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
    from .quote_id import QuoteId
    from .subscription_id import SubscriptionId


@dataclasses.dataclass(kw_only=True)
class QuoteEvent(BaseModel):
    """The `QuoteEvent` object."""

    customer_id: CustomerId

    quote_id: QuoteId

    id: EventId

    timestamp: datetime

    type: EventType

    subscription_id: SubscriptionId | None = None
