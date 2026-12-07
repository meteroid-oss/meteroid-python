# this file is @generated
import typing as t

from ..serialization import StrEnum


class LimitCountedBy(StrEnum):
    """What counts a limit's usage."""

    EVENTS = "events"
    APP = "app"
    CREDITS = "credits"


LimitCountedByLiteral: t.TypeAlias = t.Literal["events", "app", "credits"]
"""The values of :class:`LimitCountedBy`, which arguments take as plain strings too."""
