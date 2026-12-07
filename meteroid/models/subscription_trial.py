# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date, datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .first_charge_estimate import FirstChargeEstimate
    from .offer_ref import OfferRef
    from .plan_ref import PlanRef
    from .trial_at_end import TrialAtEnd
    from .trial_missing_payment_method import TrialMissingPaymentMethod
    from .trial_status import TrialStatus


@dataclasses.dataclass(kw_only=True)
class SubscriptionTrial(BaseModel):
    """The subscription's trial, the free period before it is billed, as recorded at its start;
    absent when it has none. Lists carry its `status`, `days` and dates; the rest is read on a
    single subscription."""

    billing_start_date: date
    """The day billing starts when the subscription converts: its end."""

    days: int
    """Its length in days, from its start."""

    end_date: date
    """Exclusive: the day after its last."""

    start_date: date
    """Its first day."""

    status: TrialStatus
    """Where it stands."""

    at_end: TrialAtEnd | None = None
    """What its end does."""

    ended_at: datetime | None = None
    """When it ended; absent while it runs."""

    entitlements_from: PlanRef | None = None
    """The plan whose entitlements it gives over the subscription's own; none: its own."""

    first_charge_estimate: FirstChargeEstimate | None = None
    """What its end is estimated to charge first, while it runs and converts."""

    has_payment_method: bool | None = None
    """Whether the subscription has a payment method it is charged or invoiced with."""

    missing_payment_method: TrialMissingPaymentMethod | None = None
    """What a converting end does if the subscription is charged automatically and has no
    payment method then."""

    offer: OfferRef | None = None
    """The offer it came from."""
