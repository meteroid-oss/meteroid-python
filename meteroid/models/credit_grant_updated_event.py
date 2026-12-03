# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .credit_applies_to import CreditAppliesTo
    from .credit_grant_id import CreditGrantId
    from .customer_id import CustomerId
    from .event_id import EventId
    from .event_type import EventType


@dataclasses.dataclass(kw_only=True)
class CreditGrantUpdatedEvent(BaseModel):
    """The `CreditGrantUpdatedEvent` object."""

    applicable_product_ids: list[str]
    """The products whose charges the grant pays; empty when it pays every product."""

    applies_to: CreditAppliesTo
    """What the grant pays: ALL any charge, USAGE only usage charges."""

    credit_grant_id: CreditGrantId

    customer_id: CustomerId

    effective_at: datetime
    """When the grant's credit becomes usable."""

    id: EventId

    timestamp: datetime

    type: EventType

    credit_unit: str | None = None
    """The credit unit (its code) the grant is in; absent for a currency."""

    credit_unit_precision: int | None = None
    """Decimal places of `credit_unit`."""

    currency: str | None = None
    """Absent when the grant is in a credit unit."""

    expires_at: datetime | None = None
    """When its credit expires; null when it never does."""

    subscription_id: str | None = None
    """The subscription the grant belongs to: it pays only that subscription's charges. Null when
    it pays any of the customer's subscriptions."""
