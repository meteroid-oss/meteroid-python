# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .delivery_status import DeliveryStatus
    from .event_id import EventId
    from .webhook_delivery_id import WebhookDeliveryId
    from .webhook_endpoint_id import WebhookEndpointId


@dataclasses.dataclass(kw_only=True)
class WebhookDelivery(BaseModel):
    """One event queued for one endpoint."""

    attempts: int
    """Attempts made so far, the resends' included."""

    created_at: datetime
    """When it was queued."""

    endpoint: WebhookEndpointId
    """The endpoint it is sent to."""

    event: EventId
    """The event delivered: its payload's `id`."""

    event_type: str
    """Its payload's `type`."""

    id: WebhookDeliveryId
    """The delivery's id, `whd_…`: the one `POST /webhooks/deliveries/{id}/resend` takes."""

    manual: bool
    """Made by a resend or a test event."""

    status: DeliveryStatus
    """Where it is in its retry cycle."""

    completed_at: datetime | None = None
    """When it ended: succeeded, failed or cancelled."""

    last_error: str | None = None
    """Why the last attempt failed, when it did."""

    last_response_status: int | None = None
    """The HTTP status of the last answer."""

    next_attempt_at: datetime | None = None
    """When the next attempt is due; absent once the delivery ended."""
