# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date, datetime
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_ref import CustomerRef
    from .spend_limit_id import SpendLimitId


@dataclasses.dataclass(kw_only=True)
class SpendLimitAlertEventData(BaseModel):
    """A customer's usage charges reached a percentage of a spend limit
    (`spend_limit.threshold_reached`), the limit itself (`spend_limit.reached`), or fell back under
    it (`spend_limit.cleared`). Amounts in minor units of `currency`. Meteroid never stops usage:
    `action` says what the limit's owner wants your product to do."""

    action: str

    amount: int

    as_of: datetime

    currency: str

    customer: CustomerRef

    exact: bool

    set_by: str

    spend: int
    """Usage charges of the current billing periods, usage not invoiced yet included."""

    spend_limit: SpendLimitId

    threshold_percent: Decimal
    """The percent of the limit reached, `"100"` the limit itself."""

    resets_at: date | None = None
    """When the earliest current billing period ends; absent without an active subscription."""
