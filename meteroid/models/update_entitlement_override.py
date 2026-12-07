# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .entitlement_effect import EntitlementEffect, EntitlementEffectLiteral
    from .entitlement_value import EntitlementValue, EntitlementValueParam
    from .policy import Policy, PolicyParam


@dataclasses.dataclass(kw_only=True)
class UpdateEntitlementOverride(BaseModel):
    """A merge patch of an override: a field left out is unchanged, `null` clears it (except
    `value` and `effect`, which cannot be cleared). The feature, the level and the resource are
    fixed: revoke the row and create another to change them."""

    condition: dict[str, list[str]] | None | Unset = UNSET

    effect: EntitlementEffect | EntitlementEffectLiteral | str | None | Unset = UNSET

    policy: Policy | PolicyParam | None | Unset = UNSET

    reason: str | None | Unset = UNSET

    valid_from: datetime | None | Unset = UNSET

    valid_until: datetime | None | Unset = UNSET

    value: EntitlementValue | EntitlementValueParam | None | Unset = UNSET


class UpdateEntitlementOverrideParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdateEntitlementOverride` as a dict, keyed by its JSON names: methods take either."""

    condition: dict[str, list[str]] | None

    effect: EntitlementEffect | EntitlementEffectLiteral | str | None

    policy: Policy | PolicyParam | None

    reason: str | None

    valid_from: datetime | None

    valid_until: datetime | None

    value: EntitlementValue | EntitlementValueParam | None
