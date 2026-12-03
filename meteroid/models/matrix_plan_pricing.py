# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .matrix_row import MatrixRow, MatrixRowParam


@dataclasses.dataclass(kw_only=True)
class MatrixPlanPricing(BaseModel):
    """Rates by dimension a matrix can hold: per unit, one or two dimensions, each key of exact
    values, `*` only as the second for a cell of one dimension. Returned for such rates, as before
    DIMENSION_RATES; other rates are returned as DIMENSION_RATES. Deprecated as input: read as
    DIMENSION_RATES of exact values."""

    rates: list[MatrixRow]

    type: t.Literal["MATRIX"] = "MATRIX"


class MatrixPlanPricingParam(t.TypedDict):
    """The JSON of :class:`MatrixPlanPricing` as a dict, keyed by its JSON names: methods take either."""

    rates: t.Sequence[MatrixRow | MatrixRowParam]

    type: t.Literal["MATRIX"]
