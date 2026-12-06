# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .auto_top_up_method import AutoTopUpMethod
    from .auto_top_up_status import AutoTopUpStatus
    from .customer_payment_method_id import CustomerPaymentMethodId


@dataclasses.dataclass(kw_only=True)
class AutoTopUp(BaseModel):
    """Automatic top-up of the credit that pays any charge: it charges the customer's payment method
    when the balance falls to `threshold`. Threshold, amount and target are credit in minor units
    of the wallet; for a credit unit wallet, the minimum, maximum and caps are money in minor
    units of the customer's currency."""

    method: AutoTopUpMethod
    """How much each top-up buys."""

    status: AutoTopUpStatus
    """Whether it charges."""

    threshold: int
    """The balance a top-up is bought at, once it falls to it."""

    amount: int | None = None
    """With `fixed`: the credit each top-up buys."""

    customer_consent_attested_at: datetime | None = None
    """When an operator attested the customer agreed to these terms; absent when the customer
    confirmed them in the portal."""

    daily_cap: int | None = None
    """Most charged in a rolling day, tax included."""

    last_error: str | None = None
    """Why the last charge failed."""

    last_succeeded_at: datetime | None = None
    """When the last top-up was paid."""

    maximum: int | None = None
    """Largest single charge."""

    minimum: int | None = None
    """Smallest single charge."""

    monthly_cap: int | None = None
    """Most charged in a calendar month (UTC), tax included."""

    payment_method: CustomerPaymentMethodId | None = None
    """The payment method charged; the customer's default when absent."""

    suspended_at: datetime | None = None
    """When it was suspended; absent unless `status` is `suspended`."""

    target: int | None = None
    """With `to_target`: the balance each top-up buys back up to."""
