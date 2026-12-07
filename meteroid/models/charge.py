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
class Charge(BaseModel):
    """A product billed by a quantity, on a timing, at its prices. Responses always carry the
    canonical composition (`quantity`, `timing`, `prices`) with `preset` as a hint; a request
    may send a `preset` instead of `quantity` and `timing`. A charge without a quantity, a preset
    or a price includes its product for free."""

    product: str
    """The product, by code or id; responses name it by code."""

    included: Decimal | None = None
    """Usage free each period before a per-unit price applies (metered quantities only)."""

    name: str | None = None
    """Unique within the version; the product's name when left out."""

    preset: Preset | None = None
    """The common composition the charge reads as; on a request, it fills `quantity` and
    `timing`."""

    prices: list[ChargePrice] | None = None
    """One per option, currency and cadence, 100 at most; ordered by option position, currency,
    cadence. Empty: the product is included for free."""

    quantity: Quantity | None = None
    """How many units it bills; none on a charge that includes its product for free."""

    timing: Timing | None = None
    """When it bills; left out of a request, as the quantity implies."""


class _ChargeParamRequired(t.TypedDict):
    product: str
    """The product, by code or id; responses name it by code."""


class ChargeParam(_ChargeParamRequired, total=False):
    """The JSON of :class:`Charge` as a dict, keyed by its JSON names: methods take either."""

    included: Decimal
    """Usage free each period before a per-unit price applies (metered quantities only)."""

    name: str
    """Unique within the version; the product's name when left out."""

    preset: Preset | PresetLiteral | str
    """The common composition the charge reads as; on a request, it fills `quantity` and
    `timing`."""

    prices: t.Sequence[ChargePrice | ChargePriceParam]
    """One per option, currency and cadence, 100 at most; ordered by option position, currency,
    cadence. Empty: the product is included for free."""

    quantity: Quantity | QuantityParam
    """How many units it bills; none on a charge that includes its product for free."""

    timing: Timing | TimingParam
    """When it bills; left out of a request, as the quantity implies."""
