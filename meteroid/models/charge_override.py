# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .cadence import Cadence, CadenceLiteral
    from .price_model import PriceModel, PriceModelParam


@dataclasses.dataclass(kw_only=True)
class ChargeOverride(BaseModel):
    """Another price for one charge of the subscription: the charge keeps how it bills its product."""

    charge: str
    """The charge, by its product's code (or id)."""

    price: PriceModel | PriceModelParam
    """Its price for this subscription, in the subscription's currency and major units."""

    cadence: Cadence | CadenceLiteral | str | None | Unset = UNSET
    """The charge's cadence when left out."""

    name: str | None | Unset = UNSET
    """Its name on invoices; unchanged when left out."""


class _ChargeOverrideParamRequired(t.TypedDict):
    charge: str
    """The charge, by its product's code (or id)."""

    price: PriceModel | PriceModelParam
    """Its price for this subscription, in the subscription's currency and major units."""


class ChargeOverrideParam(_ChargeOverrideParamRequired, total=False):
    """The JSON of :class:`ChargeOverride` as a dict, keyed by its JSON names: methods take either."""

    cadence: Cadence | CadenceLiteral | str | None
    """The charge's cadence when left out."""

    name: str | None
    """Its name on invoices; unchanged when left out."""
