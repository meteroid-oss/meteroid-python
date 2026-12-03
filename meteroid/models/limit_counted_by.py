# this file is @generated
import typing as t

from ..serialization import StrEnum


class LimitCountedBy(StrEnum):
    """The values of `LimitCountedBy`; others are kept as received."""

    EVENTS = "EVENTS"
    APP = "APP"
    CREDITS = "CREDITS"


LimitCountedByLiteral: t.TypeAlias = t.Literal["EVENTS", "APP", "CREDITS"]
"""The values of :class:`LimitCountedBy`, which arguments take as plain strings too."""
