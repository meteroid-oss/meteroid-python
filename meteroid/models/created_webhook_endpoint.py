# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .disabled_reason import DisabledReason
    from .event_type import EventType
    from .webhook_endpoint_id import WebhookEndpointId
    from .webhook_header import WebhookHeader


@dataclasses.dataclass(kw_only=True)
class CreatedWebhookEndpoint(BaseModel):
    """The endpoint created, with its signing secret: read it again with `GET …/secret`."""

    archived: bool
    """Archived (`POST …/archive`): it receives nothing more, and is read only in that answer."""

    consecutive_failures: int
    """Failures since the last success; 0 again on any 2xx."""

    created_at: datetime
    """When it was created."""

    disabled: bool
    """A disabled endpoint receives nothing: its deliveries are cancelled."""

    event_types: list[EventType]
    """The event types it receives, as a payload's `type` names them (`invoice.paid`). Empty:
    every event type of its `api_version` but the beta ones, sent only to endpoints naming
    them; with no `api_version` (API v1's payloads), API v1's event types."""

    headers: list[WebhookHeader]
    """The headers sent with every delivery, beside the signature's."""

    id: WebhookEndpointId
    """The endpoint's id, `whe_…`."""

    max_in_flight: int
    """Deliveries in flight at once, at most; set from the tenant's environment."""

    needs_setup: bool
    """A sensitive header waits for its value: the endpoint cannot be enabled before."""

    url: str
    """The HTTPS URL deliveries are POSTed to."""

    secret: str
    """The signing secret, `whsec_` and the base64 of 24 random bytes, as `WebhookSecret`'s."""

    api_version: str | None = None
    """The API version its payloads are rendered at: the `Meteroid-Version` it was created at,
    or the one a patch set: v2's envelopes, whose `data` reads as the resource's v2 GET.
    Absent on an endpoint created through v1 (or the dashboard before it pinned versions),
    which keeps v1's payloads. A pinned endpoint never changes shape: only a patch moves it."""

    archived_at: datetime | None = None
    """When it was archived; absent on a live endpoint."""

    description: str | None = None
    """What the endpoint is for, as the tenant wrote it."""

    disabled_reason: DisabledReason | None = None
    """Why it is disabled; absent while it is enabled."""

    last_failure_at: datetime | None = None
    """When a delivery to it last failed."""

    last_success_at: datetime | None = None
    """When it last answered a delivery with a 2xx."""

    paused_until: datetime | None = None
    """Unreachable several times in a row: nothing is sent before then, then one delivery at a
    time until it answers."""

    rate_limit_per_sec: int | None = None
    """Deliveries started per second, at most."""

    updated_at: datetime | None = None
    """When it last changed; absent if it never did."""
