# this file is @generated
from __future__ import annotations

import dataclasses
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class UnitPrice(BaseModel):
    """The price this customer agreed for one credit of a unit, in major units of `currency`."""

    currency: str
    """The customer's currency (ISO 4217)."""

    price: Decimal
    """The price of one credit, a decimal string."""
