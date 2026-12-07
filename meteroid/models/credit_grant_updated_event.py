# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .credit_grant_updated_event_data import CreditGrantUpdatedEventData
    from .event_id import EventId


@dataclasses.dataclass(kw_only=True)
class CreditGrantUpdatedEvent(BaseModel):
    """The payload of `credit_grant.updated` in API v2's shape, sent to an endpoint whose `api_version` is `2026-12-04` or later; `data` is a `CreditGrantUpdatedEventData`."""

    api_version: str
    """The version the payload is rendered at: the endpoint's `api_version` when the event was processed."""

    created_at: datetime
    """When the event was recorded."""

    data: CreditGrantUpdatedEventData

    id: EventId
    """The event's id, also its `webhook-id` header: the same on every retry and to every endpoint."""

    type: t.Literal["credit_grant.updated"] = "credit_grant.updated"
    """The event type, which tells the payloads of `WebhookEvent` apart."""
