# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .dimension_rate import DimensionRate, DimensionRateParam
    from .unmatched import Unmatched, UnmatchedLiteral


@dataclasses.dataclass(kw_only=True)
class DimensionRatesModel(BaseModel):
    """Usage rated by its dimensions at rates the price holds, the most specific key winning."""

    dimensions: list[str]
    """The usage event properties the rates are keyed by, in key order: 1 to 4."""

    rates: list[DimensionRate]
    """1,000 rates at most."""

    type: t.Literal["dimension_rates"] = "dimension_rates"
    """`dimension_rates`: names this variant of `PriceModel`."""

    on_unmatched: Unmatched | None = None
    """What happens to usage no rate matches; `hold` when left out."""

    unit_size: Decimal | None = None
    """Rates are per this many units (1000000: per 1M tokens)."""


class _DimensionRatesModelParamRequired(t.TypedDict):
    dimensions: list[str]
    """The usage event properties the rates are keyed by, in key order: 1 to 4."""

    rates: t.Sequence[DimensionRate | DimensionRateParam]
    """1,000 rates at most."""

    type: t.Literal["dimension_rates"]
    """`dimension_rates`: names this variant of `PriceModel`."""


class DimensionRatesModelParam(_DimensionRatesModelParamRequired, total=False):
    """The JSON of :class:`DimensionRatesModel` as a dict, keyed by its JSON names: methods take either."""

    on_unmatched: Unmatched | UnmatchedLiteral | str
    """What happens to usage no rate matches; `hold` when left out."""

    unit_size: Decimal
    """Rates are per this many units (1000000: per 1M tokens)."""
