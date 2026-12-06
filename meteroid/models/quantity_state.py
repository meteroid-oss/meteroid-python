# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .pending_quantity import PendingQuantity


@dataclasses.dataclass(kw_only=True)
class QuantityState(BaseModel):
    """A managed quantity the subscription holds (seats)."""

    held: Decimal
    """The count in force now, as a decimal string."""

    pending: list[PendingQuantity]
    """The counts to come, soonest first, each the count once it applies."""
