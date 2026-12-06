# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .event_id import EventId
    from .previous_attributes import PreviousAttributes
    from .subscription import Subscription


@dataclasses.dataclass(kw_only=True)
class SubscriptionUpdatedEvent(BaseModel):
    """The payload of `subscription.updated` in API v2's shape, sent to an endpoint whose `api_version` is `2026-12-04` or later; `data` is a `Subscription`."""

    api_version: str
    """The version the payload is rendered at: the endpoint's `api_version` when the event was processed."""

    created_at: datetime
    """When the event was recorded."""

    data: Subscription

    id: EventId
    """The event's id, also its `webhook-id` header: the same on every retry and to every endpoint."""

    type: t.Literal["subscription.updated"] = "subscription.updated"
    """The event type, which tells the payloads of `WebhookEvent` apart."""

    previous_attributes: PreviousAttributes | None = None
    """What the change replaced. Absent when it replaced none of the attributes listed there."""
