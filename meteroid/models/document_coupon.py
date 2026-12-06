# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .coupon_ref import CouponRef


@dataclasses.dataclass(kw_only=True)
class DocumentCoupon(BaseModel):
    """A coupon the document applied."""

    amount: int
    """What it took off, in minor units, before tax."""

    name: str
    """Its name, as printed."""

    coupon: CouponRef | None = None
    """The coupon applied; none for a discount an offer gives without a code."""
