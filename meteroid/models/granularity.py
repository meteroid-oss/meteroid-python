# this file is @generated
import typing as t

from ..serialization import StrEnum


class Granularity(StrEnum):
    """How long a cost bucket is: an hour, a day or a calendar month, cut at UTC boundaries."""

    HOUR = "hour"
    DAY = "day"
    MONTH = "month"


GranularityLiteral: t.TypeAlias = t.Literal["hour", "day", "month"]
"""The values of :class:`Granularity`, which arguments take as plain strings too."""
