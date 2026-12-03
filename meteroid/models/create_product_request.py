# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .product_family_id import ProductFamilyId
    from .product_fee_structure import ProductFeeStructure, ProductFeeStructureParam


@dataclasses.dataclass(kw_only=True)
class CreateProductRequest(BaseModel):
    """The `CreateProductRequest` object."""

    name: str

    product_family_id: ProductFamilyId

    catalog: bool | None = None

    description: str | None | Unset = UNSET

    fee_structure: ProductFeeStructure | ProductFeeStructureParam | None = None
    """Kept and shown back while the product's charges don't bill it one way; billing reads the
    charges' own structure."""


class _CreateProductRequestParamRequired(t.TypedDict):
    name: str

    product_family_id: ProductFamilyId


class CreateProductRequestParam(_CreateProductRequestParamRequired, total=False):
    """The JSON of :class:`CreateProductRequest` as a dict, keyed by its JSON names: methods take either."""

    catalog: bool

    description: str | None

    fee_structure: ProductFeeStructure | ProductFeeStructureParam
    """Kept and shown back while the product's charges don't bill it one way; billing reads the
    charges' own structure."""
