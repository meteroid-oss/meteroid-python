# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .coupon_discount import CouponDiscount
    from .coupon_id import CouponId
    from .event_id import EventId
    from .event_type import EventType


@dataclasses.dataclass(kw_only=True)
class CouponEvent(BaseModel):
    """The `CouponEvent` object."""

    code: str

    coupon_id: CouponId

    created_at: datetime

    description: str

    disabled: bool

    discount: CouponDiscount

    reusable: bool

    id: EventId

    timestamp: datetime

    type: EventType

    duration_months: int | None = None
    """Applies to billing periods starting within this many months of the first paid period;
    neither this nor `recurring_value`: forever."""

    expires_at: datetime | None = None

    recurring_value: int | None = None
    """Invoices it discounts on a subscription, for coupons made before `duration_months`."""

    redemption_limit: int | None = None
