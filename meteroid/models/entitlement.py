# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .change_actor import ChangeActor
    from .default_reach import DefaultReach
    from .entitlement_effect import EntitlementEffect
    from .entitlement_id import EntitlementId
    from .entitlement_owner import EntitlementOwner
    from .entitlement_value import EntitlementValue
    from .granted_credits import GrantedCredits
    from .level_kind import LevelKind
    from .policy import Policy
    from .resource_ref import ResourceRef


@dataclasses.dataclass(kw_only=True)
class Entitlement(BaseModel):
    """A value given to a feature by its owner (a plan version, an add-on, a subscription, a
    customer override or the feature's defaults). Editing a row keeps its id: the edit becomes a
    new version, and `GET /entitlements/{id}/history` lists them all."""

    created_at: datetime
    """When the row was first written."""

    effect: EntitlementEffect
    """How the value combines with the rows before it."""

    feature: str
    """The feature, by code."""

    id: EntitlementId
    """The row's id, kept by its edits."""

    level: LevelKind
    """Where the value applies. A row written without `level` reads at its feature's level
    (`applies_per`)."""

    owner: EntitlementOwner
    """What the row belongs to."""

    updated_at: datetime
    """When this version was written."""

    value: EntitlementValue
    """What the row gives the feature."""

    condition: dict[str, list[str]] | None = None
    """`{"<type>.<attribute>": [values]}`: the row applies only where each attribute holds one
    of its values."""

    created_by: ChangeActor | None = None
    """Who wrote this version; absent when it was not recorded."""

    credits: GrantedCredits | None = None
    """A limit counted from credits, in a plan version's or an add-on's list: the credits its
    credit charges grant of the unit."""

    policy: Policy | None = None
    """A `set` row's own policy for its limit, in place of the feature's."""

    reach: DefaultReach | None = None
    """A feature's default row: who it reaches."""

    reason: str | None = None
    """Why the row was written, as its writer said."""

    resource: ResourceRef | None = None
    """A customer's override for one of its stored resources only."""

    resource_type: str | None = None
    """With `level: resource_type`: the type's code."""

    revoked_at: datetime | None = None
    """When this version stopped applying: replaced by an edit, or revoked."""

    revoked_by: str | None = None
    """Who revoked it, when it was revoked rather than edited."""

    valid_from: datetime | None = None
    """When the row starts applying; absent: from its creation."""

    valid_until: datetime | None = None
    """When the row stops applying; absent: it does not end."""
