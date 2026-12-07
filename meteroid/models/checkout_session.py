# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date, datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .after_trial import AfterTrial
    from .checkout_add_on import CheckoutAddOn
    from .checkout_invoicing import CheckoutInvoicing
    from .checkout_kind import CheckoutKind
    from .checkout_session_id import CheckoutSessionId
    from .checkout_status import CheckoutStatus
    from .coupon_ref import CouponRef
    from .customer_ref import CustomerRef
    from .plan_ref import PlanRef
    from .resource_ref import ResourceRef
    from .subscription_offer_input import SubscriptionOfferInput
    from .subscription_ref import SubscriptionRef
    from .subscription_trial_input import SubscriptionTrialInput


@dataclasses.dataclass(kw_only=True)
class CheckoutSession(BaseModel):
    """A hosted checkout: the customer pays on `url`, which creates (or changes) the subscription.
    The quantities, levels and charges asked are the page's and the subscription's, not read back
    here; a list item carries no `url` (read it on the session)."""

    add_ons: list[CheckoutAddOn]
    """The add-ons bought with it."""

    coupons: list[CouponRef]
    """A coupon deleted since the session was created is left out."""

    created_at: datetime
    """When it was created."""

    customer: CustomerRef
    """The customer checking out."""

    id: CheckoutSessionId
    """The session's id."""

    invoicing: CheckoutInvoicing
    """The invoicing terms of the subscription it creates."""

    plan: PlanRef
    """The plan bought, with its version and option."""

    status: CheckoutStatus
    """Where it stands."""

    type: CheckoutKind
    """What it buys."""

    after_trial: AfterTrial | None = None
    """What the subscription bills each period once its trial ends; read on a single session
    with a trial."""

    billing_day_anchor: int | None = None
    """The day of the month periods start on; the start date's when absent."""

    cancel_url: str | None = None
    """Where the customer may leave to without paying."""

    completed_at: datetime | None = None
    """When it was paid."""

    end_date: date | None = None
    """The day the subscription stops renewing; it renews until cancelled when absent."""

    expires_at: datetime | None = None
    """Absent: it never expires."""

    metadata: dict[str, t.Any] | None = None
    """The integrator's own key-value data, as sent."""

    metrics_not_attributed: list[str] | None = None
    """With `metric_not_attributed`: the codes of the metrics it prices that are not attributed
    to its resource's type, so its subscription would bill none of their usage."""

    offer: SubscriptionOfferInput | None = None
    """What the subscription it creates is given beside its plan, as asked; absent when left out
    (the plan's start offer, nothing when the customer already had it)."""

    resource: ResourceRef | None = None
    """The resource the subscription is for; none: the whole customer."""

    start_date: date | None = None
    """When billing starts; the day it is paid when absent."""

    subscription: SubscriptionRef | None = None
    """The subscription created (or changed) by the checkout."""

    success_url: str | None = None
    """Where the customer is sent once paid, `checkout_session_id` appended."""

    trial: SubscriptionTrialInput | None = None
    """The trial the subscription it creates asks for, as sent, its plans by code; absent when
    left out (the chosen offer's)."""

    url: str | None = None
    """The hosted page, while the customer can pay."""

    warnings: list[str] | None = None
    """On creation, what its subscription would be accepted with: `plan_sold_for_mismatch` (the
    plan is sold for another target), `metric_not_attributed` (its resource would never bill
    some metrics it prices)."""
