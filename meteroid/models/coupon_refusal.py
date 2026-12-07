# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .coupon_refusal_code import CouponRefusalCode
    from .coupon_refusal_reason import CouponRefusalReason


@dataclasses.dataclass(kw_only=True)
class CouponRefusal(BaseModel):
    """A code's refusal, as its redemption would answer it."""

    code: CouponRefusalCode

    message: str
    """What is wrong, in English, for a person to read; it may change at any time."""

    reason: CouponRefusalReason | None
