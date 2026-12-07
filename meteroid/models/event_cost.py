# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .credit_unit_ref import CreditUnitRef


@dataclasses.dataclass(kw_only=True)
class EventCost(BaseModel):
    """An event's cost at the price in force, unrounded: a decimal string in the currency's (or the
    credit unit's) major unit."""

    amount_decimal: Decimal
    """In the major unit of `currency` or `credit_unit`."""

    credit_unit: CreditUnitRef | None = None
    """The credit unit, for usage priced in credit."""

    currency: str | None = None
    """ISO 4217, for a cost in money; absent beside `credit_unit`."""
