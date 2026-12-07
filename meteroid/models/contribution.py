# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .discard_reason import DiscardReason
    from .entitlement_effect import EntitlementEffect
    from .entitlement_id import EntitlementId
    from .entitlement_owner import EntitlementOwner
    from .entitlement_tier import EntitlementTier
    from .entitlement_value import EntitlementValue


@dataclasses.dataclass(kw_only=True)
class Contribution(BaseModel):
    """A row's part in a level's value."""

    effect: EntitlementEffect

    entitlement: EntitlementId

    owner: EntitlementOwner

    policy_override: bool
    """The row gives its limit a policy of its own."""

    quantity: int
    """An add-on's instances bought; 1 for other rows."""

    tier: EntitlementTier

    value: EntitlementValue

    condition: dict[str, list[str]] | None = None

    discarded: DiscardReason | None = None

    running: EntitlementValue | None = None
    """The value once this row applied; absent when it changed nothing (`discarded`)."""

    units: int | None = None
    """A limit per unit of a managed quantity: the units the deciding subscription holds, which
    multiply `value` (`running` is the product)."""
