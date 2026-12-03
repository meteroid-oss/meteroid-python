# this file is @generated
import typing as t

from ..serialization import StrEnum


class EntitlementCheckReasonType(StrEnum):
    """The values of `EntitlementCheckReasonType`; others are kept as received."""

    DENIED = "denied"
    MISCONFIGURED = "misconfigured"
    UNAVAILABLE = "unavailable"


EntitlementCheckReasonTypeLiteral: t.TypeAlias = t.Literal[
    "denied", "misconfigured", "unavailable"
]
"""The values of :class:`EntitlementCheckReasonType`, which arguments take as plain strings too."""
