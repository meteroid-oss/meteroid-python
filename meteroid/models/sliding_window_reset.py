# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .unit import Unit, UnitLiteral


@dataclasses.dataclass(kw_only=True)
class SlidingWindowReset(BaseModel):
    """The usage of the last `interval` `unit`s, up to now. Sends no alerts."""

    interval: int
    """At least 1."""

    type: t.Literal["sliding_window"] = "sliding_window"
    """`sliding_window`: names this variant of `Reset`."""

    unit: Unit
    """The unit of the window."""


class SlidingWindowResetParam(t.TypedDict):
    """The JSON of :class:`SlidingWindowReset` as a dict, keyed by its JSON names: methods take either."""

    interval: int
    """At least 1."""

    type: t.Literal["sliding_window"]
    """`sliding_window`: names this variant of `Reset`."""

    unit: Unit | UnitLiteral | str
    """The unit of the window."""
