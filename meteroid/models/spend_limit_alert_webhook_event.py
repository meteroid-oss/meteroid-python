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
    from .spend_limit_id import SpendLimitId
    from .webhook_out_spend_limit_action import WebhookOutSpendLimitAction
    from .webhook_out_spend_limit_set_by import WebhookOutSpendLimitSetBy


@dataclasses.dataclass(kw_only=True)
class SpendLimitAlertWebhookEvent(BaseModel):
    """The `SpendLimitAlertWebhookEvent` object."""

    action: WebhookOutSpendLimitAction

    amount: int
    """The limit, in minor units of its currency."""

    as_of: datetime

    currency: str
    """ISO 4217 code of the limit's currency."""

    customer_id: CustomerId

    exact: bool
    """Always false: spend is computed from usage aggregated asynchronously."""

    set_by: WebhookOutSpendLimitSetBy

    spend_limit_id: SpendLimitId

    threshold_pct: int
    """Percentage of the limit the notification is for; 100 is the limit itself, and on
    `spend_limit.cleared` the limit the spend fell back under."""

    used: int
    """Usage charges of the current billing periods, in minor units, including usage not
    invoiced yet."""

    id: EventId

    timestamp: datetime

    type: EventType

    customer_alias: str | None = None

    resets_at: date | None = None
    """When the earliest current billing period ends, resetting part or all of the spend."""
