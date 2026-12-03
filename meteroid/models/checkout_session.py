# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date, datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .checkout_session_id import CheckoutSessionId
    from .checkout_session_status import CheckoutSessionStatus
    from .checkout_type import CheckoutType
    from .customer_id import CustomerId
    from .payment_methods_config import PaymentMethodsConfig
    from .plan_version_id import PlanVersionId
    from .subscription_id import SubscriptionId


@dataclasses.dataclass(kw_only=True)
class CheckoutSession(BaseModel):
    """The `CheckoutSession` object."""

    checkout_type: CheckoutType

    created_at: datetime

    customer_id: CustomerId

    id: CheckoutSessionId

    plan_version_id: PlanVersionId

    status: CheckoutSessionStatus

    billing_day_anchor: int | None = None

    billing_start_date: date | None = None

    cancel_url: str | None = None

    checkout_url: str | None = None

    completed_at: datetime | None = None

    coupon_code: str | None = None

    expires_at: datetime | None = None
    """When the session expires. None means the session never expires."""

    metrics_not_attributed: list[str] | None = None
    """With `metric_not_attributed`: the codes of the metrics it prices that are not attributed
    to its resource's type, so its subscription would bill none of their usage."""

    net_terms: int | None = None

    option: str | None = None
    """The alias of the plan option bought."""

    payment_methods_config: PaymentMethodsConfig | None = None

    resource_id: str | None = None
    """The stored resource the subscription is for; absent for the customer."""

    subscription_id: SubscriptionId | None = None

    success_url: str | None = None

    trial_duration_days: int | None = None

    warnings: list[str] | None = None
    """On creation, what its subscription would be accepted with: `plan_sold_for_mismatch` (the
    plan is sold for another target), `metric_not_attributed` (its resource would never bill
    some metrics it prices, listed in `metrics_not_attributed`)."""
