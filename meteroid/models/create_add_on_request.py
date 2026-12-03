# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .price_id import PriceId
    from .product_fee_structure import ProductFeeStructure, ProductFeeStructureParam
    from .product_id import ProductId


@dataclasses.dataclass(kw_only=True)
class CreateAddOnRequest(BaseModel):
    """The `CreateAddOnRequest` object."""

    name: str

    price_id: PriceId

    product_id: ProductId

    description: str | None | Unset = UNSET

    fee_structure: ProductFeeStructure | ProductFeeStructureParam | None | Unset = UNSET
    """How the add-on bills its product. When absent, as the charges its price or product is
    linked to bill it, else as its pricing tells (a rate, a one-time fee, a credit pack, seats
    of the quantity the product names); required when that stays ambiguous. An add-on
    charging per seat has one instance at most."""

    max_instances_per_subscription: int | None | Unset = UNSET

    self_serviceable: bool | None = None


class _CreateAddOnRequestParamRequired(t.TypedDict):
    name: str

    price_id: PriceId

    product_id: ProductId


class CreateAddOnRequestParam(_CreateAddOnRequestParamRequired, total=False):
    """The JSON of :class:`CreateAddOnRequest` as a dict, keyed by its JSON names: methods take either."""

    description: str | None

    fee_structure: ProductFeeStructure | ProductFeeStructureParam | None
    """How the add-on bills its product. When absent, as the charges its price or product is
    linked to bill it, else as its pricing tells (a rate, a one-time fee, a credit pack, seats
    of the quantity the product names); required when that stays ambiguous. An add-on
    charging per seat has one instance at most."""

    max_instances_per_subscription: int | None

    self_serviceable: bool
