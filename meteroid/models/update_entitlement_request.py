# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .entitlement_effect import EntitlementEffect, EntitlementEffectLiteral
    from .entitlement_value import EntitlementValue, EntitlementValueParam
    from .feature_policy import FeaturePolicy, FeaturePolicyParam


@dataclasses.dataclass(kw_only=True)
class UpdateEntitlementRequest(BaseModel):
    """An omitted field keeps its stored value; `null` clears it. Owner, feature, level and resource
    stay: delete the row and create another to change them."""

    condition: dict[str, list[str]] | None | Unset = UNSET

    effect: EntitlementEffect | EntitlementEffectLiteral | None | Unset = UNSET

    policy_override: FeaturePolicy | FeaturePolicyParam | None | Unset = UNSET

    reason: str | None | Unset = UNSET

    valid_from: datetime | None | Unset = UNSET

    valid_until: datetime | None | Unset = UNSET

    value: EntitlementValue | EntitlementValueParam | None | Unset = UNSET
    """Must match the feature's kind."""


class UpdateEntitlementRequestParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdateEntitlementRequest` as a dict, keyed by its JSON names: methods take either."""

    condition: dict[str, list[str]] | None

    effect: EntitlementEffect | EntitlementEffectLiteral | None

    policy_override: FeaturePolicy | FeaturePolicyParam | None

    reason: str | None

    valid_from: datetime | None

    valid_until: datetime | None

    value: EntitlementValue | EntitlementValueParam | None
    """Must match the feature's kind."""
