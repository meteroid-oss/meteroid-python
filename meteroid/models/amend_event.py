# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class AmendEvent(BaseModel):
    """The event to amend, by its customer, and what replaces its timestamp and properties."""

    customer: str
    """The event's customer: its Meteroid id or its external id."""

    properties: dict[str, str | float | bool]
    """The corrected properties, as an ingested event's: they replace the stored ones."""

    timestamp: datetime
    """RFC 3339. Between 24 hours ago and 1 hour from now, or up to 13 months ago with
    `allow_backfilling`."""

    allow_backfilling: bool | None = None
    """Accept a timestamp up to 13 months in the past, not 24 hours. `false` by default."""


class _AmendEventParamRequired(t.TypedDict):
    customer: str
    """The event's customer: its Meteroid id or its external id."""

    properties: dict[str, str | float | bool]
    """The corrected properties, as an ingested event's: they replace the stored ones."""

    timestamp: datetime
    """RFC 3339. Between 24 hours ago and 1 hour from now, or up to 13 months ago with
    `allow_backfilling`."""


class AmendEventParam(_AmendEventParamRequired, total=False):
    """The JSON of :class:`AmendEvent` as a dict, keyed by its JSON names: methods take either."""

    allow_backfilling: bool
    """Accept a timestamp up to 13 months in the past, not 24 hours. `false` by default."""
