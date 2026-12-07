# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .credit_unit_ref import CreditUnitRef


@dataclasses.dataclass(kw_only=True)
class LineCredits(BaseModel):
    """Usage priced in a credit unit: the line's money amounts carry only what the customer's
    credits did not cover, billed at `rate`."""

    consumed: int
    """The credit the line's usage consumed, in 10^-`precision` credit."""

    covered: int
    """Of `consumed`, what the customer's credits paid."""

    credit_unit: CreditUnitRef
    """The credit unit the usage is priced in."""

    precision: int
    """Credit amounts are integers in 10^-precision credit."""

    rate: Decimal
    """The currency's major units per credit."""

    unit_price: Decimal | None = None
    """Credits per usage unit."""
