# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .event_id import EventId
    from .spend_limit_alert_event_data import SpendLimitAlertEventData


@dataclasses.dataclass(kw_only=True)
class SpendLimitThresholdReachedEvent(BaseModel):
    """The payload of `spend_limit.threshold_reached` in API v2's shape, sent to an endpoint whose `api_version` is `2026-12-04` or later; `data` is a `SpendLimitAlertEventData`."""

    api_version: str
    """The version the payload is rendered at: the endpoint's `api_version` when the event was processed."""

    created_at: datetime
    """When the event was recorded."""

    data: SpendLimitAlertEventData

    id: EventId
    """The event's id, also its `webhook-id` header: the same on every retry and to every endpoint."""

    type: t.Literal["spend_limit.threshold_reached"] = "spend_limit.threshold_reached"
    """The event type, which tells the payloads of `WebhookEvent` apart."""
