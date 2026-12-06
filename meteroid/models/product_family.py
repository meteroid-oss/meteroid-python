# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .product_family_id import ProductFamilyId


@dataclasses.dataclass(kw_only=True)
class ProductFamily(BaseModel):
    """A product line the catalog is sorted in, with its pricing page. Products, plans and metrics
    are each in one family."""

    archived: bool
    """Takes no new product, plan or metric; what is in it keeps selling."""

    code: str
    """Unique per tenant, immutable; paths take it in place of the id."""

    created_at: datetime
    """When the family was created."""

    id: ProductFamilyId
    """The family's id."""

    name: str
    """1 to 255 characters."""
