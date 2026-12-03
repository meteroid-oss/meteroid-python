# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .entitlement_value import EntitlementValue


@dataclasses.dataclass(kw_only=True)
class DecidingCandidate(BaseModel):
    """A subscription including the feature at the level, with the value its rows give there."""

    subscription_id: str

    resource_path: str | None = None
    """Absent for the whole customer."""

    value: EntitlementValue | None = None
