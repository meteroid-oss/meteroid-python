# this file is @generated
import typing as t

from ..serialization import StrEnum


class AppliedCouponStatus(StrEnum):
    """Where a code's redemption stands: `active` it discounts, or the grants of its offer run or
    are to come; `ended` its discount is over or was ended, or every grant of its offer ended;
    `withdrawn` its subscription never started."""

    ACTIVE = "active"
    ENDED = "ended"
    WITHDRAWN = "withdrawn"


AppliedCouponStatusLiteral: t.TypeAlias = t.Literal["active", "ended", "withdrawn"]
"""The values of :class:`AppliedCouponStatus`, which arguments take as plain strings too."""
