# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .charge import Charge, ChargeParam
    from .charge_price import ChargePrice, ChargePriceParam
    from .phase_new_product import PhaseNewProduct, PhaseNewProductParam
    from .price_id import PriceId
    from .price_model import PriceModel, PriceModelParam
    from .subscription_price_component_id import SubscriptionPriceComponentId


@dataclasses.dataclass(kw_only=True)
class PhaseCharge(BaseModel):
    """A charge a phase prices, adds or removes: one of the subscription's (`charge`), one of the
    plan's (`plan_charge`), or one it adds (`added`, or `new_product` for a product it makes). A
    charge named is priced by one amount (`price`), an amount in each option and currency the plan
    sells it in (`prices`, a plan's phases, as its charges list them), a price of any model
    (`model`) or a catalog price of its product (`price_id`), or `removed`."""

    added: Charge | None = None
    """A charge the phase adds, with one price in the subscription's currency, or none and a
    catalog price of its product (`price_id`): the next phase restating it continues it, one
    leaving it out ends it."""

    charge: SubscriptionPriceComponentId | None = None
    """The subscription's charge, in a subscription's timeline: the `id` its charge reads on
    `GET /subscriptions/{id_or_external_id}` (`sub_price_…`)."""

    model: PriceModel | None = None
    """A price of any model, in the subscription's currency and major units, on the charge's
    cadence: the charge keeps how it bills its product. Read when v2 can express it."""

    name: str | None = None
    """Read only."""

    new_product: PhaseNewProduct | None = None
    """A charge the phase adds for a product it makes, as `added`; read so until the phase is
    set, then as `added`."""

    plan_charge: str | None = None
    """The plan's charge, by its id or its product's code: of the plan this phase or an earlier
    one switches to, else of the plan bought. In a subscription's timeline, a charge of the
    plan it is on is named by id only: the `plan_charge` its charge reads on
    `GET /subscriptions/{id_or_external_id}` (`price_…`)."""

    price: Decimal | None = None
    """One amount, in the subscription's currency: a rate, a seat's or a unit's price, or a
    capacity's base rate."""

    price_id: PriceId | None = None
    """A catalog price of the charge's product, in the subscription's currency."""

    prices: list[ChargePrice] | None = None
    """A plan's phase: the plan charge's price in each option and currency the plan sells it in,
    as its `charges` list them (any model; `option` `*` for every option), every one of them;
    a subscription takes its own option's and currency's. Needed for a charge sold at several
    prices, where one `price` or `model` would name none."""

    removed: bool | None = None
    """Billed nothing over the phase; the next phase not removing it bills it again."""


class PhaseChargeParam(t.TypedDict, total=False):
    """The JSON of :class:`PhaseCharge` as a dict, keyed by its JSON names: methods take either."""

    added: Charge | ChargeParam
    """A charge the phase adds, with one price in the subscription's currency, or none and a
    catalog price of its product (`price_id`): the next phase restating it continues it, one
    leaving it out ends it."""

    charge: SubscriptionPriceComponentId
    """The subscription's charge, in a subscription's timeline: the `id` its charge reads on
    `GET /subscriptions/{id_or_external_id}` (`sub_price_…`)."""

    model: PriceModel | PriceModelParam
    """A price of any model, in the subscription's currency and major units, on the charge's
    cadence: the charge keeps how it bills its product. Read when v2 can express it."""

    name: str
    """Read only."""

    new_product: PhaseNewProduct | PhaseNewProductParam
    """A charge the phase adds for a product it makes, as `added`; read so until the phase is
    set, then as `added`."""

    plan_charge: str
    """The plan's charge, by its id or its product's code: of the plan this phase or an earlier
    one switches to, else of the plan bought. In a subscription's timeline, a charge of the
    plan it is on is named by id only: the `plan_charge` its charge reads on
    `GET /subscriptions/{id_or_external_id}` (`price_…`)."""

    price: Decimal
    """One amount, in the subscription's currency: a rate, a seat's or a unit's price, or a
    capacity's base rate."""

    price_id: PriceId
    """A catalog price of the charge's product, in the subscription's currency."""

    prices: t.Sequence[ChargePrice | ChargePriceParam]
    """A plan's phase: the plan charge's price in each option and currency the plan sells it in,
    as its `charges` list them (any model; `option` `*` for every option), every one of them;
    a subscription takes its own option's and currency's. Needed for a charge sold at several
    prices, where one `price` or `model` would name none."""

    removed: bool
    """Billed nothing over the phase; the next phase not removing it bills it again."""
