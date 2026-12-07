# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .event_id import EventId
    from .wallet_credit_unrecovered_event_data import WalletCreditUnrecoveredEventData


@dataclasses.dataclass(kw_only=True)
class WalletCreditUnrecoveredEvent(BaseModel):
    """The payload of `wallet.credit_unrecovered` in API v2's shape, sent to an endpoint whose `api_version` is `2026-12-04` or later; `data` is a `WalletCreditUnrecoveredEventData`."""

    api_version: str
    """The version the payload is rendered at: the endpoint's `api_version` when the event was processed."""

    created_at: datetime
    """When the event was recorded."""

    data: WalletCreditUnrecoveredEventData

    id: EventId
    """The event's id, also its `webhook-id` header: the same on every retry and to every endpoint."""

    type: t.Literal["wallet.credit_unrecovered"] = "wallet.credit_unrecovered"
    """The event type, which tells the payloads of `WebhookEvent` apart."""
