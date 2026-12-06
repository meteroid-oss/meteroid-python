# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .entitlement_value import EntitlementValue
    from .feature_kind import FeatureKind
    from .feature_ref import FeatureRef
    from .level_kind import LevelKind
    from .level_resource import LevelResource
    from .origin import Origin
    from .own_grant import OwnGrant
    from .policy import Policy
    from .product_ref import ProductRef
    from .resource_type_ref import ResourceTypeRef
    from .subscription_ref import SubscriptionRef
    from .usage_window import UsageWindow


@dataclasses.dataclass(kw_only=True)
class SubscriptionEntitlement(BaseModel):
    """A feature the subscription includes, at the level it includes it."""

    feature: FeatureRef

    level: LevelKind

    name: str
    """The feature's name."""

    type: FeatureKind

    applies_per: ResourceTypeRef | None = None
    """The resource type the feature applies per; none: the customer."""

    deciding_subscription: SubscriptionRef | None = None

    origin: Origin | None = None

    own_grant: OwnGrant | None = None

    policy: Policy | None = None

    product: ProductRef | None = None
    """The product the feature belongs to; none for a feature of the whole catalog."""

    remaining: Decimal | None = None
    """A limit counted from credits that is `on`: the credit in its unit the deciding
    subscription can spend, never below 0."""

    resource: LevelResource | None = None
    """With `level: resource_type`: the resource the subscription is for."""

    resource_type: ResourceTypeRef | None = None
    """With `level: resource_type`."""

    unit: str | None = None
    """What a number or a limit counts."""

    used: Decimal | None = None
    """A limit's usage at the level: the count your app reported, or the metric's events over
    `window`; absent when it could not be read."""

    value: EntitlementValue | None = None
    """The deciding subscription's value at the level."""

    window: UsageWindow | None = None
