# this file is @generated
import typing as t

from ..serialization import StrEnum


class PreviewPart(StrEnum):
    """A part of a preview that could not be priced, left out of it: `invoice` the invoice the change
    issues; `credit_note` the credit note it issues; `next_invoice` the renewal under it;
    `subscription_after` the subscription it leaves, which then reads the new charges on the
    subscription as it stands, its MRR possibly left out."""

    INVOICE = "invoice"
    CREDIT_NOTE = "credit_note"
    NEXT_INVOICE = "next_invoice"
    SUBSCRIPTION_AFTER = "subscription_after"


PreviewPartLiteral: t.TypeAlias = t.Literal[
    "invoice", "credit_note", "next_invoice", "subscription_after"
]
"""The values of :class:`PreviewPart`, which arguments take as plain strings too."""
