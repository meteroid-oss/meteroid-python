# this file is @generated
import typing as t

from ..serialization import StrEnum


class LedgerEntryType(StrEnum):
    """What moved the credit. `invoice_return` is given back by a voided invoice or a credit note;
    `credit_reversal` is removed by a credit note, by hand or by a reversed payment;
    `credit_reinstatement` is restored once a reversed payment is recovered."""

    CREDIT = "credit"
    INVOICE_APPLICATION = "invoice_application"
    INVOICE_RETURN = "invoice_return"
    CREDIT_REVERSAL = "credit_reversal"
    CREDIT_REINSTATEMENT = "credit_reinstatement"
    CREDIT_EXPIRY = "credit_expiry"
    CREDIT_ROLLOVER = "credit_rollover"


LedgerEntryTypeLiteral: t.TypeAlias = t.Literal[
    "credit",
    "invoice_application",
    "invoice_return",
    "credit_reversal",
    "credit_reinstatement",
    "credit_expiry",
    "credit_rollover",
]
"""The values of :class:`LedgerEntryType`, which arguments take as plain strings too."""
