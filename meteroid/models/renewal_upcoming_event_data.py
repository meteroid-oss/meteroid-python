# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date, datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_ref import CustomerRef
    from .money import Money
    from .renewal_mode import RenewalMode
    from .renewal_source import RenewalSource
    from .renewal_term import RenewalTerm
    from .subscription import Subscription


@dataclasses.dataclass(kw_only=True)
class RenewalUpcomingEventData(BaseModel):
    """A subscription reached a notice checkpoint before it renews, its term ends or it cancels
    (`subscription.renewal_upcoming`, R-157)."""

    customer: CustomerRef

    days_before: int
    """The checkpoint reached: how many days before the opt-out deadline, else the date."""

    mode: RenewalMode

    mrr: Money
    """The subscription's monthly recurring revenue when the notice was made, tax excluded."""

    notified_at: datetime

    renewal_date: date
    """The day the subscription renews, ends or cancels."""

    source: RenewalSource

    subscription: Subscription
    """The subscription, as `GET /subscriptions/{id}` reads it."""

    opt_out_deadline: date | None = None
    """The last day the renewal can be opted out of, for a term renewing with notice."""

    term: RenewalTerm | None = None
    """The contract term, for a subscription under one."""
