# this file is @generated
import typing as t

from ..serialization import StrEnum


class DocumentType(StrEnum):
    """What a document a change issues is: `invoice` the prorated charges, issued when the change
    applies; `credit_note` the unused time given back, issued when it applies, its amounts
    negative; `next_invoice` the next renewal, under the change."""

    INVOICE = "invoice"
    CREDIT_NOTE = "credit_note"
    NEXT_INVOICE = "next_invoice"


DocumentTypeLiteral: t.TypeAlias = t.Literal["invoice", "credit_note", "next_invoice"]
"""The values of :class:`DocumentType`, which arguments take as plain strings too."""
