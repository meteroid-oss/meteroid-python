# this file is @generated
import typing as t

from ..serialization import StrEnum


class OfferGrantEndReason(StrEnum):
    """Why a grant ended."""

    WITHDRAWN = "WITHDRAWN"
    SUBSCRIPTION_ENDED = "SUBSCRIPTION_ENDED"
    WINDOW_ENDED = "WINDOW_ENDED"
    REVOKED = "REVOKED"
    PLAN_CHANGED = "PLAN_CHANGED"


OfferGrantEndReasonLiteral: t.TypeAlias = t.Literal[
    "WITHDRAWN", "SUBSCRIPTION_ENDED", "WINDOW_ENDED", "REVOKED", "PLAN_CHANGED"
]
"""The values of :class:`OfferGrantEndReason`, which arguments take as plain strings too."""
