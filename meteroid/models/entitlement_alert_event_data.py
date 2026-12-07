# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .alert_period import AlertPeriod
    from .customer_ref import CustomerRef
    from .feature_ref import FeatureRef
    from .level_kind import LevelKind
    from .level_resource import LevelResource
    from .subscription_ref import SubscriptionRef


@dataclasses.dataclass(kw_only=True)
class EntitlementAlertEventData(BaseModel):
    """A feature's usage reached a percentage of its limit (`entitlement.usage_threshold_reached`),
    or the limit itself (`entitlement.limit_reached`)."""

    as_of: datetime

    customer: CustomerRef

    exact: bool
    """Always false: usage is aggregated asynchronously."""

    feature: FeatureRef

    limit: Decimal

    period: AlertPeriod

    threshold_percent: Decimal
    """The percent of the limit crossed, `"100"` the limit itself. Rely on it rather than on
    the order of arrival."""

    used: Decimal

    level: LevelKind | None = None
    """Where the threshold was crossed: across the customer, or for one of its resources (`resource`).
    Absent on an alert recorded before resources."""

    metric_code: str | None = None
    """The metric counting the usage; absent for a limit your app counts."""

    resource: LevelResource | None = None
    """With `level: resource_type`: the resource whose limit the usage crossed."""

    subscription: SubscriptionRef | None = None
