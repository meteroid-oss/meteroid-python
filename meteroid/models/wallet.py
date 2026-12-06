# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .auto_top_up import AutoTopUp
    from .credit_unit_ref import CreditUnitRef
    from .subscription_credit import SubscriptionCredit
    from .unit_price import UnitPrice
    from .usage_at_zero import UsageAtZero


@dataclasses.dataclass(kw_only=True)
class Wallet(BaseModel):
    """A customer's credit in one currency or credit unit. The customer's own currency is always
    listed, even empty."""

    credit_on_account: int
    """Credit granted, in effect, not applied to an invoice nor expired; usage not invoiced yet is
    not deducted (see `balance`)."""

    denies_at_zero: bool
    """Usage is refused once the credit is used up, for one active subscription at least."""

    low_balance_thresholds: list[int]
    """Balances sending `wallet.balance_low` once crossed downward; ascending, at most 5."""

    subscription_credit: list[SubscriptionCredit]
    """The part of `credit_on_account` only one subscription can use, per subscription."""

    upcoming_credit: int
    """Credit granted that takes effect later."""

    usage_at_zero: UsageAtZero
    """What the customer's usage does once the credit runs out, as set for this customer."""

    usage_only_credit: int
    """The part of `credit_on_account` that pays only usage charges."""

    as_of: datetime | None = None
    """When `balance` and `unbilled_usage` were computed."""

    auto_top_up: AutoTopUp | None = None
    """Its automatic top-up; absent when none is set."""

    balance: int | None = None
    """`credit_on_account` less the part of `unbilled_usage` credit will pay; never negative.
    Absent until the customer's usage was priced once."""

    credit_unit: CreditUnitRef | None = None
    """The credit unit; absent for a currency."""

    credit_unit_precision: int | None = None
    """Decimal places of `credit_unit`: amounts are integers of 10^-precision credit."""

    currency: str | None = None
    """Absent for a credit unit wallet."""

    unbilled_usage: int | None = None
    """Usage priced but not invoiced yet, tax included."""

    unit_price: UnitPrice | None = None
    """A credit unit wallet: the customer's agreed price per credit; the list price when absent."""
