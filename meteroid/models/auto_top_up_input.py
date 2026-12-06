# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .auto_top_up_method import AutoTopUpMethod, AutoTopUpMethodLiteral


@dataclasses.dataclass(kw_only=True)
class AutoTopUpInput(BaseModel):
    """The terms of an automatic top-up, replaced whole. `fixed` takes `amount`, `to_target` a
    `target` above `threshold`."""

    method: AutoTopUpMethod | AutoTopUpMethodLiteral | str
    """How much each top-up buys."""

    threshold: int
    """The balance a top-up is bought at, in minor units of the wallet."""

    amount: int | None | Unset = UNSET
    """With `fixed`: the credit each top-up buys, in minor units of the wallet."""

    at_current_price: bool | None = None
    """Credit unit wallets: authorize today's price per credit, lifting a stop a price increase
    caused."""

    customer_consent_attested: bool | None = None
    """Attests the customer agreed to automatic charges on these terms. Required to turn
    automatic top-up on, or to change what it charges, without the customer confirming in the
    portal."""

    daily_cap: int | None | Unset = UNSET
    """Most charged in a rolling day, tax included."""

    maximum: int | None | Unset = UNSET
    """Largest single charge."""

    minimum: int | None | Unset = UNSET
    """Smallest single charge."""

    monthly_cap: int | None | Unset = UNSET
    """Most charged in a calendar month (UTC), tax included."""

    payment_method: str | None | Unset = UNSET
    """A payment method id; the customer's default at each top-up when left out."""

    target: int | None | Unset = UNSET
    """With `to_target`: the balance each top-up buys back up to, above `threshold`."""


class _AutoTopUpInputParamRequired(t.TypedDict):
    method: AutoTopUpMethod | AutoTopUpMethodLiteral | str
    """How much each top-up buys."""

    threshold: int
    """The balance a top-up is bought at, in minor units of the wallet."""


class AutoTopUpInputParam(_AutoTopUpInputParamRequired, total=False):
    """The JSON of :class:`AutoTopUpInput` as a dict, keyed by its JSON names: methods take either."""

    amount: int | None
    """With `fixed`: the credit each top-up buys, in minor units of the wallet."""

    at_current_price: bool
    """Credit unit wallets: authorize today's price per credit, lifting a stop a price increase
    caused."""

    customer_consent_attested: bool
    """Attests the customer agreed to automatic charges on these terms. Required to turn
    automatic top-up on, or to change what it charges, without the customer confirming in the
    portal."""

    daily_cap: int | None
    """Most charged in a rolling day, tax included."""

    maximum: int | None
    """Largest single charge."""

    minimum: int | None
    """Smallest single charge."""

    monthly_cap: int | None
    """Most charged in a calendar month (UTC), tax included."""

    payment_method: str | None
    """A payment method id; the customer's default at each top-up when left out."""

    target: int | None
    """With `to_target`: the balance each top-up buys back up to, above `threshold`."""
