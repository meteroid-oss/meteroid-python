# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class IngestEvent(BaseModel):
    """One usage event."""

    code: str
    """The event code (`api_calls`): every metric of this `event_code` reads the event."""

    customer: str
    """The customer: its Meteroid id, or its external id."""

    event_id: str
    """1 to 255 characters; a UUID or ULID is recommended. An event is deduplicated by its
    `event_id` and `customer`: the first copy received is kept, later copies are ignored."""

    properties: dict[str, str | float | bool] | None = None
    """What metrics filter, group and aggregate by."""

    timestamp: datetime | None | Unset = UNSET
    """RFC 3339; the time it is received when left out. Between 24 hours ago and 1 hour from
    now, or up to 13 months ago with `allow_backfilling`."""


class _IngestEventParamRequired(t.TypedDict):
    code: str
    """The event code (`api_calls`): every metric of this `event_code` reads the event."""

    customer: str
    """The customer: its Meteroid id, or its external id."""

    event_id: str
    """1 to 255 characters; a UUID or ULID is recommended. An event is deduplicated by its
    `event_id` and `customer`: the first copy received is kept, later copies are ignored."""


class IngestEventParam(_IngestEventParamRequired, total=False):
    """The JSON of :class:`IngestEvent` as a dict, keyed by its JSON names: methods take either."""

    properties: dict[str, str | float | bool]
    """What metrics filter, group and aggregate by."""

    timestamp: datetime | None
    """RFC 3339; the time it is received when left out. Between 24 hours ago and 1 hour from
    now, or up to 13 months ago with `allow_backfilling`."""
