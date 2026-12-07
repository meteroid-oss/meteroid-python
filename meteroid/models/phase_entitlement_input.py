# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .catalog_ref_input import CatalogRefInput, CatalogRefInputParam
    from .entitlement_effect import EntitlementEffect, EntitlementEffectLiteral
    from .entitlement_value import EntitlementValue, EntitlementValueParam


@dataclasses.dataclass(kw_only=True)
class PhaseEntitlementInput(BaseModel):
    """The `PhaseEntitlementInput` object."""

    feature: str | CatalogRefInput | CatalogRefInputParam
    """The feature, by code or id (or as read)."""

    type: t.Literal["entitlement"] = "entitlement"
    """`entitlement`: names this variant of `PhasePromotionInput`."""

    value: EntitlementValue | EntitlementValueParam

    effect: EntitlementEffect | EntitlementEffectLiteral | str | None | Unset = UNSET
    """`set` when left out."""

    months: int | None | Unset = UNSET
    """1 to 120, shorter than the phase; the whole phase when left out."""


class _PhaseEntitlementInputParamRequired(t.TypedDict):
    feature: str | CatalogRefInput | CatalogRefInputParam
    """The feature, by code or id (or as read)."""

    type: t.Literal["entitlement"]
    """`entitlement`: names this variant of `PhasePromotionInput`."""

    value: EntitlementValue | EntitlementValueParam


class PhaseEntitlementInputParam(_PhaseEntitlementInputParamRequired, total=False):
    """The JSON of :class:`PhaseEntitlementInput` as a dict, keyed by its JSON names: methods take either."""

    effect: EntitlementEffect | EntitlementEffectLiteral | str | None
    """`set` when left out."""

    months: int | None
    """1 to 120, shorter than the phase; the whole phase when left out."""
