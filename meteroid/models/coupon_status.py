# this file is @generated
import typing as t

from ..serialization import StrEnum


class CouponStatus(StrEnum):
    """A coupon's state as a list filters it: `active`, redeemable (not disabled, expired, used up
    or archived); `inactive`, disabled, expired or used up but not archived; `archived`."""

    ACTIVE = "active"
    INACTIVE = "inactive"
    ARCHIVED = "archived"


CouponStatusLiteral: t.TypeAlias = t.Literal["active", "inactive", "archived"]
"""The values of :class:`CouponStatus`, which arguments take as plain strings too."""
