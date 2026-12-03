# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .webhook_header_input import WebhookHeaderInput, WebhookHeaderInputParam


@dataclasses.dataclass(kw_only=True)
class CreateWebhookEndpointRequest(BaseModel):
    """The `CreateWebhookEndpointRequest` object."""

    url: str
    """HTTPS destination. Private and loopback addresses are rejected unless the
    instance is configured to allow them."""

    description: str | None | Unset = UNSET

    event_types: list[str] | None = None
    """Event types to subscribe to. Omit or leave empty to receive every event type of the endpoint's API version (API v1's on v1 payloads, every type on
    API v2's) except Beta ones, which are sent only to endpoints that list them."""

    headers: t.Sequence[WebhookHeaderInput | WebhookHeaderInputParam] | None = None
    """Custom headers sent with every delivery."""

    rate_limit_per_sec: int | None | Unset = UNSET
    """Deliveries started per second, at most (1 to 1000)."""


class _CreateWebhookEndpointRequestParamRequired(t.TypedDict):
    url: str
    """HTTPS destination. Private and loopback addresses are rejected unless the
    instance is configured to allow them."""


class CreateWebhookEndpointRequestParam(
    _CreateWebhookEndpointRequestParamRequired, total=False
):
    """The JSON of :class:`CreateWebhookEndpointRequest` as a dict, keyed by its JSON names: methods take either."""

    description: str | None

    event_types: list[str]
    """Event types to subscribe to. Omit or leave empty to receive every event type of the endpoint's API version (API v1's on v1 payloads, every type on
    API v2's) except Beta ones, which are sent only to endpoints that list them."""

    headers: t.Sequence[WebhookHeaderInput | WebhookHeaderInputParam]
    """Custom headers sent with every delivery."""

    rate_limit_per_sec: int | None
    """Deliveries started per second, at most (1 to 1000)."""
