# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .bank_transfer_payment import BankTransferPayment, BankTransferPaymentParam
from .external_payment import ExternalPayment, ExternalPaymentParam
from .online_payment_methods import OnlinePaymentMethods, OnlinePaymentMethodsParam

PaymentMethods: t.TypeAlias = t.Annotated[
    OnlinePaymentMethods | BankTransferPayment | ExternalPayment | UnknownVariant,
    Discriminator(
        "type",
        {
            "online": OnlinePaymentMethods,
            "bank_transfer": BankTransferPayment,
            "external": ExternalPayment,
        },
    ),
]
"""How the subscription's invoices are paid: `online`, by card or direct debit through the
invoicing entity's providers; `bank_transfer`, to a bank account; `external`, collected
outside Meteroid.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

PaymentMethodsParam: t.TypeAlias = (
    OnlinePaymentMethodsParam | BankTransferPaymentParam | ExternalPaymentParam
)
"""The JSON of a :data:`PaymentMethods` variant as a dict, its `type` naming it: methods take either."""
