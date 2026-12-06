# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .entitlement import Entitlement
    from .product_family_ref import ProductFamilyRef
    from .product_id import ProductId


@dataclasses.dataclass(kw_only=True)
class Product(BaseModel):
    """What is sold. A product has no price of its own: each charge naming it says how it bills."""

    archived: bool
    """Off the catalog for new charges; the charges billing it keep billing it."""

    code: str
    """Unique per tenant, immutable; paths and charges take it in place of the id."""

    created_at: datetime
    """When the product was created."""

    entitlements: list[Entitlement]
    """The default rows of its features, canonical."""

    family: ProductFamilyRef
    """The product family it is in."""

    id: ProductId
    """The product's id, `prd_…`."""

    name: str
    """What it is called: a charge billing it takes this name unless it has its own."""

    color: str | None = None
    """A color token the dashboard shows it in."""

    description: str | None = None
    """What the product is, in the tenant's words."""

    icon: str | None = None
    """A lucide icon name the dashboard shows it with."""
