# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .event_type import EventType
    from .webhook_header_input import WebhookHeaderInput, WebhookHeaderInputParam


@dataclasses.dataclass(kw_only=True)
class UpdateWebhookEndpoint(BaseModel):
    """A merge patch: a field left out is unchanged, `null` clears it; `event_types` and `headers`
    replace the lists. Enabling an endpoint again resets its failure count."""

    api_version: str | None | Unset = UNSET
    """Pins its payloads to a published version (`2026-12-04`), from its next event on; it
    cannot be removed."""

    description: str | None | Unset = UNSET
    """`null` clears it."""

    disabled: bool | None | Unset = UNSET
    """`true` disables it (`disabled_reason: manual`); `false` enables it again and resets its
    failure count."""

    event_types: list[EventType] | None | Unset = UNSET
    """Replaces the list; empty receives every event type of its `api_version` but the beta
    ones (API v1's event types with no `api_version`)."""

    headers: t.Sequence[WebhookHeaderInput | WebhookHeaderInputParam] | None | Unset = (
        UNSET
    )
    """Replaces the list; a sensitive header sent without a value keeps the one it has."""

    rate_limit_per_sec: int | None | Unset = UNSET
    """1 to 1000; `null` removes the limit."""

    url: str | None | Unset = UNSET
    """Another HTTPS URL, checked as on create."""


class UpdateWebhookEndpointParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdateWebhookEndpoint` as a dict, keyed by its JSON names: methods take either."""

    api_version: str | None
    """Pins its payloads to a published version (`2026-12-04`), from its next event on; it
    cannot be removed."""

    description: str | None
    """`null` clears it."""

    disabled: bool | None
    """`true` disables it (`disabled_reason: manual`); `false` enables it again and resets its
    failure count."""

    event_types: list[EventType] | None
    """Replaces the list; empty receives every event type of its `api_version` but the beta
    ones (API v1's event types with no `api_version`)."""

    headers: t.Sequence[WebhookHeaderInput | WebhookHeaderInputParam] | None
    """Replaces the list; a sensitive header sent without a value keeps the one it has."""

    rate_limit_per_sec: int | None
    """1 to 1000; `null` removes the limit."""

    url: str | None
    """Another HTTPS URL, checked as on create."""
