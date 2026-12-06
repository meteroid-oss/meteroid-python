# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date, datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_ref import CustomerRef
    from .subscription import Subscription
    from .trial_status import TrialStatus


@dataclasses.dataclass(kw_only=True)
class TrialEndedEventData(BaseModel):
    """A subscription's trial ended, and where it stands (`status`). Sent again when a trial
    awaiting a payment or a decision resolves."""

    customer: CustomerRef

    end_date: date
    """The trial's end, exclusive."""

    ended_at: datetime
    """When it ended."""

    status: TrialStatus
    """Where it stands once ended."""

    subscription: Subscription
    """The subscription, as `GET /subscriptions/{id}` reads it."""
