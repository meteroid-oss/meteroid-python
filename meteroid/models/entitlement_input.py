# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .change_actor import ChangeActor, ChangeActorParam
    from .default_reach import DefaultReach, DefaultReachLiteral
    from .entitlement_effect import EntitlementEffect, EntitlementEffectLiteral
    from .entitlement_id import EntitlementId
    from .entitlement_owner import EntitlementOwner, EntitlementOwnerParam
    from .entitlement_value import EntitlementValue, EntitlementValueParam
    from .granted_credits import GrantedCredits, GrantedCreditsParam
    from .level_kind import LevelKind, LevelKindLiteral
    from .policy import Policy, PolicyParam


@dataclasses.dataclass(kw_only=True)
class EntitlementInput(BaseModel):
    """A row written on its owner. A row read back can be sent as is: its read-only fields are
    ignored."""

    feature: str
    """The feature, by code or id."""

    value: EntitlementValue | EntitlementValueParam
    """What the row gives the feature."""

    condition: dict[str, list[str]] | None | Unset = UNSET
    """`{"<type>.<attribute>": [values]}`: the row applies only where each attribute holds one
    of its values."""

    created_at: datetime | None | Unset = UNSET
    """Read-only: ignored."""

    created_by: ChangeActor | ChangeActorParam | None | Unset = UNSET
    """Read-only: ignored."""

    credits: GrantedCredits | GrantedCreditsParam | None | Unset = UNSET
    """Read-only: ignored. Credits are set on the credit charges."""

    effect: EntitlementEffect | EntitlementEffectLiteral | str | None | Unset = UNSET
    """Left out, the owner's usual one: `set` on a feature's defaults, a plan version and a
    subscription; `add` on an add-on bought in several instances, `raise_to` on another
    add-on and on a customer override."""

    id: EntitlementId | None | Unset = UNSET
    """Read-only: ignored."""

    level: LevelKind | LevelKindLiteral | str | None | Unset = UNSET
    """Left out, the feature's level: per resource of its `applies_per` type, else the customer.
    Set it for a value at another level, e.g. a cap across all sites on a feature per site;
    an on/off feature takes none."""

    owner: EntitlementOwner | EntitlementOwnerParam | None | Unset = UNSET
    """Read-only: ignored."""

    policy: Policy | PolicyParam | None | Unset = UNSET
    """A limit's `set` row only."""

    reach: DefaultReach | DefaultReachLiteral | str | None | Unset = UNSET
    """A feature's default row only: who it reaches. Left out, `held`."""

    reason: str | None | Unset = UNSET
    """Why the row is written, kept with it; 4,096 characters at most."""

    resource_type: str | None | Unset = UNSET
    """With `level: resource_type`: the type, by code or id."""

    revoked_at: datetime | None | Unset = UNSET
    """Read-only: ignored."""

    revoked_by: str | None | Unset = UNSET
    """Read-only: ignored."""

    updated_at: datetime | None | Unset = UNSET
    """Read-only: ignored."""

    valid_from: datetime | None | Unset = UNSET
    """When the row starts applying; from its creation when left out."""

    valid_until: datetime | None | Unset = UNSET
    """When the row stops applying; it does not end when left out."""


class _EntitlementInputParamRequired(t.TypedDict):
    feature: str
    """The feature, by code or id."""

    value: EntitlementValue | EntitlementValueParam
    """What the row gives the feature."""


class EntitlementInputParam(_EntitlementInputParamRequired, total=False):
    """The JSON of :class:`EntitlementInput` as a dict, keyed by its JSON names: methods take either."""

    condition: dict[str, list[str]] | None
    """`{"<type>.<attribute>": [values]}`: the row applies only where each attribute holds one
    of its values."""

    effect: EntitlementEffect | EntitlementEffectLiteral | str | None
    """Left out, the owner's usual one: `set` on a feature's defaults, a plan version and a
    subscription; `add` on an add-on bought in several instances, `raise_to` on another
    add-on and on a customer override."""

    level: LevelKind | LevelKindLiteral | str | None
    """Left out, the feature's level: per resource of its `applies_per` type, else the customer.
    Set it for a value at another level, e.g. a cap across all sites on a feature per site;
    an on/off feature takes none."""

    policy: Policy | PolicyParam | None
    """A limit's `set` row only."""

    reach: DefaultReach | DefaultReachLiteral | str | None
    """A feature's default row only: who it reaches. Left out, `held`."""

    reason: str | None
    """Why the row is written, kept with it; 4,096 characters at most."""

    resource_type: str | None
    """With `level: resource_type`: the type, by code or id."""

    valid_from: datetime | None
    """When the row starts applying; from its creation when left out."""

    valid_until: datetime | None
    """When the row stops applying; it does not end when left out."""
