# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .entitlement_effect import EntitlementEffect, EntitlementEffectLiteral
    from .entitlement_level import EntitlementLevel, EntitlementLevelLiteral
    from .entitlement_value import EntitlementValue, EntitlementValueParam
    from .feature_id import FeatureId
    from .feature_policy import FeaturePolicy, FeaturePolicyParam


@dataclasses.dataclass(kw_only=True)
class EntitlementSpecRequest(BaseModel):
    """One row to create. `effect` defaults to the source's: Set to for defaults, plans,
    subscriptions and customer overrides, Add (several instances) or Raise to for add-ons."""

    feature_id: FeatureId

    value: EntitlementValue | EntitlementValueParam

    condition: dict[str, list[str]] | None | Unset = UNSET

    effect: EntitlementEffect | EntitlementEffectLiteral | None | Unset = UNSET

    level: EntitlementLevel | EntitlementLevelLiteral | None = None

    level_type_id: str | None | Unset = UNSET

    policy_override: FeaturePolicy | FeaturePolicyParam | None | Unset = UNSET
    """Set to rows only."""

    reason: str | None | Unset = UNSET

    valid_from: datetime | None | Unset = UNSET

    valid_until: datetime | None | Unset = UNSET


class _EntitlementSpecRequestParamRequired(t.TypedDict):
    feature_id: FeatureId

    value: EntitlementValue | EntitlementValueParam


class EntitlementSpecRequestParam(_EntitlementSpecRequestParamRequired, total=False):
    """The JSON of :class:`EntitlementSpecRequest` as a dict, keyed by its JSON names: methods take either."""

    condition: dict[str, list[str]] | None

    effect: EntitlementEffect | EntitlementEffectLiteral | None

    level: EntitlementLevel | EntitlementLevelLiteral

    level_type_id: str | None

    policy_override: FeaturePolicy | FeaturePolicyParam | None
    """Set to rows only."""

    reason: str | None

    valid_from: datetime | None

    valid_until: datetime | None
