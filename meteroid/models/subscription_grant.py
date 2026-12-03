# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .entitlement_value import EntitlementValue


@dataclasses.dataclass(kw_only=True)
class SubscriptionGrant(BaseModel):
    """What a subscription's own rows grant on a level another subscription decides: "grants 1k;
    Pro on the customer decides 10k"."""

    deciding_subscription_id: str

    deciding_plan_name: str | None = None

    deciding_resource_path: str | None = None
    """The deciding subscription's resource (`site=s1`); absent for the customer's own."""

    value: EntitlementValue | None = None
    """Absent when the subscription includes the feature through its product alone."""
