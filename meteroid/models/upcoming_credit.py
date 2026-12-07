# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .credit_unit_ref import CreditUnitRef
    from .grant_kind import GrantKind
    from .subscription_ref import SubscriptionRef


@dataclasses.dataclass(kw_only=True)
class UpcomingCredit(BaseModel):
    """One kind of credit the invoice is expected to draw."""

    amount: int
    """In minor units of `currency`, or of `credit_unit`."""

    before_tax: bool
    """Taken off the charges before tax (promotional credit); otherwise paid on the taxed total."""

    kind: GrantKind
    """The kind of credit."""

    label: str
    """"Included with Scale", "Purchased credit", "Free credit" or "Account balance"."""

    credit_unit: CreditUnitRef | None = None
    """The credit unit `amount` is in; absent for a currency."""

    credit_unit_precision: int | None = None
    """Decimal places of `credit_unit`: amounts are integers of 10^-precision credit."""

    currency: str | None = None
    """The currency of `amount` (ISO 4217); absent for credit in a credit unit."""

    subscription: SubscriptionRef | None = None
    """The subscription the credit belongs to; absent when it pays any of the customer's."""
