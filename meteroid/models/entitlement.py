# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .actor import Actor
    from .entitlement_effect import EntitlementEffect
    from .entitlement_id import EntitlementId
    from .entitlement_level import EntitlementLevel
    from .entitlement_value import EntitlementValue
    from .feature_id import FeatureId
    from .feature_policy import FeaturePolicy


@dataclasses.dataclass(kw_only=True)
class Entitlement(BaseModel):
    """One row. `id` is its lineage: an edit revokes the row and writes a successor under the same id."""

    created_at: datetime
    """When the lineage was created."""

    effect: EntitlementEffect

    feature_id: FeatureId

    id: EntitlementId

    level: EntitlementLevel

    updated_at: datetime
    """When this row was written."""

    value: EntitlementValue

    condition: dict[str, list[str]] | None = None

    created_by: Actor | None = None

    level_type_id: str | None = None

    policy_override: FeaturePolicy | None = None

    reason: str | None = None

    resource_id: str | None = None
    """A customer override on one stored resource."""

    revoked_at: datetime | None = None
    """History rows: when an edit replaced the row, or it was deleted."""

    revoked_by: str | None = None

    valid_from: datetime | None = None

    valid_until: datetime | None = None
