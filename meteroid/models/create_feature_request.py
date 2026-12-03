# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .entitlement_value import EntitlementValue, EntitlementValueParam
    from .feature_kind import FeatureKind, FeatureKindLiteral
    from .feature_limit_spec import FeatureLimitSpec, FeatureLimitSpecParam
    from .feature_policy import FeaturePolicy, FeaturePolicyParam
    from .feature_type import FeatureType, FeatureTypeParam
    from .feature_value_spec import FeatureValueSpec, FeatureValueSpecParam
    from .product_id import ProductId


@dataclasses.dataclass(kw_only=True)
class CreateFeatureRequest(BaseModel):
    """The `CreateFeatureRequest` object."""

    code: str
    """Unique key used to reference this feature in your code. Cannot be changed after creation."""

    name: str

    description: str | None | Unset = UNSET

    entitlement: EntitlementValue | EntitlementValueParam | None | Unset = UNSET
    """Feature-level (default) entitlement, applied to all subscriptions as the lowest-priority."""

    feature_type: FeatureType | FeatureTypeParam | None | Unset = UNSET
    """Deprecated: send `kind`. `METERED` is a `LIMIT` counted from events, a `CONFIG` boolean is
    `BOOLEAN`, any other `CONFIG` a `VALUE` (`MAP` is `JSON`). With `kind`, both must agree."""

    kind: FeatureKind | FeatureKindLiteral | None | Unset = UNSET
    """Fixed at creation. Required, unless the deprecated `feature_type` is sent."""

    level: str | None | Unset = UNSET
    """The resource type the feature applies per (`rty_…`). Omit for the customer."""

    limit: FeatureLimitSpec | FeatureLimitSpecParam | None | Unset = UNSET
    """`LIMIT` only."""

    policy: FeaturePolicy | FeaturePolicyParam | None | Unset = UNSET
    """Limits only."""

    product_id: ProductId | None | Unset = UNSET
    """Product this feature belongs to. Omit for a tenant-global feature."""

    unit: str | None | Unset = UNSET

    value: FeatureValueSpec | FeatureValueSpecParam | None | Unset = UNSET
    """`VALUE` only."""


class _CreateFeatureRequestParamRequired(t.TypedDict):
    code: str
    """Unique key used to reference this feature in your code. Cannot be changed after creation."""

    name: str


class CreateFeatureRequestParam(_CreateFeatureRequestParamRequired, total=False):
    """The JSON of :class:`CreateFeatureRequest` as a dict, keyed by its JSON names: methods take either."""

    description: str | None

    entitlement: EntitlementValue | EntitlementValueParam | None
    """Feature-level (default) entitlement, applied to all subscriptions as the lowest-priority."""

    feature_type: FeatureType | FeatureTypeParam | None
    """Deprecated: send `kind`. `METERED` is a `LIMIT` counted from events, a `CONFIG` boolean is
    `BOOLEAN`, any other `CONFIG` a `VALUE` (`MAP` is `JSON`). With `kind`, both must agree."""

    kind: FeatureKind | FeatureKindLiteral | None
    """Fixed at creation. Required, unless the deprecated `feature_type` is sent."""

    level: str | None
    """The resource type the feature applies per (`rty_…`). Omit for the customer."""

    limit: FeatureLimitSpec | FeatureLimitSpecParam | None
    """`LIMIT` only."""

    policy: FeaturePolicy | FeaturePolicyParam | None
    """Limits only."""

    product_id: ProductId | None
    """Product this feature belongs to. Omit for a tenant-global feature."""

    unit: str | None

    value: FeatureValueSpec | FeatureValueSpecParam | None
    """`VALUE` only."""
