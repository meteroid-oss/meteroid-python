# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .entitlement_effect import EntitlementEffect, EntitlementEffectLiteral
    from .entitlement_value import EntitlementValue, EntitlementValueParam
    from .offer_grant_window_input import (
        OfferGrantWindowInput,
        OfferGrantWindowInputParam,
    )


@dataclasses.dataclass(kw_only=True)
class OfferEntitlementGrantInput(BaseModel):
    """A feature's value for the window, as written."""

    feature: str
    """The feature, by code or id."""

    type: t.Literal["entitlement"] = "entitlement"
    """`entitlement`: names this variant of `OfferGrantInput`."""

    value: EntitlementValue | EntitlementValueParam

    window: OfferGrantWindowInput | OfferGrantWindowInputParam

    effect: EntitlementEffect | EntitlementEffectLiteral | str | None | Unset = UNSET
    """`set`, the only effect a subscription's row takes, when left out."""


class _OfferEntitlementGrantInputParamRequired(t.TypedDict):
    feature: str
    """The feature, by code or id."""

    type: t.Literal["entitlement"]
    """`entitlement`: names this variant of `OfferGrantInput`."""

    value: EntitlementValue | EntitlementValueParam

    window: OfferGrantWindowInput | OfferGrantWindowInputParam


class OfferEntitlementGrantInputParam(
    _OfferEntitlementGrantInputParamRequired, total=False
):
    """The JSON of :class:`OfferEntitlementGrantInput` as a dict, keyed by its JSON names: methods take either."""

    effect: EntitlementEffect | EntitlementEffectLiteral | str | None
    """`set`, the only effect a subscription's row takes, when left out."""
