# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .dimension_rate import DimensionRate, DimensionRateParam
    from .rate_card_unmatched import RateCardUnmatched, RateCardUnmatchedLiteral


@dataclasses.dataclass(kw_only=True)
class DimensionRatesPlanPricing(BaseModel):
    """Usage rated by its dimensions at rates the price holds, matched as a rate card's keys are:
    the most specific key wins. Rates a matrix can hold are returned as MATRIX."""

    dimensions: list[str]
    """In the order that decides between keys equally specific on an earlier one."""

    rates: list[DimensionRate]

    type: t.Literal["DIMENSION_RATES"] = "DIMENSION_RATES"

    on_unmatched: RateCardUnmatched | None = None

    unit_size: Decimal | None = None
    """Rates are per this many units of the metric (1000000: per 1M tokens); 1 when absent."""


class _DimensionRatesPlanPricingParamRequired(t.TypedDict):
    dimensions: list[str]
    """In the order that decides between keys equally specific on an earlier one."""

    rates: t.Sequence[DimensionRate | DimensionRateParam]

    type: t.Literal["DIMENSION_RATES"]


class DimensionRatesPlanPricingParam(
    _DimensionRatesPlanPricingParamRequired, total=False
):
    """The JSON of :class:`DimensionRatesPlanPricing` as a dict, keyed by its JSON names: methods take either."""

    on_unmatched: RateCardUnmatched | RateCardUnmatchedLiteral

    unit_size: Decimal
    """Rates are per this many units of the metric (1000000: per 1M tokens); 1 when absent."""
