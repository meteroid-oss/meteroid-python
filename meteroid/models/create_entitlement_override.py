# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .entitlement_effect import EntitlementEffect, EntitlementEffectLiteral
    from .entitlement_value import EntitlementValue, EntitlementValueParam
    from .level_kind import LevelKind, LevelKindLiteral
    from .policy import Policy, PolicyParam
    from .resource_name import ResourceName, ResourceNameParam


@dataclasses.dataclass(kw_only=True)
class CreateEntitlementOverride(BaseModel):
    """A customer's override: a row on the customer, or with `resource` for one of its stored
    resources only. `effect` is `raise_to` by default, so a plan granting more still wins."""

    feature: str
    """The feature, by code or id."""

    value: EntitlementValue | EntitlementValueParam

    condition: dict[str, list[str]] | None | Unset = UNSET

    effect: EntitlementEffect | EntitlementEffectLiteral | str | None | Unset = UNSET
    """`raise_to` (the default), `set` or `cap_at`. A text, json or unordered select value
    takes `set` only."""

    level: LevelKind | LevelKindLiteral | str | None | Unset = UNSET
    """Left out, the feature's level: per resource of its `applies_per`, else the customer. An
    on/off feature takes none: the override applies to each resource."""

    policy: Policy | PolicyParam | None | Unset = UNSET
    """A limit's `set` override only: its own policy, in place of the feature's."""

    reason: str | None | Unset = UNSET

    resource: ResourceName | ResourceNameParam | None | Unset = UNSET
    """A stored resource of the customer, `{"id": …}` or `{"type": …, "key": …}`: the override
    applies to it alone."""

    resource_type: str | None | Unset = UNSET
    """With `level: resource_type`: the type, by code or id."""

    valid_from: datetime | None | Unset = UNSET

    valid_until: datetime | None | Unset = UNSET


class _CreateEntitlementOverrideParamRequired(t.TypedDict):
    feature: str
    """The feature, by code or id."""

    value: EntitlementValue | EntitlementValueParam


class CreateEntitlementOverrideParam(
    _CreateEntitlementOverrideParamRequired, total=False
):
    """The JSON of :class:`CreateEntitlementOverride` as a dict, keyed by its JSON names: methods take either."""

    condition: dict[str, list[str]] | None

    effect: EntitlementEffect | EntitlementEffectLiteral | str | None
    """`raise_to` (the default), `set` or `cap_at`. A text, json or unordered select value
    takes `set` only."""

    level: LevelKind | LevelKindLiteral | str | None
    """Left out, the feature's level: per resource of its `applies_per`, else the customer. An
    on/off feature takes none: the override applies to each resource."""

    policy: Policy | PolicyParam | None
    """A limit's `set` override only: its own policy, in place of the feature's."""

    reason: str | None

    resource: ResourceName | ResourceNameParam | None
    """A stored resource of the customer, `{"id": …}` or `{"type": …, "key": …}`: the override
    applies to it alone."""

    resource_type: str | None
    """With `level: resource_type`: the type, by code or id."""

    valid_from: datetime | None

    valid_until: datetime | None
