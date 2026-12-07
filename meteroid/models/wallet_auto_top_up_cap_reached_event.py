# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .auto_top_up_cap_reached_event_data import AutoTopUpCapReachedEventData
    from .event_id import EventId


@dataclasses.dataclass(kw_only=True)
class WalletAutoTopUpCapReachedEvent(BaseModel):
    """The payload of `wallet.auto_top_up_cap_reached` in API v2's shape, sent to an endpoint whose `api_version` is `2026-12-04` or later; `data` is a `AutoTopUpCapReachedEventData`."""

    api_version: str
    """The version the payload is rendered at: the endpoint's `api_version` when the event was processed."""

    created_at: datetime
    """When the event was recorded."""

    data: AutoTopUpCapReachedEventData

    id: EventId
    """The event's id, also its `webhook-id` header: the same on every retry and to every endpoint."""

    type: t.Literal["wallet.auto_top_up_cap_reached"] = "wallet.auto_top_up_cap_reached"
    """The event type, which tells the payloads of `WebhookEvent` apart."""
