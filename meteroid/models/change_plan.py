# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .change_checkout_input import ChangeCheckoutInput, ChangeCheckoutInputParam
    from .when import When, WhenParam


@dataclasses.dataclass(kw_only=True)
class ChangePlan(BaseModel):
    """A move to another plan, option or version."""

    plan: str
    """The plan moved to, by code or id."""

    checkout: ChangeCheckoutInput | ChangeCheckoutInputParam | None | Unset = UNSET
    """Sold at a checkout: when the change is an immediate upgrade and the customer can pay
    online, it is not made yet; the answer is `checkout_required` with the `checkout` to send
    the customer to, and the change is made once it is paid. Otherwise the change is made as
    without it. Not with `prices`: a checkout sells the plan's own prices."""

    levels: dict[str, Decimal] | None = None
    """Levels on the new plan, by product code; the level held when the new plan sells it."""

    option: str | None | Unset = UNSET
    """The option's alias. Left out: the subscription's own alias when the new version sells it in
    the subscription's currency, else the option billing on the same period, else the first
    sold there. A subscription never changes currency: a version not sold in it is refused."""

    prices: dict[str, Decimal] | None = None
    """Prices on the new plan, by product code: a charge priced by one amount (a rate, a seat,
    a capacity) at its own price, a decimal in the subscription's currency, over the list
    price."""

    quantities: dict[str, Decimal] | None = None
    """Seat counts on the new plan, by managed quantity code; the counts held when left out."""

    version: int | None | Unset = UNSET
    """A published version's number; the active one when left out."""

    when: When | WhenParam | None | Unset = UNSET
    """Required: `immediate` or `period_end`; a downgrade at the period's end only. Left out on a
    subscription billing nothing (a free plan, no period to wait for): `immediate`."""


class _ChangePlanParamRequired(t.TypedDict):
    plan: str
    """The plan moved to, by code or id."""


class ChangePlanParam(_ChangePlanParamRequired, total=False):
    """The JSON of :class:`ChangePlan` as a dict, keyed by its JSON names: methods take either."""

    checkout: ChangeCheckoutInput | ChangeCheckoutInputParam | None
    """Sold at a checkout: when the change is an immediate upgrade and the customer can pay
    online, it is not made yet; the answer is `checkout_required` with the `checkout` to send
    the customer to, and the change is made once it is paid. Otherwise the change is made as
    without it. Not with `prices`: a checkout sells the plan's own prices."""

    levels: dict[str, Decimal]
    """Levels on the new plan, by product code; the level held when the new plan sells it."""

    option: str | None
    """The option's alias. Left out: the subscription's own alias when the new version sells it in
    the subscription's currency, else the option billing on the same period, else the first
    sold there. A subscription never changes currency: a version not sold in it is refused."""

    prices: dict[str, Decimal]
    """Prices on the new plan, by product code: a charge priced by one amount (a rate, a seat,
    a capacity) at its own price, a decimal in the subscription's currency, over the list
    price."""

    quantities: dict[str, Decimal]
    """Seat counts on the new plan, by managed quantity code; the counts held when left out."""

    version: int | None
    """A published version's number; the active one when left out."""

    when: When | WhenParam | None
    """Required: `immediate` or `period_end`; a downgrade at the period's end only. Left out on a
    subscription billing nothing (a free plan, no period to wait for): `immediate`."""
