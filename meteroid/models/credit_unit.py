# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .credit_unit_id import CreditUnitId
    from .product_ref import ProductRef


@dataclasses.dataclass(kw_only=True)
class CreditUnit(BaseModel):
    """A denomination usage is priced and credit granted in instead of money, with its selling price
    per currency."""

    archived: bool
    """No new price, pack or grant may use it; what uses it keeps working."""

    code: str
    """4 to 64 characters A-Z, 0-9 or `_`, starting with a letter; immutable."""

    created_at: datetime

    id: CreditUnitId

    name: str
    """"Credit"."""

    plural_name: str
    """"Credits"."""

    precision: int
    """Decimal places of an amount in the unit, 0 to 6; immutable."""

    prices: dict[str, Decimal]
    """The price of one unit per currency, in its major unit."""

    updated_at: datetime

    product: ProductRef | None = None
    """The product its sales are booked under (tax category, accounting code); none: the unit is
    not sold."""

    symbol: str | None = None
    """Printed beside amounts in the unit, at most 8 characters."""
