# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class Tier(BaseModel):
    """A tier of a graduated or volume price: it runs from `first_unit` up to the next tier's."""

    first_unit: Decimal
    """The first unit the tier prices, a whole decimal string; the first tier starts at `"0"`,
    the next ones strictly above."""

    unit_price: Decimal
    """Per unit in the tier, a decimal string in the currency's major unit."""

    flat_cap: Decimal | None = None
    """The most the tier bills: its units' amount and `flat_fee` together, capped."""

    flat_fee: Decimal | None = None
    """A fee for reaching the tier, added to its units' amount."""


class _TierParamRequired(t.TypedDict):
    first_unit: Decimal
    """The first unit the tier prices, a whole decimal string; the first tier starts at `"0"`,
    the next ones strictly above."""

    unit_price: Decimal
    """Per unit in the tier, a decimal string in the currency's major unit."""


class TierParam(_TierParamRequired, total=False):
    """The JSON of :class:`Tier` as a dict, keyed by its JSON names: methods take either."""

    flat_cap: Decimal | None
    """The most the tier bills: its units' amount and `flat_fee` together, capped."""

    flat_fee: Decimal | None
    """A fee for reaching the tier, added to its units' amount."""
