# this file is @generated
import typing as t

from ..serialization import StrEnum


class CouponChargeKind(StrEnum):
    """What a charge bills for, as the plan editor names it: a fixed fee (every period or once),
    seats, usage (its levels and included amounts too), or a credit pack."""

    FIXED = "fixed"
    SEATS = "seats"
    USAGE = "usage"
    CREDIT = "credit"


CouponChargeKindLiteral: t.TypeAlias = t.Literal["fixed", "seats", "usage", "credit"]
"""The values of :class:`CouponChargeKind`, which arguments take as plain strings too."""
