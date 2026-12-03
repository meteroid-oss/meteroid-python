# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .event_id import EventId
    from .event_type import EventType
    from .product_family_id import ProductFamilyId
    from .product_fee_type_enum import ProductFeeTypeEnum
    from .product_id import ProductId


@dataclasses.dataclass(kw_only=True)
class ProductEvent(BaseModel):
    """The `ProductEvent` object."""

    created_at: datetime

    name: str

    product_family_id: ProductFamilyId

    product_id: ProductId

    id: EventId

    timestamp: datetime

    type: EventType

    description: str | None = None

    fee_type: ProductFeeTypeEnum | None = None
    """As REST v1 shows the product: its charges' fee type when they bill it one way, else the
    one it kept; unset otherwise."""
