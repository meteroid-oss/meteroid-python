# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .add_on_ref import AddOnRef, AddOnRefParam
    from .discount_value import DiscountValue, DiscountValueParam


@dataclasses.dataclass(kw_only=True)
class PhaseDiscount(BaseModel):
    """The `PhaseDiscount` object."""

    add_ons: list[AddOnRef]
    """Only these add-ons' lines; the whole invoice when empty."""

    discount: DiscountValue

    type: t.Literal["discount"] = "discount"
    """`discount`: names this variant of `PhasePromotion`."""

    months: int | None = None
    """Absent: the whole phase."""


class _PhaseDiscountParamRequired(t.TypedDict):
    add_ons: t.Sequence[AddOnRef | AddOnRefParam]
    """Only these add-ons' lines; the whole invoice when empty."""

    discount: DiscountValue | DiscountValueParam

    type: t.Literal["discount"]
    """`discount`: names this variant of `PhasePromotion`."""


class PhaseDiscountParam(_PhaseDiscountParamRequired, total=False):
    """The JSON of :class:`PhaseDiscount` as a dict, keyed by its JSON names: methods take either."""

    months: int
    """Absent: the whole phase."""
