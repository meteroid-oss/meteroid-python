# this file is @generated
import typing as t

from ..serialization import StrEnum


class PolicyResets(StrEnum):
    """The values of `PolicyResets`; others are kept as received."""

    BILLING_CYCLE = "BILLING_CYCLE"
    CALENDAR = "CALENDAR"
    FIXED = "FIXED"
    SLIDING = "SLIDING"
    NEVER = "NEVER"


PolicyResetsLiteral: t.TypeAlias = t.Literal[
    "BILLING_CYCLE", "CALENDAR", "FIXED", "SLIDING", "NEVER"
]
"""The values of :class:`PolicyResets`, which arguments take as plain strings too."""
