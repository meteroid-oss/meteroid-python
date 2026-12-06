# this file is @generated
import typing as t

from ..serialization import StrEnum


class PaymentType(StrEnum):
    """`payment`, money received for the invoice; `refund`, money given back from a payment."""

    PAYMENT = "payment"
    REFUND = "refund"


PaymentTypeLiteral: t.TypeAlias = t.Literal["payment", "refund"]
"""The values of :class:`PaymentType`, which arguments take as plain strings too."""
