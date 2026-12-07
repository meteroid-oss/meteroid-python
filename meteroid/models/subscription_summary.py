# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .activation import Activation
    from .cadence import Cadence
    from .current_period import CurrentPeriod
    from .customer_ref import CustomerRef
    from .dates import Dates
    from .invoicing import Invoicing
    from .money import Money
    from .payment_methods import PaymentMethods
    from .plan_ref import PlanRef
    from .resource_ref import ResourceRef
    from .subscription_grant import SubscriptionGrant
    from .subscription_id import SubscriptionId
    from .subscription_status import SubscriptionStatus
    from .subscription_trial import SubscriptionTrial


@dataclasses.dataclass(kw_only=True)
class SubscriptionSummary(BaseModel):
    """A subscription as lists read it: what the subscription itself holds. A single read adds
    its charges, levels, quantities, add-ons, coupons, schedule, cancellation, minimum and portal
    (`Subscription`)."""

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
