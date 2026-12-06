# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .subscription_entitlement import SubscriptionEntitlement


@dataclasses.dataclass(kw_only=True)
class SubscriptionEntitlementList(BaseModel):
    """A subscription's entitlements, one per feature and level: not paged."""

    data: list[SubscriptionEntitlement]
