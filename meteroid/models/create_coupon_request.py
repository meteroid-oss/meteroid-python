# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .coupon_discount import CouponDiscount, CouponDiscountParam
    from .plan_id import PlanId


@dataclasses.dataclass(kw_only=True)
class CreateCouponRequest(BaseModel):
    """The `CreateCouponRequest` object."""

    code: str
    """1 to 64 ASCII letters, digits, hyphens or underscores. A promotional-credit (`CREDIT`) code
    is stored upper-case. Codes are matched as described on `Coupon.code`."""

    discount: CouponDiscount | CouponDiscountParam

    description: str | None | Unset = UNSET

    duration_months: int | None | Unset = UNSET
    """1 to 120: applies to billing periods starting within this many months of the first paid
    period (see `Coupon.duration_months`). Not with `recurring_value`."""

    expires_at: datetime | None | Unset = UNSET

    plan_ids: list[PlanId] | None = None

    recurring_value: int | None | Unset = UNSET
    """Invoices it discounts on a subscription. Not with `duration_months`."""

    redemption_limit: int | None | Unset = UNSET

    reusable: bool | None = None
    """Whether one customer may redeem the coupon more than once. Must be false for a
    promotional-credit (`CREDIT`) coupon."""


class _CreateCouponRequestParamRequired(t.TypedDict):
    code: str
    """1 to 64 ASCII letters, digits, hyphens or underscores. A promotional-credit (`CREDIT`) code
    is stored upper-case. Codes are matched as described on `Coupon.code`."""

    discount: CouponDiscount | CouponDiscountParam


class CreateCouponRequestParam(_CreateCouponRequestParamRequired, total=False):
    """The JSON of :class:`CreateCouponRequest` as a dict, keyed by its JSON names: methods take either."""

    description: str | None

    duration_months: int | None
    """1 to 120: applies to billing periods starting within this many months of the first paid
    period (see `Coupon.duration_months`). Not with `recurring_value`."""

    expires_at: datetime | None

    plan_ids: list[PlanId]

    recurring_value: int | None
    """Invoices it discounts on a subscription. Not with `duration_months`."""

    redemption_limit: int | None

    reusable: bool
    """Whether one customer may redeem the coupon more than once. Must be false for a
    promotional-credit (`CREDIT`) coupon."""
