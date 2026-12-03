# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .matrix_dimension import MatrixDimension, MatrixDimensionParam


@dataclasses.dataclass(kw_only=True)
class MatrixRow(BaseModel):
    """The `MatrixRow` object."""

    dimension1: MatrixDimension

    per_unit_price: Decimal

    dimension2: MatrixDimension | None = None


class _MatrixRowParamRequired(t.TypedDict):
    dimension1: MatrixDimension | MatrixDimensionParam

    per_unit_price: Decimal


class MatrixRowParam(_MatrixRowParamRequired, total=False):
    """The JSON of :class:`MatrixRow` as a dict, keyed by its JSON names: methods take either."""

    dimension2: MatrixDimension | MatrixDimensionParam | None
