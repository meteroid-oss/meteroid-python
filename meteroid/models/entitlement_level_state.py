# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .entitlement_check_reason import EntitlementCheckReason
    from .entitlement_value import EntitlementValue
    from .level_explain import LevelExplain


@dataclasses.dataclass(kw_only=True)
class EntitlementLevelState(BaseModel):
    """A feature at one level of the path: the customer, or the resource the request names."""

    allowed: bool

    in_overage: bool
    """Past the limit of a level that allows and bills."""

    near_limit: bool

    path: str
    """`""` for the customer, else `<type code>=<key value>`."""

    deciding_subscription_id: str | None = None

    explain: LevelExplain | None = None

    level: str | None = None
    """The level's resource type code, e.g. `site`; absent for the customer level."""

    limit: Decimal | None = None

    reason: EntitlementCheckReason | None = None

    remaining: Decimal | None = None
    """A limit counted from a credit balance: the balance, never below 0."""

    reset_at: datetime | None = None

    used: Decimal | None = None

    value: EntitlementValue | None = None
