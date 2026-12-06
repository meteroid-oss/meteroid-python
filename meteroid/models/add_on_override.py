# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .cadence import Cadence, CadenceLiteral
    from .price_model import PriceModel, PriceModelParam


@dataclasses.dataclass(kw_only=True)
class AddOnOverride(BaseModel):
    """Another price for an add-on bought: the add-on keeps how it bills its product, and a seat
    add-on the seats `quantities` sets."""

    price: PriceModel
    """Its price, in the subscription's currency and major units."""

    cadence: Cadence | None = None
    """The cadence of the add-on's catalog price in that currency when left out."""

    name: str | None = None
    """Its name on invoices; the add-on's when left out."""


class _AddOnOverrideParamRequired(t.TypedDict):
    price: PriceModel | PriceModelParam
    """Its price, in the subscription's currency and major units."""


class AddOnOverrideParam(_AddOnOverrideParamRequired, total=False):
    """The JSON of :class:`AddOnOverride` as a dict, keyed by its JSON names: methods take either."""

    cadence: Cadence | CadenceLiteral | str
    """The cadence of the add-on's catalog price in that currency when left out."""

    name: str
    """Its name on invoices; the add-on's when left out."""
