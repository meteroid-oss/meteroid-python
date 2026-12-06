# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .coupon_ref import CouponRef
    from .offer_grant_source_type import OfferGrantSourceType
    from .offer_ref import OfferRef


@dataclasses.dataclass(kw_only=True)
class OfferGrantSource(BaseModel):
    """Where a subscription's grant came from: the offer applied, and the coupon whose code gave it."""

    coupon: CouponRef | None
    """The coupon redeemed; null when no code gave it."""

    offer: OfferRef

    type: OfferGrantSourceType
