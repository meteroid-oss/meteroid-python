# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date
from decimal import Decimal

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .coupon_id import CouponId
    from .create_subscription_add_on import (
        CreateSubscriptionAddOn,
        CreateSubscriptionAddOnParam,
    )
    from .create_subscription_components import (
        CreateSubscriptionComponents,
        CreateSubscriptionComponentsParam,
    )
    from .payment_methods_config import PaymentMethodsConfig, PaymentMethodsConfigParam
    from .plan_version_id import PlanVersionId


@dataclasses.dataclass(kw_only=True)
class CreateCheckoutSessionRequest(BaseModel):
    """The `CreateCheckoutSessionRequest` object."""

    customer_id: str
    """Customer ID or alias"""

    plan_version_id: PlanVersionId

    add_ons: (
        t.Sequence[CreateSubscriptionAddOn | CreateSubscriptionAddOnParam]
        | None
        | Unset
    ) = UNSET

    auto_advance_invoices: bool | None | Unset = UNSET
    """If false, invoices will stay in Draft until manually reviewed and finalized. Default is true."""

    billing_day_anchor: int | None | Unset = UNSET

    billing_start_date: date | None | Unset = UNSET

    cancel_url: str | None | Unset = UNSET
    """Absolute http(s) URL offered to the customer to leave the checkout without paying."""

    charge_automatically: bool | None | Unset = UNSET
    """Automatically try to charge the customer's configured payment method on finalize. Default is true."""

    components: (
        CreateSubscriptionComponents | CreateSubscriptionComponentsParam | None | Unset
    ) = UNSET

    coupon_code: str | None | Unset = UNSET
    """Code of the coupon to apply, used only when `coupon_ids` is empty. It names the coupon with
    exactly that code, else the only live coupon equal to it ignoring the case of ASCII
    letters. An unknown or ambiguous code is refused with 400. If the code no longer names a
    usable coupon when the customer pays, the payment is refused and nothing is charged."""

    coupon_ids: list[CouponId] | None = None

    end_date: date | None | Unset = UNSET

    expires_in_hours: int | None | Unset = UNSET
    """Session expiry time in hours. Default is 1 hour for self-serve checkout."""

    invoice_memo: str | None | Unset = UNSET

    invoice_threshold: Decimal | None | Unset = UNSET

    metadata: t.Any = None

    net_terms: int | None | Unset = UNSET

    option: str | None | Unset = UNSET
    """The plan option bought, by alias (e.g. `annual`, as the plan names it) or id; one the plan
    sells in the customer's currency, else refused with 400. Defaults to the plan's default
    option sold in that currency."""

    payment_methods_config: (
        PaymentMethodsConfig | PaymentMethodsConfigParam | None | Unset
    ) = UNSET
    """Payment methods configuration. If not specified, inherits from the invoicing entity."""

    purchase_order: str | None | Unset = UNSET

    resource_id: str | None | Unset = UNSET
    """One of the customer's stored resources the subscription is for; omit for the customer."""

    success_url: str | None | Unset = UNSET
    """Absolute http(s) URL the customer is sent to after a successful checkout.
    `checkout_session_id` is appended as a query parameter. Without it the customer stays on
    the hosted confirmation page."""

    trial_duration_days: int | None | Unset = UNSET


class _CreateCheckoutSessionRequestParamRequired(t.TypedDict):
    customer_id: str
    """Customer ID or alias"""

    plan_version_id: PlanVersionId


class CreateCheckoutSessionRequestParam(
    _CreateCheckoutSessionRequestParamRequired, total=False
):
    """The JSON of :class:`CreateCheckoutSessionRequest` as a dict, keyed by its JSON names: methods take either."""

    add_ons: t.Sequence[CreateSubscriptionAddOn | CreateSubscriptionAddOnParam] | None

    auto_advance_invoices: bool | None
    """If false, invoices will stay in Draft until manually reviewed and finalized. Default is true."""

    billing_day_anchor: int | None

    billing_start_date: date | None

    cancel_url: str | None
    """Absolute http(s) URL offered to the customer to leave the checkout without paying."""

    charge_automatically: bool | None
    """Automatically try to charge the customer's configured payment method on finalize. Default is true."""

    components: CreateSubscriptionComponents | CreateSubscriptionComponentsParam | None

    coupon_code: str | None
    """Code of the coupon to apply, used only when `coupon_ids` is empty. It names the coupon with
    exactly that code, else the only live coupon equal to it ignoring the case of ASCII
    letters. An unknown or ambiguous code is refused with 400. If the code no longer names a
    usable coupon when the customer pays, the payment is refused and nothing is charged."""

    coupon_ids: list[CouponId]

    end_date: date | None

    expires_in_hours: int | None
    """Session expiry time in hours. Default is 1 hour for self-serve checkout."""

    invoice_memo: str | None

    invoice_threshold: Decimal | None

    metadata: t.Any

    net_terms: int | None

    option: str | None
    """The plan option bought, by alias (e.g. `annual`, as the plan names it) or id; one the plan
    sells in the customer's currency, else refused with 400. Defaults to the plan's default
    option sold in that currency."""

    payment_methods_config: PaymentMethodsConfig | PaymentMethodsConfigParam | None
    """Payment methods configuration. If not specified, inherits from the invoicing entity."""

    purchase_order: str | None

    resource_id: str | None
    """One of the customer's stored resources the subscription is for; omit for the customer."""

    success_url: str | None
    """Absolute http(s) URL the customer is sent to after a successful checkout.
    `checkout_session_id` is appended as a query parameter. Without it the customer stays on
    the hosted confirmation page."""

    trial_duration_days: int | None
