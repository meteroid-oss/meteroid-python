# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .price_line_change import PriceLineChange


@dataclasses.dataclass(kw_only=True)
class PriceChangeLine(BaseModel):
    """One of a subscription's prices, before and after the change."""

    change: PriceLineChange

    name: str

    usage: bool
    """Billed by usage: its rate changes, the period's amounts do not show it."""

    current: Decimal | None = None
    """The one amount it is priced by, in the currency's major unit; absent for tiers or
    packages, and for a price added."""

    new: Decimal | None = None
    """The same after the change; absent for a price removed."""
