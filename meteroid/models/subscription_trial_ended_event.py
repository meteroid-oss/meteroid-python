# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .event_id import EventId
    from .trial_ended_event_data import TrialEndedEventData


@dataclasses.dataclass(kw_only=True)
class SubscriptionTrialEndedEvent(BaseModel):
    """The payload of `subscription.trial_ended` in API v2's shape, sent to an endpoint whose `api_version` is `2026-12-04` or later; `data` is a `TrialEndedEventData`."""

    api_version: str
    """The version the payload is rendered at: the endpoint's `api_version` when the event was processed."""

    created_at: datetime
    """When the event was recorded."""

    data: TrialEndedEventData

    id: EventId
    """The event's id, also its `webhook-id` header: the same on every retry and to every endpoint."""

    type: t.Literal["subscription.trial_ended"] = "subscription.trial_ended"
    """The event type, which tells the payloads of `WebhookEvent` apart."""
