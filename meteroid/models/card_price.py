# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .cadence import Cadence
    from .card_extra import CardExtra
    from .card_levels import CardLevels


@dataclasses.dataclass(kw_only=True)
class CardPrice(BaseModel):
    """What a card reads as its price."""

    extras: list[CardExtra]
    """The card's items in the order they read, one of them its `lead`."""

    from_lowest: bool
    """The price is the lowest of several levels: "from"."""

    lead_price: Decimal
    """A decimal string in the page's currency: the card's lead price."""

    partial: bool
    """A charge could not be shown: never read as free."""

    cadence: Cadence | None = None
    """How often it bills; absent for a plan billing only usage or one-time charges."""

    levels: CardLevels | None = None
    """The usage levels a visitor picks between, the card's amount reading the lowest."""

    monthly_equivalent: Decimal | None = None
    """`lead_price` per month, for a price billed on a longer period."""

    saving_percent: Decimal | None = None
    """The percent saved paying `lead_price` each `cadence` rather than the monthly price each
    month, whole, rounded down (`"16"`); none unless something is saved."""
