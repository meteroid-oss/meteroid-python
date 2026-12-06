# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .add_on_ref import AddOnRef
    from .charge_origin import ChargeOrigin
    from .charge_price import ChargePrice
    from .preset import Preset
    from .price_component_id import PriceComponentId
    from .quantity import Quantity
    from .subscription_price_component_id import SubscriptionPriceComponentId
    from .timing import Timing


@dataclasses.dataclass(kw_only=True)
class SubscriptionCharge(BaseModel):
    """A charge the subscription bills, as a plan's charge reads: its one price is the one this
    subscription is billed (`*`, in its currency and cadence)."""

    product: str
    """The product, by code or id; responses name it by code."""

    origin: ChargeOrigin
    """Where the charge comes from."""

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
    """The add-on of a charge from an add-on."""

    id: SubscriptionPriceComponentId | None = None
    """The subscription's charge, `sub_price_…`, the same across its price changes: what a
    timeline edit names by `charge` (a phase pricing it, a dated discount). Absent on an
    add-on's charge."""

    plan_charge: PriceComponentId | None = None
    """The plan charge it bills, `price_…`: what a phase names by `plan_charge`. Absent on a
    charge added beside the plan and on an add-on's."""
