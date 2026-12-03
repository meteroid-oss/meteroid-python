# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class RateCardPlanPricing(BaseModel):
    """The `RateCardPlanPricing` object."""

    rate_card_id: str

    type: t.Literal["RATE_CARD"] = "RATE_CARD"

    multiplier: Decimal | None = None


class _RateCardPlanPricingParamRequired(t.TypedDict):
    rate_card_id: str

    type: t.Literal["RATE_CARD"]


class RateCardPlanPricingParam(_RateCardPlanPricingParamRequired, total=False):
    """The JSON of :class:`RateCardPlanPricing` as a dict, keyed by its JSON names: methods take either."""

    multiplier: Decimal | None
