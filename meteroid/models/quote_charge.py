# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .add_on_ref import AddOnRef
    from .charge_price import ChargePrice
    from .preset import Preset
    from .quantity import Quantity
    from .quote_charge_origin import QuoteChargeOrigin
    from .timing import Timing


@dataclasses.dataclass(kw_only=True)
class QuoteCharge(BaseModel):
    """A charge the quote sells, as a plan's charge reads: its one price is the one quoted."""

    product: str
    """The product, by code or id; responses name it by code."""

    origin: QuoteChargeOrigin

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

    add_on: AddOnRef | None = None

    discount_percent: Decimal | None = None
    """The discount taken off its list price on the document, in percent."""
