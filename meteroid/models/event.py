# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class Event(BaseModel):
    """The `Event` object."""

    code: str
    """Billable metric code. Max 512 characters."""

    customer_id: str
    """Meteroid customer ID or external customer alias."""

    event_id: str
    """Unique event identifier. Max 255 characters. A UUID or ULID is recommended."""

    properties: dict[str, str] | None = None
    """Arbitrary string key-value pairs used by billable metrics for filtering and aggregation."""

    timestamp: datetime | None | Unset = UNSET
    """RFC 3339 timestamp. Defaults to ingestion time if omitted.
    Must be between 24 hours ago and 1 hour from now. Set `allow_backfilling` to accept timestamps up to 13 months in the past."""


class _EventParamRequired(t.TypedDict):
    code: str
    """Billable metric code. Max 512 characters."""

    customer_id: str
    """Meteroid customer ID or external customer alias."""

    event_id: str
    """Unique event identifier. Max 255 characters. A UUID or ULID is recommended."""


class EventParam(_EventParamRequired, total=False):
    """The JSON of :class:`Event` as a dict, keyed by its JSON names: methods take either."""

    properties: dict[str, str]
    """Arbitrary string key-value pairs used by billable metrics for filtering and aggregation."""

    timestamp: datetime | None
    """RFC 3339 timestamp. Defaults to ingestion time if omitted.
    Must be between 24 hours ago and 1 hour from now. Set `allow_backfilling` to accept timestamps up to 13 months in the past."""
