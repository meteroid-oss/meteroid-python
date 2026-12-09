# this file is @generated
import typing as t

from ..serialization import StrEnum


class RefundMethod(StrEnum):
    """How a refund note's money goes back: `payment_method`, refunded by the payment provider on the
    payment it was collected by; `external`, given back outside Meteroid (a transfer), recorded
    as done."""

    PAYMENT_METHOD = "payment_method"
    EXTERNAL = "external"


RefundMethodLiteral: t.TypeAlias = t.Literal["payment_method", "external"]
"""The values of :class:`RefundMethod`, which arguments take as plain strings too."""
