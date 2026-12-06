# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .unit import Unit, UnitLiteral


@dataclasses.dataclass(kw_only=True)
class CalendarReset(BaseModel):
    """On calendar boundaries (the 1st of each month…), every `interval` calendar `unit`s."""

    interval: int
    """At least 1."""

    type: t.Literal["calendar"] = "calendar"
    """`calendar`: names this variant of `Reset`."""

    unit: Unit
    """The calendar unit counted."""


class CalendarResetParam(t.TypedDict):
    """The JSON of :class:`CalendarReset` as a dict, keyed by its JSON names: methods take either."""

    interval: int
    """At least 1."""

    type: t.Literal["calendar"]
    """`calendar`: names this variant of `Reset`."""

    unit: Unit | UnitLiteral | str
    """The calendar unit counted."""
