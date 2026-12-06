# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .discount_value import DiscountValue, DiscountValueParam
    from .offer_grant_window_input import (
        OfferGrantWindowInput,
        OfferGrantWindowInputParam,
    )


@dataclasses.dataclass(kw_only=True)
class OfferDiscountGrantInput(BaseModel):
    """A discount on each invoice in its window, as written."""

    discount: DiscountValue | DiscountValueParam

    type: t.Literal["discount"] = "discount"
    """`discount`: names this variant of `OfferGrantInput`."""

    window: OfferGrantWindowInput | OfferGrantWindowInputParam

    add_ons: list[str] | None = None
    """Only these add-ons' lines, by code or id; the whole invoice when left out."""


class _OfferDiscountGrantInputParamRequired(t.TypedDict):
    discount: DiscountValue | DiscountValueParam

    type: t.Literal["discount"]
    """`discount`: names this variant of `OfferGrantInput`."""

    window: OfferGrantWindowInput | OfferGrantWindowInputParam


class OfferDiscountGrantInputParam(_OfferDiscountGrantInputParamRequired, total=False):
    """The JSON of :class:`OfferDiscountGrantInput` as a dict, keyed by its JSON names: methods take either."""

    add_ons: list[str]
    """Only these add-ons' lines, by code or id; the whole invoice when left out."""
