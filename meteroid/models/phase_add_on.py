# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .price_id import PriceId
    from .price_model import PriceModel, PriceModelParam


@dataclasses.dataclass(kw_only=True)
class PhaseAddOn(BaseModel):
    """An add-on over a phase: added at its catalog price, at one amount (`price`), a price of any
    model (`model`), another catalog price of its product (`price_id`) or `free`, or `removed`.
    One the phase adds and the next leaves out ends there."""

    add_on: str
    """By its id or its code; responses name it by code."""

    free: bool | None = None

    model: PriceModel | None = None
    """A price of any model, in the subscription's currency and major units: the add-on keeps
    how it bills its product."""

    name: str | None = None
    """Read only."""

    price: Decimal | None = None
    """One amount, in the subscription's currency."""

    price_id: PriceId | None = None
    """A catalog price of the add-on's product, in the subscription's currency."""

    quantity: int | None = None
    """Instances held, 1 to 2147483647; 1 when left out."""

    removed: bool | None = None


class _PhaseAddOnParamRequired(t.TypedDict):
    add_on: str
    """By its id or its code; responses name it by code."""


class PhaseAddOnParam(_PhaseAddOnParamRequired, total=False):
    """The JSON of :class:`PhaseAddOn` as a dict, keyed by its JSON names: methods take either."""

    free: bool

    model: PriceModel | PriceModelParam
    """A price of any model, in the subscription's currency and major units: the add-on keeps
    how it bills its product."""

    name: str
    """Read only."""

    price: Decimal
    """One amount, in the subscription's currency."""

    price_id: PriceId
    """A catalog price of the add-on's product, in the subscription's currency."""

    quantity: int
    """Instances held, 1 to 2147483647; 1 when left out."""

    removed: bool
