# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .event_type import EventType
    from .webhook_header_input import WebhookHeaderInput, WebhookHeaderInputParam


@dataclasses.dataclass(kw_only=True)
class CreateWebhookEndpoint(BaseModel):
    """An endpoint to create: where to POST, which event types, and the headers to send."""

    url: str
    """HTTPS; private and loopback addresses are refused unless the instance allows them."""

    description: str | None | Unset = UNSET
    """What the endpoint is for; blank reads as none."""

    event_types: list[EventType] | None = None
    """As a payload's `type` names them; every event type of its `api_version` but the beta
    ones when empty."""

    headers: t.Sequence[WebhookHeaderInput | WebhookHeaderInputParam] | None = None
    """Headers to send with every delivery."""

    rate_limit_per_sec: int | None | Unset = UNSET
    """Deliveries started per second, at most: 1 to 1000; none by default."""


class _CreateWebhookEndpointParamRequired(t.TypedDict):
    url: str
    """HTTPS; private and loopback addresses are refused unless the instance allows them."""


class CreateWebhookEndpointParam(_CreateWebhookEndpointParamRequired, total=False):
    """The JSON of :class:`CreateWebhookEndpoint` as a dict, keyed by its JSON names: methods take either."""

    description: str | None
    """What the endpoint is for; blank reads as none."""

    event_types: list[EventType]
    """As a payload's `type` names them; every event type of its `api_version` but the beta
    ones when empty."""

    headers: t.Sequence[WebhookHeaderInput | WebhookHeaderInputParam]
    """Headers to send with every delivery."""

    rate_limit_per_sec: int | None
    """Deliveries started per second, at most: 1 to 1000; none by default."""
