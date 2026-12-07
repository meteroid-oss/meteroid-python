# this file is @generated
import typing as t

from ..serialization import StrEnum


class CheckReasonType(StrEnum):
    """What kind of refusal it is, to decide what to do about it."""

    DENIED = "denied"
    MISCONFIGURED = "misconfigured"
    UNAVAILABLE = "unavailable"


CheckReasonTypeLiteral: t.TypeAlias = t.Literal[
    "denied", "misconfigured", "unavailable"
]
"""The values of :class:`CheckReasonType`, which arguments take as plain strings too."""
