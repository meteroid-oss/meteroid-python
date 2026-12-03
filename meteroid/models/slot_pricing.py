# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class SlotPricing(BaseModel):
    """The `SlotPricing` object."""

    type: t.Literal["SLOT"] = "SLOT"

    unit_rate: Decimal

    max_slots: int | None | Unset = UNSET

    min_slots: int | None | Unset = UNSET


class _SlotPricingParamRequired(t.TypedDict):
    type: t.Literal["SLOT"]

    unit_rate: Decimal


class SlotPricingParam(_SlotPricingParamRequired, total=False):
    """The JSON of :class:`SlotPricing` as a dict, keyed by its JSON names: methods take either."""

    max_slots: int | None

    min_slots: int | None
