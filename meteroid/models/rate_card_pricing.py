# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class RateCardPricing(BaseModel):
    """Usage rated by a rate card's entries in force each day, each rate scaled by `multiplier`."""

    rate_card_id: str

    type: t.Literal["RATE_CARD"] = "RATE_CARD"

    multiplier: Decimal | None = None


class _RateCardPricingParamRequired(t.TypedDict):
    rate_card_id: str

    type: t.Literal["RATE_CARD"]


class RateCardPricingParam(_RateCardPricingParamRequired, total=False):
    """The JSON of :class:`RateCardPricing` as a dict, keyed by its JSON names: methods take either."""

    multiplier: Decimal | None
