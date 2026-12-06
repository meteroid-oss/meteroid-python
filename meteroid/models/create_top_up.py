# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime
from decimal import Decimal

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .top_up_collection import TopUpCollection, TopUpCollectionLiteral


@dataclasses.dataclass(kw_only=True)
class CreateTopUp(BaseModel):
    """Credit sold to the customer, charged or invoiced. It is paid credit that pays any charge."""

    amount: int
    """Credit bought, positive: minor units of the currency, sold one for one untaxed (the usage
    it pays is taxed when invoiced); or minor units of `credit_unit`, sold at its price per
    credit in the customer's currency, taxed under the unit's product."""

    collection: TopUpCollection | TopUpCollectionLiteral | None = None
    """How it is paid; `charge` by default."""

    credit_unit: str | None | Unset = UNSET
    """A credit unit (its code) to buy credit of, instead of a currency."""

    currency: str | None | Unset = UNSET
    """The customer's currency when left out; `send_invoice` sells only in it."""

    expires_at: datetime | None | Unset = UNSET
    """The credit bought lapses then; never when left out."""

    payment_method: str | None | Unset = UNSET
    """`charge` only, a payment method id; the customer's default when left out. Without one,
    the answer carries a `checkout_url` where the customer pays."""

    unit_price: Decimal | None | Unset = UNSET
    """With `credit_unit`: this purchase's price of one credit, a decimal string in major units
    of the customer's currency; the customer's agreed price, else the list price, by default."""


class _CreateTopUpParamRequired(t.TypedDict):
    amount: int
    """Credit bought, positive: minor units of the currency, sold one for one untaxed (the usage
    it pays is taxed when invoiced); or minor units of `credit_unit`, sold at its price per
    credit in the customer's currency, taxed under the unit's product."""


class CreateTopUpParam(_CreateTopUpParamRequired, total=False):
    """The JSON of :class:`CreateTopUp` as a dict, keyed by its JSON names: methods take either."""

    collection: TopUpCollection | TopUpCollectionLiteral
    """How it is paid; `charge` by default."""

    credit_unit: str | None
    """A credit unit (its code) to buy credit of, instead of a currency."""

    currency: str | None
    """The customer's currency when left out; `send_invoice` sells only in it."""

    expires_at: datetime | None
    """The credit bought lapses then; never when left out."""

    payment_method: str | None
    """`charge` only, a payment method id; the customer's default when left out. Without one,
    the answer carries a `checkout_url` where the customer pays."""

    unit_price: Decimal | None
    """With `credit_unit`: this purchase's price of one credit, a decimal string in major units
    of the customer's currency; the customer's agreed price, else the list price, by default."""
