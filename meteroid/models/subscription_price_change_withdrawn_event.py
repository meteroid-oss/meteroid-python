# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .event_id import EventId
    from .price_change_event_data import PriceChangeEventData


@dataclasses.dataclass(kw_only=True)
class SubscriptionPriceChangeWithdrawnEvent(BaseModel):
    """The payload of `subscription.price_change.withdrawn` in API v2's shape, sent to an endpoint whose `api_version` is `2026-12-04` or later; `data` is a `PriceChangeEventData`."""

    api_version: str
    """The version the payload is rendered at: the endpoint's `api_version` when the event was processed."""

    created_at: datetime
    """When the event was recorded."""

    data: PriceChangeEventData

    id: EventId
    """The event's id, also its `webhook-id` header: the same on every retry and to every endpoint."""

    type: t.Literal["subscription.price_change.withdrawn"] = (
        "subscription.price_change.withdrawn"
    )
    """The event type, which tells the payloads of `WebhookEvent` apart."""
