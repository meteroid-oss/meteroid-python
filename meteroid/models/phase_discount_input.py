# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .catalog_ref_input import CatalogRefInput
    from .discount_value import DiscountValue, DiscountValueParam


@dataclasses.dataclass(kw_only=True)
class PhaseDiscountInput(BaseModel):
    """The `PhaseDiscountInput` object."""

    discount: DiscountValue | DiscountValueParam

    type: t.Literal["discount"] = "discount"
    """`discount`: names this variant of `PhasePromotionInput`."""

    add_ons: list[str | CatalogRefInput] | None = None
    """Only these add-ons' lines, by code or id (or as read); the whole invoice when left out."""

    months: int | None | Unset = UNSET
    """1 to 120, shorter than the phase; the whole phase when left out."""


class _PhaseDiscountInputParamRequired(t.TypedDict):
    discount: DiscountValue | DiscountValueParam

    type: t.Literal["discount"]
    """`discount`: names this variant of `PhasePromotionInput`."""


class PhaseDiscountInputParam(_PhaseDiscountInputParamRequired, total=False):
    """The JSON of :class:`PhaseDiscountInput` as a dict, keyed by its JSON names: methods take either."""

    add_ons: list[str | CatalogRefInput]
    """Only these add-ons' lines, by code or id (or as read); the whole invoice when left out."""

    months: int | None
    """1 to 120, shorter than the phase; the whole phase when left out."""
