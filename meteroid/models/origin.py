# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .entitlement_effect import EntitlementEffect
    from .entitlement_id import EntitlementId
    from .entitlement_owner import EntitlementOwner


@dataclasses.dataclass(kw_only=True)
class Origin(BaseModel):
    """The row the value comes from."""

    effect: EntitlementEffect

    entitlement: EntitlementId

    owner: EntitlementOwner
