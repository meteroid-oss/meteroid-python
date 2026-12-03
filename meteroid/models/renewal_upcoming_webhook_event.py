# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date, datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_id import CustomerId
    from .event_id import EventId
    from .event_type import EventType
    from .renewal_mode import RenewalMode
    from .renewal_source import RenewalSource
    from .subscription_id import SubscriptionId


@dataclasses.dataclass(kw_only=True)
class RenewalUpcomingWebhookEvent(BaseModel):
    """The `RenewalUpcomingWebhookEvent` object."""

    currency: str

    customer_id: CustomerId

    days_before: int
    """The checkpoint reached: how many days before the opt-out deadline, else the date."""

    mode: RenewalMode

    mrr_cents: int

    plan_name: str

    renewal_date: date
    """The day the subscription renews, ends or cancels."""

    source: RenewalSource

    subscription_id: SubscriptionId

    id: EventId

    timestamp: datetime

    type: EventType

    auto_renew: bool | None = None
    """The term's renewal, for a subscription under a contract term."""

    notice_days: int | None = None

    opt_out_deadline: date | None = None
    """The last day the renewal can be opted out of, for a term renewing with notice."""

    renewal_months: int | None = None

    uplift_percent: str | None = None
    """Percent added at the renewal to each fee priced by one amount, as a decimal string."""
