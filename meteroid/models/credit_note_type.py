# this file is @generated
import typing as t

from ..serialization import StrEnum


class CreditNoteType(StrEnum):
    """How the credited amount goes back to the customer: `credit_to_balance`, to the customer's
    credit balance, drawn on later invoices; `refund`, refunded in money; `debt_cancellation`,
    what the invoice still owed, cancelled."""

    CREDIT_TO_BALANCE = "credit_to_balance"
    REFUND = "refund"
    DEBT_CANCELLATION = "debt_cancellation"


CreditNoteTypeLiteral: t.TypeAlias = t.Literal[
    "credit_to_balance", "refund", "debt_cancellation"
]
"""The values of :class:`CreditNoteType`, which arguments take as plain strings too."""
