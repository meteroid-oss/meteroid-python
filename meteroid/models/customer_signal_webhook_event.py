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


@dataclasses.dataclass(kw_only=True)
class CustomerSignalWebhookEvent(BaseModel):
    """The `CustomerSignalWebhookEvent` object."""

    category: str
    """expansion, risk, contracts or billing."""

    code: str
    """The built-in signal, e.g. `payment_failing` or `usage_collapse`."""

    customer_id: CustomerId

    fired_at: datetime

    name: str

    occurred_at: datetime
    """When it was raised, escalated or resolved."""

    severity: str
    """info, warning or critical."""

    signal_id: str
    """The signal: one per customer and window, raised then resolved."""

    window_date: date

    id: EventId

    timestamp: datetime

    type: EventType

    customer_name: str | None = None

    evidence: dict[str, t.Any] | None = None
    """What the signal measured, by signal."""

    impact_cents: int | None = None
    """The revenue at stake, signed, in `impact_currency`'s minor units."""

    impact_currency: str | None = None

    peak_severity: str | None = None
    """The highest severity the signal reached."""
