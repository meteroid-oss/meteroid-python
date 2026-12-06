# this file is @generated
from __future__ import annotations

import dataclasses
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class CardLevel(BaseModel):
    """A usage level a visitor may pick on a card."""

    included: Decimal
    """The usage included each period, in the metric's unit, a whole decimal string."""

    price: Decimal
    """The card's price with this level, a decimal string in the page's currency."""

    monthly_equivalent: Decimal | None = None
    """`price` per month, for a card billed on a longer period."""

    overage_rate: Decimal | None = None
    """Per unit used above `included`; none when priced in a credit unit or left off the card."""
