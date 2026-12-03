# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .product_fee_structure import ProductFeeStructure, ProductFeeStructureParam
    from .product_fee_type_enum import ProductFeeTypeEnum, ProductFeeTypeEnumLiteral


@dataclasses.dataclass(kw_only=True)
class NewProductRef(BaseModel):
    """The `NewProductRef` object."""

    fee_structure: ProductFeeStructure | ProductFeeStructureParam

    fee_type: ProductFeeTypeEnum | ProductFeeTypeEnumLiteral

    name: str

    type: t.Literal["NEW"] = "NEW"


class NewProductRefParam(t.TypedDict):
    """The JSON of :class:`NewProductRef` as a dict, keyed by its JSON names: methods take either."""

    fee_structure: ProductFeeStructure | ProductFeeStructureParam

    fee_type: ProductFeeTypeEnum | ProductFeeTypeEnumLiteral

    name: str

    type: t.Literal["NEW"]
