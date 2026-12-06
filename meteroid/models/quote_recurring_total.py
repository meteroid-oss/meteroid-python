# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .cadence import Cadence


@dataclasses.dataclass(kw_only=True)
class QuoteRecurringTotal(BaseModel):
    """What the quote bills by cadence, in minor units, before tax."""

    amount: int

    list_amount: int
    """Before the lines' discounts."""

    cadence: Cadence | None = None
    """Absent: billed once."""
