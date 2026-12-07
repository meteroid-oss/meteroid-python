# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class DaysDuration(BaseModel):
    """A number of days."""

    days: int
    """1 to 3,660."""

    type: t.Literal["days"] = "days"
    """`days`: names this variant of `Duration`."""


class DaysDurationParam(t.TypedDict):
    """The JSON of :class:`DaysDuration` as a dict, keyed by its JSON names: methods take either."""

    days: int
    """1 to 3,660."""

    type: t.Literal["days"]
    """`days`: names this variant of `Duration`."""
