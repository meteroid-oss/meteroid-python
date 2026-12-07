# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .credit_unit_ref import CreditUnitRef


@dataclasses.dataclass(kw_only=True)
class WalletCheck(BaseModel):
    """Whether a customer may keep consuming what their prepaid credit pays for."""

    allowed: bool
    """False only once the credit is used up and usage stops at zero, as `allowed` answers an
    entitlement check. A customer without a wallet does not prepay and is always allowed."""

    as_of: datetime
    """When `balance` was computed."""

    balance: int
    """Credit on account net of the usage not invoiced yet that it will pay, in minor units of
    `currency` or `credit_unit`; with `product` or `subscription`, only the credit that can
    pay it."""

    denies_at_zero: bool
    """Usage is refused as soon as the credit is used up."""

    exhausted: bool
    """The credit is used up, whether or not usage stops: warn without refusing."""

    lag_ms: int
    """Age of `balance`, in milliseconds."""

    credit_unit: CreditUnitRef | None = None
    """The credit unit checked; absent for a currency."""

    credit_unit_precision: int | None = None
    """Decimal places of `credit_unit`: `balance` is in integers of 10^-precision credit."""

    currency: str | None = None
    """Absent when a credit unit was checked."""

    shared_balance: int | None = None
    """With `subscription` only: the part of `balance` that belongs to no subscription, which the
    customer's other subscriptions can spend too."""
