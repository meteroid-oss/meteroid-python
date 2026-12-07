# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_ref import CustomerRef
    from .feature_request_item import FeatureRequestItem
    from .feature_request_source import FeatureRequestSource
    from .feature_request_status import FeatureRequestStatus
    from .resource_ref import ResourceRef
    from .subscription_ref import SubscriptionRef


@dataclasses.dataclass(kw_only=True)
class FeatureRequest(BaseModel):
    """The `FeatureRequest` object."""

    created_at: datetime

    customer: CustomerRef

    id: str

    items: list[FeatureRequestItem]

    message: str

    source: FeatureRequestSource

    status: FeatureRequestStatus

    customer_message: str | None = None
    """What the customer was emailed on resolving it, if anything."""

    customer_notified_at: datetime | None = None

    requested_by: str | None = None
    """Who asked, as the requester wrote it (an email or a name)."""

    resolution_note: str | None = None
    """The operator's internal note on resolving it."""

    resolved_at: datetime | None = None

    resource: ResourceRef | None = None

    subscription: SubscriptionRef | None = None
