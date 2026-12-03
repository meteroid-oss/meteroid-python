# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .product_fee_structure import ProductFeeStructure, ProductFeeStructureParam


@dataclasses.dataclass(kw_only=True)
class UpdateProductRequest(BaseModel):
    """The `UpdateProductRequest` object."""

    description: str | None | Unset = UNSET

    fee_structure: ProductFeeStructure | ProductFeeStructureParam | None | Unset = UNSET
    """Ignored: the charges using the product own how it is billed."""

    name: str | None | Unset = UNSET


class UpdateProductRequestParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdateProductRequest` as a dict, keyed by its JSON names: methods take either."""

    description: str | None

    fee_structure: ProductFeeStructure | ProductFeeStructureParam | None
    """Ignored: the charges using the product own how it is billed."""

    name: str | None
