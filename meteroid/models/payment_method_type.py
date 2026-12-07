# this file is @generated
import typing as t

from ..serialization import StrEnum


class PaymentMethodType(StrEnum):
    """What a payment method is."""

    CARD = "card"
    TRANSFER = "transfer"
    DIRECT_DEBIT_SEPA = "direct_debit_sepa"
    DIRECT_DEBIT_ACH = "direct_debit_ach"
    DIRECT_DEBIT_BACS = "direct_debit_bacs"
    OTHER = "other"


PaymentMethodTypeLiteral: t.TypeAlias = t.Literal[
    "card",
    "transfer",
    "direct_debit_sepa",
    "direct_debit_ach",
    "direct_debit_bacs",
    "other",
]
"""The values of :class:`PaymentMethodType`, which arguments take as plain strings too."""
