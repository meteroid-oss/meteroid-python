# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .ingest_event import IngestEvent, IngestEventParam


@dataclasses.dataclass(kw_only=True)
class IngestEvents(BaseModel):
    """Events to ingest, 1 to 500 (the body 1 MB at most)."""

    events: t.Sequence[IngestEvent | IngestEventParam]
    """The events, 1 to 500."""

    allow_backfilling: bool | None = None
    """Accept timestamps up to 13 months in the past, not 24 hours. `false` by default."""

    allow_partial_failures: bool | None = None
    """Ingest the accepted events of a batch some events are rejected from, and answer which
    were. `false` by default: one rejected event refuses the whole batch (`422`)."""


class _IngestEventsParamRequired(t.TypedDict):
    events: t.Sequence[IngestEvent | IngestEventParam]
    """The events, 1 to 500."""


class IngestEventsParam(_IngestEventsParamRequired, total=False):
    """The JSON of :class:`IngestEvents` as a dict, keyed by its JSON names: methods take either."""

    allow_backfilling: bool
    """Accept timestamps up to 13 months in the past, not 24 hours. `false` by default."""

    allow_partial_failures: bool
    """Ingest the accepted events of a batch some events are rejected from, and answer which
    were. `false` by default: one rejected event refuses the whole batch (`422`)."""
