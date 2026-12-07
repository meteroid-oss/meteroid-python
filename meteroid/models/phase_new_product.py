# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .charge_price import ChargePrice, ChargePriceParam
    from .preset import Preset, PresetLiteral
    from .quantity import Quantity, QuantityParam
    from .timing import Timing, TimingParam


@dataclasses.dataclass(kw_only=True)
class PhaseNewProduct(BaseModel):
    """A charge for a product the phase makes, in the plan's product family and outside the
    catalog, when the phase is set: a charge's composition and its one price in the
    subscription's currency."""

    name: str
    """The product's name, 1 to 255 characters; the charge's too."""

    included: Decimal | None = None
    """Usage free each period before a per-unit price applies (metered quantities only)."""

    preset: Preset | None = None

    prices: list[ChargePrice] | None = None
    """One, in the subscription's currency, `*`."""

    quantity: Quantity | None = None

    timing: Timing | None = None


class _PhaseNewProductParamRequired(t.TypedDict):
    name: str
    """The product's name, 1 to 255 characters; the charge's too."""


class PhaseNewProductParam(_PhaseNewProductParamRequired, total=False):
    """The JSON of :class:`PhaseNewProduct` as a dict, keyed by its JSON names: methods take either."""

    included: Decimal
    """Usage free each period before a per-unit price applies (metered quantities only)."""

    preset: Preset | PresetLiteral | str

    prices: t.Sequence[ChargePrice | ChargePriceParam]
    """One, in the subscription's currency, `*`."""

    quantity: Quantity | QuantityParam

    timing: Timing | TimingParam
