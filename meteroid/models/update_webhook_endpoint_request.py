# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .webhook_header_input import WebhookHeaderInput, WebhookHeaderInputParam


@dataclasses.dataclass(kw_only=True)
class UpdateWebhookEndpointRequest(BaseModel):
    """The `UpdateWebhookEndpointRequest` object."""

    description: str | None | Unset = UNSET
    """Omit to leave unchanged; send `null` or an empty string to clear."""

    disabled: bool | None | Unset = UNSET
    """Re-enabling an endpoint also resets its consecutive failure count."""

    event_types: list[str] | None | Unset = UNSET
    """Replaces the subscription list. An empty array subscribes to every event type of the endpoint's API version (API v1's on v1 payloads, every type on
    API v2's) except Beta ones, which are sent only to endpoints that list them."""

    headers: t.Sequence[WebhookHeaderInput | WebhookHeaderInputParam] | None | Unset = (
        UNSET
    )
    """Replaces the custom header list. An empty array removes every header."""

    rate_limit_per_sec: int | None | Unset = UNSET
    """Omit to leave unchanged; send `null` to remove the rate limit."""

    url: str | None | Unset = UNSET


class UpdateWebhookEndpointRequestParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdateWebhookEndpointRequest` as a dict, keyed by its JSON names: methods take either."""

    description: str | None
    """Omit to leave unchanged; send `null` or an empty string to clear."""

    disabled: bool | None
    """Re-enabling an endpoint also resets its consecutive failure count."""

    event_types: list[str] | None
    """Replaces the subscription list. An empty array subscribes to every event type of the endpoint's API version (API v1's on v1 payloads, every type on
    API v2's) except Beta ones, which are sent only to endpoints that list them."""

    headers: t.Sequence[WebhookHeaderInput | WebhookHeaderInputParam] | None
    """Replaces the custom header list. An empty array removes every header."""

    rate_limit_per_sec: int | None
    """Omit to leave unchanged; send `null` to remove the rate limit."""

    url: str | None
