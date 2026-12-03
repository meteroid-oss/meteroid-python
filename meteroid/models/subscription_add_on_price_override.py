# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .price_entry import PriceEntry, PriceEntryParam


@dataclasses.dataclass(kw_only=True)
class SubscriptionAddOnPriceOverride(BaseModel):
    """The `SubscriptionAddOnPriceOverride` object."""

    price_entry: PriceEntry | PriceEntryParam

    type: t.Literal["PRICE_OVERRIDE"] = "PRICE_OVERRIDE"

    name: str | None | Unset = UNSET


class _SubscriptionAddOnPriceOverrideParamRequired(t.TypedDict):
    price_entry: PriceEntry | PriceEntryParam

    type: t.Literal["PRICE_OVERRIDE"]


class SubscriptionAddOnPriceOverrideParam(
    _SubscriptionAddOnPriceOverrideParamRequired, total=False
):
    """The JSON of :class:`SubscriptionAddOnPriceOverride` as a dict, keyed by its JSON names: methods take either."""

    name: str | None
