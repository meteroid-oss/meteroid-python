# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .entitlement_value import EntitlementValue, EntitlementValueParam
    from .level_kind import LevelKind, LevelKindLiteral
    from .policy import Policy, PolicyParam


@dataclasses.dataclass(kw_only=True)
class CreatePlanEntitlement(BaseModel):
    """A row of the plan, on every version: it sets the feature's value (`set`) for each
    subscription to the plan, whichever version it is on."""

    feature: str
    """The feature, by code or id."""

    value: EntitlementValue | EntitlementValueParam

    condition: dict[str, list[str]] | None | Unset = UNSET

    level: LevelKind | LevelKindLiteral | str | None | Unset = UNSET
    """Left out, the feature's level: per resource of its `applies_per`, else the customer. An
    on/off feature takes none."""

    policy: Policy | PolicyParam | None | Unset = UNSET
    """A limit's own policy, in place of the feature's."""

    reason: str | None | Unset = UNSET

    resource_type: str | None | Unset = UNSET
    """With `level: resource_type`: the type, by code or id."""

    valid_from: datetime | None | Unset = UNSET

    valid_until: datetime | None | Unset = UNSET


class _CreatePlanEntitlementParamRequired(t.TypedDict):
    feature: str
    """The feature, by code or id."""

    value: EntitlementValue | EntitlementValueParam


class CreatePlanEntitlementParam(_CreatePlanEntitlementParamRequired, total=False):
    """The JSON of :class:`CreatePlanEntitlement` as a dict, keyed by its JSON names: methods take either."""

    condition: dict[str, list[str]] | None

    level: LevelKind | LevelKindLiteral | str | None
    """Left out, the feature's level: per resource of its `applies_per`, else the customer. An
    on/off feature takes none."""

    policy: Policy | PolicyParam | None
    """A limit's own policy, in place of the feature's."""

    reason: str | None

    resource_type: str | None
    """With `level: resource_type`: the type, by code or id."""

    valid_from: datetime | None

    valid_until: datetime | None
