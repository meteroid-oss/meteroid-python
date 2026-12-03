# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .event import Event, EventParam


@dataclasses.dataclass(kw_only=True)
class IngestEventsRequest(BaseModel):
    """The `IngestEventsRequest` object."""

    events: t.Sequence[Event | EventParam]
    """1–100 events per request."""

    allow_backfilling: bool | None | Unset = UNSET
    """Allow events with timestamps more than 1 day in the past, up to 13 months. Defaults to `false`."""

    allow_partial_failures: bool | None | Unset = UNSET
    """Accept the batch even if some events fail validation. Defaults to `false`.
    When `true`, valid events are ingested and failures are reported in the response body.
    When `false` (default), any invalid event rejects the entire batch."""


class _IngestEventsRequestParamRequired(t.TypedDict):
    events: t.Sequence[Event | EventParam]
    """1–100 events per request."""


class IngestEventsRequestParam(_IngestEventsRequestParamRequired, total=False):
    """The JSON of :class:`IngestEventsRequest` as a dict, keyed by its JSON names: methods take either."""

    allow_backfilling: bool | None
    """Allow events with timestamps more than 1 day in the past, up to 13 months. Defaults to `false`."""

    allow_partial_failures: bool | None
    """Accept the batch even if some events fail validation. Defaults to `false`.
    When `true`, valid events are ingested and failures are reported in the response body.
    When `false` (default), any invalid event rejects the entire batch."""
