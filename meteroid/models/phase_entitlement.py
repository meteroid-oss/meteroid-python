# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .entitlement_effect import EntitlementEffect, EntitlementEffectLiteral
    from .entitlement_value import EntitlementValue, EntitlementValueParam
    from .feature_ref import FeatureRef, FeatureRefParam


@dataclasses.dataclass(kw_only=True)
class PhaseEntitlement(BaseModel):
    """The `PhaseEntitlement` object."""

    effect: EntitlementEffect

    feature: FeatureRef

    type: t.Literal["entitlement"] = "entitlement"
    """`entitlement`: names this variant of `PhasePromotion`."""

    value: EntitlementValue

    months: int | None = None


class _PhaseEntitlementParamRequired(t.TypedDict):
    effect: EntitlementEffect | EntitlementEffectLiteral | str

    feature: FeatureRef | FeatureRefParam

    type: t.Literal["entitlement"]
    """`entitlement`: names this variant of `PhasePromotion`."""

    value: EntitlementValue | EntitlementValueParam


class PhaseEntitlementParam(_PhaseEntitlementParamRequired, total=False):
    """The JSON of :class:`PhaseEntitlement` as a dict, keyed by its JSON names: methods take either."""

    months: int
