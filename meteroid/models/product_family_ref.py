# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .product_family_id import ProductFamilyId


@dataclasses.dataclass(kw_only=True)
class ProductFamilyRef(BaseModel):
    """A product family named by another resource."""

    code: str
    """Its code; its id when the code cannot be read."""

    id: ProductFamilyId
    """Its id."""
