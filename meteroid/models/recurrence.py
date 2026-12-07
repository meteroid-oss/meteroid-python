# this file is @generated
import typing as t

from ..serialization import StrEnum


class Recurrence(StrEnum):
    """Whether a charge bills each period (`recurring`) or once, on the first invoice (`one_time`)."""

    RECURRING = "recurring"
    ONE_TIME = "one_time"


RecurrenceLiteral: t.TypeAlias = t.Literal["recurring", "one_time"]
"""The values of :class:`Recurrence`, which arguments take as plain strings too."""
