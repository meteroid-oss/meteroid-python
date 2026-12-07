# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .entitlement import Entitlement
    from .feature_id import FeatureId
    from .feature_status import FeatureStatus
    from .feature_type import FeatureType
    from .product_ref import ProductRef
    from .resource_type_ref import ResourceTypeRef


@dataclasses.dataclass(kw_only=True)
class Feature(BaseModel):
    """What a customer may use: on or off, a value or a limit, checked by its `code` and granted by
    its default rows and those of plans, add-ons, subscriptions and customers."""

    archived: bool
    """`status` is `archived`, as every archivable resource says it."""

    code: str
    """What an application checks; unique among live features, immutable."""

    created_at: datetime

    custom_properties: dict[str, t.Any]
    """Values of the tenant's feature properties, by key."""

    defaults: list[Entitlement]
    """The feature's default rows, before any plan applies: each reaches the customers holding
    its product (`reach: held`) or every customer (`reach: everyone`)."""

    id: FeatureId

    name: str

    status: FeatureStatus

    type: FeatureType

    updated_at: datetime

    applies_per: ResourceTypeRef | None = None
    """The resource type it applies per (each site has its own value); none: the customer as a
    whole. A customer is entitled only where a row gives a value at this level."""

    description: str | None = None

    group: str | None = None
    """Features of one product sharing a group are listed together, as one row."""

    product: ProductRef | None = None
    """The product it belongs to; none: every product's."""

    unit: str | None = None
    """What a number or a limit counts (`projects`, `requests per minute`)."""
