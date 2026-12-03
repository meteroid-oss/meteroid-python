# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .effective_entitlement_value import EffectiveEntitlementValue
    from .feature_ref import FeatureRef
    from .feature_scope import FeatureScope
    from .snapshot_level import SnapshotLevel


@dataclasses.dataclass(kw_only=True)
class SnapshotEntitlement(BaseModel):
    """`feature` and `value` keep the shape of the earlier list; `scope` and `levels` add each level."""

    feature: FeatureRef

    levels: list[SnapshotLevel]

    scope: FeatureScope

    value: EffectiveEntitlementValue
    """The feature's own level's value capped by the others, with its usage: always present."""
