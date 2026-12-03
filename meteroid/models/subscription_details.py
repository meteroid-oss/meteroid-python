# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date, datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .applied_coupon_detailed import AppliedCouponDetailed
    from .billing_period_enum import BillingPeriodEnum
    from .currency import Currency
    from .customer_id import CustomerId
    from .entitlement import Entitlement
    from .minimum_commitment import MinimumCommitment
    from .payment_methods_config import PaymentMethodsConfig
    from .pending_scheduled_event import PendingScheduledEvent
    from .plan_id import PlanId
    from .plan_option_id import PlanOptionId
    from .plan_version_id import PlanVersionId
    from .resource_id import ResourceId
    from .subscription_add_on import SubscriptionAddOn
    from .subscription_component import SubscriptionComponent
    from .subscription_id import SubscriptionId
    from .subscription_status_enum import SubscriptionStatusEnum
    from .usage_filter import UsageFilter


@dataclasses.dataclass(kw_only=True)
class SubscriptionDetails(BaseModel):
    """The `SubscriptionDetails` object."""

    add_ons: list[SubscriptionAddOn]

    applied_coupons: list[AppliedCouponDetailed]

    auto_advance_invoices: bool

    billing_day_anchor: int

    charge_automatically: bool

    components: list[SubscriptionComponent]

    created_at: datetime
    """When the subscription was created"""

    currency: Currency

    current_period_start: date
    """Current billing period start date"""

    custom_properties: t.Any
    """User-defined custom property values, keyed by definition `key`."""

    customer_id: CustomerId

    customer_name: str

    id: SubscriptionId

    mrr_cents: int
    """Monthly recurring revenue in cents"""

    net_terms: int
    """Payment terms in days (0 = due on issue)"""

    period: BillingPeriodEnum
    """Billing period (monthly, annual, etc.)"""

    plan_id: PlanId

    plan_name: str

    plan_version: int

    plan_version_id: PlanVersionId

    start_date: date
    """When the subscription contract starts (benefits apply from this date)"""

    status: SubscriptionStatusEnum

    tax_inclusive: bool
    """The subscription's prices are quoted tax-included (snapshotted from its plan version)."""

    activated_at: datetime | None = None
    """When the subscription was activated (first payment or activation condition met)"""

    billing_start_date: date | None = None
    """When billing started (after any trial period)"""

    checkout_url: str | None = None

    current_period_end: date | None = None
    """Current billing period end date"""

    customer_alias: str | None = None

    end_date: date | None = None
    """When the subscription ends (if set)"""

    entitlements: list[Entitlement] | None = None

    invoice_memo: str | None = None
    """Default memo for invoices"""

    metrics_not_attributed: list[str] | None = None
    """With `metric_not_attributed`: the codes of the metrics it prices that are not attributed
    to its resource's type, so it bills none of their usage."""

    minimum_commitment: MinimumCommitment | None = None
    """Materialized minimum-commitment floor on this subscription (plan snapshot or operator
    override). Read-only here — set it at creation, or change it via a subscription amendment."""

    payment_methods_config: PaymentMethodsConfig | None = None

    pending_events: list[PendingScheduledEvent] | None = None
    """Changes scheduled to apply later: cancellation, plan change or amendment."""

    plan_option_id: PlanOptionId | None = None
    """The plan option it bought; absent for a subscription made before plan options."""

    purchase_order: str | None = None

    resource_id: ResourceId | None = None
    """The stored resource it is for: it bills the metrics attributed to that resource's type,
    for the events carrying its key value. Absent for the whole customer."""

    scheduled_cancellation_date: date | None = None
    """Date the subscription ends at the start of, when a cancellation is scheduled: its first
    day without service. `end_date` is not affected by a scheduled cancellation."""

    trial_duration: int | None = None
    """Trial duration in days"""

    usage_filter: UsageFilter | None = None
    """Deprecated, use `resource_id`: the resource as a filter, when its type has a single key
    (the key as `property`, its key value as `value`)."""

    usage_filter_effective_from: datetime | None = None
    """Deprecated: with `usage_filter`, the start date.

    .. deprecated:: This field is deprecated."""

    warnings: list[str] | None = None
    """What it is sold with as it stands, worth showing: `plan_sold_for_mismatch` (the plan is
    sold for another target), `metric_not_attributed` (its resource never bills some metrics
    it prices, listed in `metrics_not_attributed`)."""
