# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class MonthsDuration(BaseModel):
    """A number of months. A discount lasting them takes a percentage off the days within them of
    each billing period, a fixed amount once per billing period starting within them."""

    months: int

    type: t.Literal["months"] = "months"
    """`months`: names this variant of `Duration`."""


class MonthsDurationParam(t.TypedDict):
    """The JSON of :class:`MonthsDuration` as a dict, keyed by its JSON names: methods take either."""

    months: int

    type: t.Literal["months"]
    """`months`: names this variant of `Duration`."""
