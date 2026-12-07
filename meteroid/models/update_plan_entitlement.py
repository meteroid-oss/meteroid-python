# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .entitlement_value import EntitlementValue, EntitlementValueParam
    from .policy import Policy, PolicyParam


@dataclasses.dataclass(kw_only=True)
class UpdatePlanEntitlement(BaseModel):
    """A merge patch of a plan's row: a field left out is unchanged, `null` clears it (except
    `value`, which cannot be cleared). The feature and the level are fixed: revoke the row and
    create another to change them."""

    condition: dict[str, list[str]] | None | Unset = UNSET

    policy: Policy | PolicyParam | None | Unset = UNSET

    reason: str | None | Unset = UNSET

    valid_from: datetime | None | Unset = UNSET

    valid_until: datetime | None | Unset = UNSET

    value: EntitlementValue | EntitlementValueParam | None | Unset = UNSET


class UpdatePlanEntitlementParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdatePlanEntitlement` as a dict, keyed by its JSON names: methods take either."""

    condition: dict[str, list[str]] | None

    policy: Policy | PolicyParam | None

    reason: str | None

    valid_from: datetime | None

    valid_until: datetime | None

    value: EntitlementValue | EntitlementValueParam | None
