# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .cadence import Cadence
    from .extra_kind import ExtraKind


@dataclasses.dataclass(kw_only=True)
class CardExtra(BaseModel):
    """An item of a card, in the order it reads."""

    from_lowest: bool
    """`price` is the lowest rate of its tiers: "from"."""

    kind: ExtraKind
    """What it prices."""

    lead: bool
    """The card's price: the others read beside it."""

    name: str
    """The charge's name; empty for the base price."""

    block_size: int | None = None
    """`price` is per this many units."""

    cadence: Cadence | None = None
    """How often a recurring item bills."""

    included: Decimal | None = None
    """Units free before `price` applies ("3 seats included"), a whole decimal string."""

    percent: Decimal | None = None
    """A share of the amount the usage sums, a decimal string: `"0.7"` for 0.7% of it. `price`
    is then absent."""

    price: Decimal | None = None
    """A decimal string in the page's currency: the base price; per seat or unit; once; a
    pack's. Absent for usage at a rate card's or by-dimension rates, and levels whose overage
    varies."""

    unit: str | None = None
    """What a unit is called ("seat", "request")."""
