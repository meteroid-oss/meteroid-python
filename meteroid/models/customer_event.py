# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_id import CustomerId
    from .event_id import EventId
    from .event_type import EventType


@dataclasses.dataclass(kw_only=True)
class CustomerEvent(BaseModel):
    """Event-specific webhook schemas for type-safe webhook payloads"""

    custom_properties: t.Any
    """User-defined custom property values, keyed by definition key."""

    customer_id: CustomerId

    invoicing_emails: list[str]

    name: str

    id: EventId

    timestamp: datetime

    type: EventType

    alias: str | None = None

    billing_email: str | None = None

    currency: str | None = None
    """Absent until the customer's first subscription, invoice or wallet credit."""

    phone: str | None = None
