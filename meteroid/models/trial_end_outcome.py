# this file is @generated
import typing as t

from ..serialization import StrEnum


class TrialEndOutcome(StrEnum):
    """How a trial ended."""

    CONVERTED = "CONVERTED"
    CANCELLED = "CANCELLED"
    SWITCHED = "SWITCHED"
    AWAITING_PAYMENT = "AWAITING_PAYMENT"
    AWAITING_DECISION = "AWAITING_DECISION"


TrialEndOutcomeLiteral: t.TypeAlias = t.Literal[
    "CONVERTED", "CANCELLED", "SWITCHED", "AWAITING_PAYMENT", "AWAITING_DECISION"
]
"""The values of :class:`TrialEndOutcome`, which arguments take as plain strings too."""
