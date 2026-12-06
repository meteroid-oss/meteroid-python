# this file is @generated
import typing as t

from ..serialization import StrEnum


class Rounding(StrEnum):
    """How a period's usage is rounded once divided by `factor`: `up`, `down`, `nearest` (halves
    away from zero), `nearest_half` (to the nearest 0.5), `nearest_decile` (to the nearest 0.1),
    or `none` (kept as divided)."""

    UP = "up"
    DOWN = "down"
    NEAREST = "nearest"
    NEAREST_HALF = "nearest_half"
    NEAREST_DECILE = "nearest_decile"
    NONE = "none"


RoundingLiteral: t.TypeAlias = t.Literal[
    "up", "down", "nearest", "nearest_half", "nearest_decile", "none"
]
"""The values of :class:`Rounding`, which arguments take as plain strings too."""
