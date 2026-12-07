# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .sub_line_tier import SubLineTier


@dataclasses.dataclass(kw_only=True)
class SubLine(BaseModel):
    """A part of a line: a tier of a seat or usage price, a package, a rate of one dimension value."""

    amount: int
    """In minor units, before discounts and tax."""

    id: str
    """Its id within its line: a credit note credits it by it (`lines[].sub_lines[].id`)."""

    name: str
    """As printed (`First 1000`, `Next 4000`, `Packs of 100`…)."""

    quantity: Decimal
    """The units it prices, as a decimal string."""

    unit_price: Decimal
    """In the currency's major unit."""

    dimensions: dict[str, str] | None = None
    """The dimension values a rate by dimension priced."""

    raw_usage: Decimal | None = None
    """A package price's usage before it was rounded up to whole packages."""

    tier: SubLineTier | None = None
    """The tier it prices, on a tiered or volume price."""
