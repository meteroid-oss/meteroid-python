# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .product_ref import ProductRef


@dataclasses.dataclass(kw_only=True)
class RequestedProduct(BaseModel):
    """A product asked for, or a trial of it."""

    id: str

    product: ProductRef

    type: t.Literal["product"] = "product"
    """`product`: names this variant of `FeatureRequestItem`."""

    trial_days: int | None = None
