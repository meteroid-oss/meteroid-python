# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_ref import CustomerRef
    from .entitlement_id import EntitlementId
    from .feature_ref import FeatureRef


@dataclasses.dataclass(kw_only=True)
class OverrideEndingEventData(BaseModel):
    """A customer or resource override with an end ends within a week
    (`entitlement.override_ending_soon`) or has ended (`entitlement.override_ended`), once per end."""

    customer: CustomerRef

    effect: str

    entitlement_override: EntitlementId
    """The override, as `/customers/{id}/entitlement-overrides/{id}` names it across its edits."""

    feature: FeatureRef

    valid_until: datetime

    value: dict[str, t.Any]

    reason: str | None = None

    resource: str | None = None
    """The stored resource it overrides; absent for the whole customer."""
