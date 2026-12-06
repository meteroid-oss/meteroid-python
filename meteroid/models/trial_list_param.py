# this file is @generated
import typing as t

from ..serialization import StrEnum


class TrialListParam(StrEnum):
    """The trials a list narrows to."""

    ENDING = "ending"
    AWAITING_DECISION = "awaiting_decision"
    AWAITING_PAYMENT = "awaiting_payment"


TrialListParamLiteral: t.TypeAlias = t.Literal[
    "ending", "awaiting_decision", "awaiting_payment"
]
"""The values of :class:`TrialListParam`, which arguments take as plain strings too."""
