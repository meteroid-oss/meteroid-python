# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_payment_method_id import CustomerPaymentMethodId
    from .payment_card import PaymentCard
    from .payment_method_type import PaymentMethodType


@dataclasses.dataclass(kw_only=True)
class PaymentMethod(BaseModel):
    """An instrument the customer saved with a payment provider."""

    created_at: datetime

    default: bool
    """The customer's default: what an invoice, a top-up or an automatic top-up is charged with
    when it names none. One payment method of a customer at most."""

    id: CustomerPaymentMethodId
    """Its id: what a top-up's `payment_method` names."""

    label: str
    """As the customer knows it: `Visa •••• 4242`, `SEPA Direct Debit •••• 1234`."""

    type: PaymentMethodType

    updated_at: datetime

    account_number_hint: str | None = None
    """The end of a bank account's number, for a debit or a transfer."""

    card: PaymentCard | None = None
    """A card's details; absent on another type."""
