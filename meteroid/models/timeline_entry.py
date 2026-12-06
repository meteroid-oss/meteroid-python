# this file is @generated
from __future__ import annotations

import dataclasses
import datetime as _datetime
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .timeline_change_effect import TimelineChangeEffect
    from .timeline_owner_type import TimelineOwnerType


@dataclasses.dataclass(kw_only=True)
class TimelineEntry(BaseModel):
    """An entry of the timeline a change rewrites, and what the change does to it."""

    date: _datetime.date

    effect: TimelineChangeEffect

    label: str

    owner_type: TimelineOwnerType

    details: list[str] | None = None
    """The inactive terms, or why it was dropped."""

    owner_id: str | None = None
