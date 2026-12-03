# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .calendar_unit import CalendarUnit, CalendarUnitLiteral


@dataclasses.dataclass(kw_only=True)
class PolicyPeriod(BaseModel):
    """The length of a calendar, fixed or sliding window."""

    interval: int

    unit: CalendarUnit


class PolicyPeriodParam(t.TypedDict):
    """The JSON of :class:`PolicyPeriod` as a dict, keyed by its JSON names: methods take either."""

    interval: int

    unit: CalendarUnit | CalendarUnitLiteral
