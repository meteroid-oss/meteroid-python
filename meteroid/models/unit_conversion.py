# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .rounding import Rounding, RoundingLiteral


@dataclasses.dataclass(kw_only=True)
class UnitConversion(BaseModel):
    """Usage divided by `factor` (tokens priced per 1M: 1000000), then each period's total rounded."""

    factor: int
    """What usage is divided by, 1 or more."""

    rounding: Rounding
    """How each period's divided total is rounded."""


class UnitConversionParam(t.TypedDict):
    """The JSON of :class:`UnitConversion` as a dict, keyed by its JSON names: methods take either."""

    factor: int
    """What usage is divided by, 1 or more."""

    rounding: Rounding | RoundingLiteral | str
    """How each period's divided total is rounded."""
