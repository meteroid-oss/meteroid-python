# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .entitlement import Entitlement
    from .entitlement_product_ref import EntitlementProductRef
    from .feature_id import FeatureId
    from .feature_kind import FeatureKind
    from .feature_limit_spec import FeatureLimitSpec
    from .feature_policy import FeaturePolicy
    from .feature_status import FeatureStatus
    from .feature_type import FeatureType
    from .feature_value_spec import FeatureValueSpec


@dataclasses.dataclass(kw_only=True)
class Feature(BaseModel):
    """The `Feature` object."""

    code: str
    """Unique key used to reference this feature in your code. Cannot be changed after creation."""

    created_at: datetime

    defaults: list[Entitlement]
    """The feature's default rows, the lowest tier."""

    id: FeatureId

    kind: FeatureKind

    name: str

    status: FeatureStatus

    description: str | None = None

    entitlement: Entitlement | None = None
    """Deprecated: the first of `defaults`."""

    feature_type: FeatureType | None = None
    """Deprecated: read `kind`; absent for a limit counted by your app or from a credit balance.
    Removed once every client reads `kind`."""

    level: str | None = None
    """The resource type the feature applies per; absent: the customer."""

    limit: FeatureLimitSpec | None = None

    policy: FeaturePolicy | None = None

    product: EntitlementProductRef | None = None
    """Product this feature belongs to."""

    unit: str | None = None

    value: FeatureValueSpec | None = None
