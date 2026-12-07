# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_ref import CustomerRef
    from .first_charge_estimate import FirstChargeEstimate
    from .subscription import Subscription


@dataclasses.dataclass(kw_only=True)
class TrialEndingEventData(BaseModel):
    """A subscription's trial ends within 7 days, once per trial end (at its start when it is
    shorter)."""

    customer: CustomerRef

    end_date: date
    """The trial's end, exclusive."""

    has_payment_method: bool
    """Whether the subscription has a payment method it is charged or invoiced with."""

    subscription: Subscription
    """The subscription, as `GET /subscriptions/{id}` reads it."""

    billing_start_date: date | None = None
    """When billing starts, the trial converting at its end; absent when its end cancels the
    subscription, switches plan or waits for a decision."""

    first_charge_estimate: FirstChargeEstimate | None = None
    """What the trial's end is estimated to charge first, when it converts."""
