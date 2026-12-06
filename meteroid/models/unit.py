# this file is @generated
import typing as t

from ..serialization import StrEnum


class Unit(StrEnum):
    """A unit of time."""

    HOUR = "hour"
    DAY = "day"
    WEEK = "week"
    MONTH = "month"
    YEAR = "year"


UnitLiteral: t.TypeAlias = t.Literal["hour", "day", "week", "month", "year"]
"""The values of :class:`Unit`, which arguments take as plain strings too."""
