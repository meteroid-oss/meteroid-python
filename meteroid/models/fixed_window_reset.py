# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .unit import Unit, UnitLiteral


@dataclasses.dataclass(kw_only=True)
class FixedWindowReset(BaseModel):
    """Every `interval` `unit`s, counted from the subscription's start."""

    interval: int
    """At least 1."""

    type: t.Literal["fixed_window"] = "fixed_window"
    """`fixed_window`: names this variant of `Reset`."""

    unit: Unit
    """The unit of the window."""


class FixedWindowResetParam(t.TypedDict):
    """The JSON of :class:`FixedWindowReset` as a dict, keyed by its JSON names: methods take either."""

    interval: int
    """At least 1."""

    type: t.Literal["fixed_window"]
    """`fixed_window`: names this variant of `Reset`."""

    unit: Unit | UnitLiteral | str
    """The unit of the window."""
