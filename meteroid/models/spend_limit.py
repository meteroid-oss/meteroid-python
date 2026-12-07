# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date, datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .spend_limit_action import SpendLimitAction
    from .spend_limit_id import SpendLimitId
    from .spend_limit_set_by import SpendLimitSetBy
    from .spend_limit_status import SpendLimitStatus


@dataclasses.dataclass(kw_only=True)
class SpendLimit(BaseModel):
    """Alerts on the usage charges of a customer's current billing periods in one currency, at
    percentages of an amount. Meteroid never stops usage nor charges anything for a limit."""

    action: SpendLimitAction

    amount: int
    """In minor units of the currency."""

    archived: bool
    """Archived: it no longer alerts."""

    archived_at: datetime | None
    """When it was archived; none on a live limit."""

    created_at: datetime

    currency: str
    """ISO 4217."""

    id: SpendLimitId
    """The limit's id."""

    notify_customer: bool
    """Whether the customer receives its alerts by email."""

    set_by: SpendLimitSetBy

    status: SpendLimitStatus

    threshold_percents: list[str]
    """Whole percents of the amount at which an alert is sent, ascending (`["50", "80"]`);
    reaching the amount always sends one."""

    updated_at: datetime

    version: int
    """Send it back as `expected_version` to change the limit."""

    as_of: datetime | None = None
    """When `spend` was last measured."""

    resets_at: date | None = None
    """When the earliest of those periods ends, resetting part or all of the spend."""

    spend: int | None = None
    """Usage charges of the current billing periods of the customer's subscriptions in the
    currency, usage not invoiced yet included, in minor units. Absent until first measured."""
