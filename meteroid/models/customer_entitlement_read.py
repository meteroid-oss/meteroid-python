# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .entitlement_level import EntitlementLevel
    from .entitlement_value import EntitlementValue
    from .feature_kind import FeatureKind
    from .feature_ref import FeatureRef
    from .included_by import IncludedBy
    from .product_ref import ProductRef
    from .resource_type_ref import ResourceTypeRef


@dataclasses.dataclass(kw_only=True)
class CustomerEntitlementRead(BaseModel):
    """One feature as the customer may use it, read alone."""

    custom_properties: dict[str, t.Any]
    """The feature's values of the tenant's feature properties, by key."""

    feature: FeatureRef

    included_by: IncludedBy

    levels: list[EntitlementLevel]
    """The primary level first."""

    name: str
    """The feature's name."""

    type: FeatureKind

    warnings: list[str]
    """`usage_unavailable`: a level's usage could not be read, its `used` is absent."""

    applies_per: ResourceTypeRef | None = None
    """The resource type the feature applies per; none: the customer."""

    product: ProductRef | None = None
    """The product the feature belongs to; none for a feature of the whole catalog."""

    unit: str | None = None
    """What a number or a limit counts."""

    value: EntitlementValue | None = None
    """The primary level's value, capped by the other levels; absent: not entitled."""
