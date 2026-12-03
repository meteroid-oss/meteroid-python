# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .discard_reason import DiscardReason
    from .entitlement_effect import EntitlementEffect
    from .entitlement_id import EntitlementId
    from .entitlement_tier import EntitlementTier
    from .entitlement_value import EntitlementValue


@dataclasses.dataclass(kw_only=True)
class EntitlementContribution(BaseModel):
    """One row's part in a level's value."""

    effect: EntitlementEffect

    entitlement_id: EntitlementId

    policy_override: bool

    quantity: int

    source: str
    """The entity holding the row, as `<type>:<id>`."""

    tier: EntitlementTier

    value: EntitlementValue

    condition: dict[str, list[str]] | None = None

    discarded: DiscardReason | None = None

    running: EntitlementValue | None = None
    """The value after this row; absent when it was discarded."""

    source_name: str | None = None

    units: int | None = None
    """A limit counted per unit of a managed quantity: the units held, which multiply `value`."""
