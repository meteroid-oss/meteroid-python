# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .activation import Activation
    from .applied_coupon import AppliedCoupon
    from .cadence import Cadence
    from .cancellation import Cancellation
    from .contract_charge import ContractCharge
    from .current_period import CurrentPeriod
    from .customer_ref import CustomerRef
    from .dates import Dates
    from .entitlement import Entitlement
    from .invoicing import Invoicing
    from .minimum import Minimum
    from .money import Money
    from .payment_methods import PaymentMethods
    from .plan_ref import PlanRef
    from .quantity_state import QuantityState
    from .resource_ref import ResourceRef
    from .scheduled_change import ScheduledChange
    from .subscribed_add_on import SubscribedAddOn
    from .subscription_charge import SubscriptionCharge
    from .subscription_checkout import SubscriptionCheckout
    from .subscription_grant import SubscriptionGrant
    from .subscription_id import SubscriptionId
    from .subscription_portal import SubscriptionPortal
    from .subscription_status import SubscriptionStatus
    from .subscription_trial import SubscriptionTrial


@dataclasses.dataclass(kw_only=True)
class Subscription(BaseModel):
    """A subscription read whole."""

    activation: Activation
    """What starts it."""

    billing_day_anchor: int
    """The day of the month its periods start on, 1 to 31 (a shorter month starts its period on
    its last day)."""

    cadence: Cadence
    """How often it renews."""

    created_at: datetime
    """When it was created."""

    currency: str
    """What it is billed in (ISO 4217). A subscription billing nothing follows its customer's
    currency until it bills (`currency_provisional`)."""

    currency_provisional: bool
    """Its currency follows its customer's: it bills nothing yet, and the first money it bills
    fixes it (ADR-0028)."""

    current_period: CurrentPeriod
    """The billing period it is in."""

    custom_properties: dict[str, t.Any]
    """Values of the tenant's subscription properties, by key."""

    customer: CustomerRef
    """The customer billed."""

    dates: Dates
    """Its start, end, billing start, activation and ending."""

    grants: list[SubscriptionGrant]
    """What the offers applied to it give: each grant with its window, where it came from and
    what it wrote."""

    id: SubscriptionId
    """The subscription's id, `sub_…`."""

    invoicing: Invoicing
    """How it is invoiced."""

    mrr: Money
    """Monthly recurring revenue, tax excluded."""

    plan: PlanRef
    """The plan, with the version and option it is on."""

    status: SubscriptionStatus
    """Where it is in its life."""

    tax_inclusive: bool
    """Its prices are quoted tax included (its plan version's, when it was created)."""

    updated_at: datetime
    """When it, or anything read of it, last changed."""

    add_ons: list[SubscribedAddOn]
    """The add-ons it holds."""

    charges: list[SubscriptionCharge]
    """The charges it bills: its plan's, its add-ons' and those added to it."""

    coupons: list[AppliedCoupon]
    """The codes redeemed on it, oldest first: a code's own discount, or the offer it gives."""

    entitlement_overrides: list[Entitlement]
    """Its own entitlement rows, the subscription tier (`set` only)."""

    levels: dict[str, Decimal]
    """The level of each usage-levels charge, by product code, as the usage it includes:
    `{"api": "10000"}`, its free level too (whose charge reads as an allowance, a `usage`
    charge with `included` and its overage price)."""

    metrics_not_attributed: list[str]
    """With `metric_not_attributed`: the codes of the metrics it prices that are not attributed
    to its resource's type, so it bills none of their usage."""

    quantities: dict[str, QuantityState]
    """The managed quantities it holds (seats), by code."""

    schedule: list[ScheduledChange]
    """The changes waiting for their date, soonest first."""

    warnings: list[str]
    """Read whole, what it is sold with as it stands: `plan_sold_for_mismatch` (the plan is sold
    for another resource type than the subscription's resource, or for the customer),
    `metric_not_attributed` (its resource never bills some metrics it prices)."""

    external_id: str | None = None
    """The integrator's own id, unique per tenant; paths take it in place of the id."""

    payment_methods: PaymentMethods | None = None
    """How its invoices are paid; absent: as its invoicing entity offers."""

    resource: ResourceRef | None = None
    """The stored resource it is for (a workspace, a project), fixed once active: it bills the
    metrics attributed to that resource's type, for the events carrying its key value. Absent:
    the whole customer."""

    trial: SubscriptionTrial | None = None
    """Its trial; absent when it has none."""

    cancellation: Cancellation | None = None
    """The cancellation waiting for its date; absent when none is scheduled."""

    checkout_session: SubscriptionCheckout | None = None
    """Answered by `POST /subscriptions` with `activation: on_checkout`: the checkout session
    the customer pays on, which activates it. Absent otherwise."""

    contract_charges: list[ContractCharge] | None = None
    """What its contract bills once, apart from its charges: an early-termination fee, a
    milestone of its payment schedule billed or billed by its ending. Absent when none."""

    minimum: Minimum | None = None
    """The floor on what it is billed each period; absent when it has none."""

    portal: SubscriptionPortal | None = None
    """How the customer portal treats it: its own portal policy and the actions it sets over the
    policy it follows."""
