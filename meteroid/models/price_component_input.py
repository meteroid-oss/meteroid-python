# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .fee import Fee, FeeParam
    from .product_id import ProductId


@dataclasses.dataclass(kw_only=True)
class PriceComponentInput(BaseModel):
    """The `PriceComponentInput` object."""

    fee: Fee | FeeParam

    name: str

    product_id: ProductId | None | Unset = UNSET


class _PriceComponentInputParamRequired(t.TypedDict):
    fee: Fee | FeeParam

    name: str


class PriceComponentInputParam(_PriceComponentInputParamRequired, total=False):
    """The JSON of :class:`PriceComponentInput` as a dict, keyed by its JSON names: methods take either."""

    product_id: ProductId | None
