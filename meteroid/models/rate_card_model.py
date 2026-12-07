# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .dimension_rate import DimensionRate, DimensionRateParam


@dataclasses.dataclass(kw_only=True)
class RateCardModel(BaseModel):
    """Usage rated by a rate card's dated rates."""

    rate_card: str
    """The rate card, by code or id."""

    type: t.Literal["rate_card"] = "rate_card"
    """`rate_card`: names this variant of `PriceModel`."""

    multiplier: Decimal | None = None
    """Scales every rate of the card (1.2: 20% over the card)."""

    overrides: list[DimensionRate] | None = None
    """The price's own rate for these exact keys, in the card's dimensions, unscaled: it wins over
    the card's entry of the same key, never over a more specific one."""


class _RateCardModelParamRequired(t.TypedDict):
    rate_card: str
    """The rate card, by code or id."""

    type: t.Literal["rate_card"]
    """`rate_card`: names this variant of `PriceModel`."""


class RateCardModelParam(_RateCardModelParamRequired, total=False):
    """The JSON of :class:`RateCardModel` as a dict, keyed by its JSON names: methods take either."""

    multiplier: Decimal | None
    """Scales every rate of the card (1.2: 20% over the card)."""

    overrides: t.Sequence[DimensionRate | DimensionRateParam]
    """The price's own rate for these exact keys, in the card's dimensions, unscaled: it wins over
    the card's entry of the same key, never over a more specific one."""
