# this file is @generated
import typing as t

from ..serialization import StrEnum


class OfferGrantEndReason(StrEnum):
    """Why a grant ended: `withdrawn` its subscription never started; `subscription_ended` its
    subscription ended; `window_ended` its window is over; `revoked` ended early on request;
    `plan_changed` its subscription moved off the plans its coupon is restricted to."""

    WITHDRAWN = "withdrawn"
    SUBSCRIPTION_ENDED = "subscription_ended"
    WINDOW_ENDED = "window_ended"
    REVOKED = "revoked"
    PLAN_CHANGED = "plan_changed"


OfferGrantEndReasonLiteral: t.TypeAlias = t.Literal[
    "withdrawn", "subscription_ended", "window_ended", "revoked", "plan_changed"
]
"""The values of :class:`OfferGrantEndReason`, which arguments take as plain strings too."""
