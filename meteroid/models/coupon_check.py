# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .coupon_ref import CouponRef
    from .coupon_refusal import CouponRefusal
    from .offer_ref import OfferRef


@dataclasses.dataclass(kw_only=True)
class CouponCheck(BaseModel):
    """Whether a code would be redeemed, what it names and gives, or why it is refused."""

    coupon: CouponRef | None
    """The coupon the code names; null when it names none."""

    offer: OfferRef | None
    """The catalog offer the coupon gives; null for a coupon with a discount of its own."""

    refusal: CouponRefusal | None
    """Null when `valid`."""

    valid: bool
