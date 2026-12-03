# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .create_subscription_add_on import (
        CreateSubscriptionAddOn,
        CreateSubscriptionAddOnParam,
    )
    from .create_subscription_components import (
        CreateSubscriptionComponents,
        CreateSubscriptionComponentsParam,
    )
    from .payment_methods_config import PaymentMethodsConfig, PaymentMethodsConfigParam
    from .plan_id import PlanId
    from .resource_id import ResourceId
    from .subscription_activation_condition_enum import (
        SubscriptionActivationConditionEnum,
        SubscriptionActivationConditionEnumLiteral,
    )
    from .usage_filter import UsageFilter, UsageFilterParam


@dataclasses.dataclass(kw_only=True)
class SubscriptionCreateRequest(BaseModel):
    """The `SubscriptionCreateRequest` object."""

    activation_condition: (
        SubscriptionActivationConditionEnum | SubscriptionActivationConditionEnumLiteral
    )

    customer_id_or_alias: str

    plan_id: PlanId

    start_date: date

    add_ons: (
        t.Sequence[CreateSubscriptionAddOn | CreateSubscriptionAddOnParam] | None
    ) = None

    auto_advance_invoices: bool | None = None

    backdate_invoices: bool | None = None
    """Historical import mode: when true, invoices finalized for this subscription keep their
    billing-period date as the invoice date instead of being stamped with the emission date."""

    billing_day_anchor: int | None | Unset = UNSET

    charge_automatically: bool | None = None

    coupon_codes: list[str] | None = None
    """Codes of the coupons to apply. A code matches whatever the case of its ASCII letters; when
    several coupons differ from it only in that case, the one with exactly that code applies. A
    code that names no live coupon, or several differing only in case, refuses the request with
    400 listing the codes (unknown codes used to be ignored silently)."""

    custom_properties: t.Any = None
    """User-defined custom property values, keyed by definition `key`. Validated against the
    tenant's subscription definitions."""

    end_date: date | None = None

    invoice_memo: str | None = None

    net_terms: int | None = None

    option: str | None = None
    """The plan option bought, by its alias (e.g. `annual`, as the plan names it) or id; one sold
    in the customer's currency. Omitted: the plan's default option sold in that currency, or
    the option whose prices bill on the `billing_period`s given in `price_components`."""

    payment_methods_config: PaymentMethodsConfig | PaymentMethodsConfigParam | None = (
        None
    )
    """Payment methods configuration. If not specified, inherits from the invoicing entity."""

    price_components: (
        CreateSubscriptionComponents | CreateSubscriptionComponentsParam | None
    ) = None

    purchase_order: str | None | Unset = UNSET

    resource_id: ResourceId | None = None
    """A stored resource of the customer to subscribe for. Omit for the whole customer."""

    skip_past_invoices: bool | None = None
    """Migration mode: when true with a past start_date, skip creating invoices for past cycles.
    The subscription will be set to the current billing period with correct cycle_index."""

    trial_days: int | None = None

    usage_filter: UsageFilter | UsageFilterParam | None = None
    """Deprecated, use `resource_id`: the customer's resource of the type keyed by `property`
    alone, with `value` as its key value, created when missing. Refused (400) when a usage
    metric the plan prices is not attributed to that type."""

    version: int | None = None


class _SubscriptionCreateRequestParamRequired(t.TypedDict):
    activation_condition: (
        SubscriptionActivationConditionEnum | SubscriptionActivationConditionEnumLiteral
    )

    customer_id_or_alias: str

    plan_id: PlanId

    start_date: date


class SubscriptionCreateRequestParam(
    _SubscriptionCreateRequestParamRequired, total=False
):
    """The JSON of :class:`SubscriptionCreateRequest` as a dict, keyed by its JSON names: methods take either."""

    add_ons: t.Sequence[CreateSubscriptionAddOn | CreateSubscriptionAddOnParam]

    auto_advance_invoices: bool

    backdate_invoices: bool
    """Historical import mode: when true, invoices finalized for this subscription keep their
    billing-period date as the invoice date instead of being stamped with the emission date."""

    billing_day_anchor: int | None

    charge_automatically: bool

    coupon_codes: list[str]
    """Codes of the coupons to apply. A code matches whatever the case of its ASCII letters; when
    several coupons differ from it only in that case, the one with exactly that code applies. A
    code that names no live coupon, or several differing only in case, refuses the request with
    400 listing the codes (unknown codes used to be ignored silently)."""

    custom_properties: t.Any
    """User-defined custom property values, keyed by definition `key`. Validated against the
    tenant's subscription definitions."""

    end_date: date

    invoice_memo: str

    net_terms: int

    option: str
    """The plan option bought, by its alias (e.g. `annual`, as the plan names it) or id; one sold
    in the customer's currency. Omitted: the plan's default option sold in that currency, or
    the option whose prices bill on the `billing_period`s given in `price_components`."""

    payment_methods_config: PaymentMethodsConfig | PaymentMethodsConfigParam
    """Payment methods configuration. If not specified, inherits from the invoicing entity."""

    price_components: CreateSubscriptionComponents | CreateSubscriptionComponentsParam

    purchase_order: str | None

    resource_id: ResourceId
    """A stored resource of the customer to subscribe for. Omit for the whole customer."""

    skip_past_invoices: bool
    """Migration mode: when true with a past start_date, skip creating invoices for past cycles.
    The subscription will be set to the current billing period with correct cycle_index."""

    trial_days: int

    usage_filter: UsageFilter | UsageFilterParam
    """Deprecated, use `resource_id`: the customer's resource of the type keyed by `property`
    alone, with `value` as its key value, created when missing. Refused (400) when a usage
    metric the plan prices is not attributed to that type."""

    version: int
