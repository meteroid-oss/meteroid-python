# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .price_entry import PriceEntry, PriceEntryParam
    from .product_ref import ProductRef, ProductRefParam


@dataclasses.dataclass(kw_only=True)
class ExtraComponent(BaseModel):
    """The `ExtraComponent` object."""

    name: str

    price_entry: PriceEntry | PriceEntryParam

    product_ref: ProductRef | ProductRefParam


class ExtraComponentParam(t.TypedDict):
    """The JSON of :class:`ExtraComponent` as a dict, keyed by its JSON names: methods take either."""

    name: str

    price_entry: PriceEntry | PriceEntryParam

    product_ref: ProductRef | ProductRefParam
