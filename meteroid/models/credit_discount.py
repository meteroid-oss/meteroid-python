# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .credit_scope import CreditScope, CreditScopeLiteral


@dataclasses.dataclass(kw_only=True)
class CreditDiscount(BaseModel):
    """Credit added to the customer's balance when the subscription it is redeemed on starts; never
    an invoice discount. Redeemed once per customer, its code matched whatever the case."""

    amount_decimal: Decimal
    """Positive, in the major unit of `currency`."""

    currency: str
    """The currency of the subscriptions that may redeem it."""

    type: t.Literal["credit"] = "credit"
    """`credit`: names this variant of `CouponDiscount`."""

    amounts_decimal: dict[str, Decimal] | None = None
    """The amount in other currencies, by ISO 4217 code: a subscription in a currency with no amount is not given it."""

    expires_in_days: int | None = None
    """Days the credit stays spendable, 1 to 3660; none: it never expires."""

    scope: CreditScope | None = None
    """`customer` when left out."""


class _CreditDiscountParamRequired(t.TypedDict):
    amount_decimal: Decimal
    """Positive, in the major unit of `currency`."""

    currency: str
    """The currency of the subscriptions that may redeem it."""

    type: t.Literal["credit"]
    """`credit`: names this variant of `CouponDiscount`."""


class CreditDiscountParam(_CreditDiscountParamRequired, total=False):
    """The JSON of :class:`CreditDiscount` as a dict, keyed by its JSON names: methods take either."""

    amounts_decimal: dict[str, Decimal]
    """The amount in other currencies, by ISO 4217 code: a subscription in a currency with no amount is not given it."""

    expires_in_days: int | None
    """Days the credit stays spendable, 1 to 3660; none: it never expires."""

    scope: CreditScope | CreditScopeLiteral | str
    """`customer` when left out."""
