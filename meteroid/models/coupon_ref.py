# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .coupon_id import CouponId


@dataclasses.dataclass(kw_only=True)
class CouponRef(BaseModel):
    """A coupon named by another resource."""

    code: str
    """Its code; its id when the code cannot be read."""

    id: CouponId
    """Its id."""
