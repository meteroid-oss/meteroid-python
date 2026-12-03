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
class WalletDepletedEvent(BaseModel):
    """The `WalletDepletedEvent` object."""

    customer_id: CustomerId

    id: EventId

    timestamp: datetime

    type: EventType

    credit_unit: str | None = None
    """The credit unit (its code) the amounts are in; absent for a currency."""

    credit_unit_precision: int | None = None
    """Decimal places of `credit_unit`: amounts are integers of 10^-precision credit."""

    currency: str | None = None
    """Absent when the amounts are in a credit unit."""
