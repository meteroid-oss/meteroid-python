# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date, datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_id import CustomerId
    from .subscription_id import SubscriptionId
    from .trial_end_outcome import TrialEndOutcome


@dataclasses.dataclass(kw_only=True)
class TrialEndedEventData(BaseModel):
    """A subscription's trial ended, and how; sent again when an outcome awaiting a payment or a
    decision resolves."""

    customer_id: CustomerId

    ended_at: datetime

    outcome: TrialEndOutcome

    subscription_id: SubscriptionId

    trial_end: date
    """The trial's end, exclusive."""

    trial_offer_id: str | None = None
    """The trial offer it was redeemed from."""
