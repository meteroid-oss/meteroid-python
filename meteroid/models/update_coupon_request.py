# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .coupon_discount import CouponDiscount, CouponDiscountParam
    from .plan_id import PlanId


@dataclasses.dataclass(kw_only=True)
class UpdateCouponRequest(BaseModel):
    """The `UpdateCouponRequest` object."""

    clear_duration_months: bool | None = None
    """Makes it last forever instead of a number of months. Not with `duration_months`."""

    description: str | None | Unset = UNSET

    discount: CouponDiscount | CouponDiscountParam | None | Unset = UNSET

    duration_months: int | None | Unset = UNSET
    """1 to 120: applies to billing periods starting within this many months of the first paid
    period (see `Coupon.duration_months`). Not on a coupon counting invoices or a credit.
    Existing redemptions keep the months they were made with."""

    plan_ids: list[PlanId] | None | Unset = UNSET


class UpdateCouponRequestParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdateCouponRequest` as a dict, keyed by its JSON names: methods take either."""

    clear_duration_months: bool
    """Makes it last forever instead of a number of months. Not with `duration_months`."""

    description: str | None

    discount: CouponDiscount | CouponDiscountParam | None

    duration_months: int | None
    """1 to 120: applies to billing periods starting within this many months of the first paid
    period (see `Coupon.duration_months`). Not on a coupon counting invoices or a credit.
    Existing redemptions keep the months they were made with."""

    plan_ids: list[PlanId] | None
