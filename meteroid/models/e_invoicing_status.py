# this file is @generated
import typing as t

from ..serialization import StrEnum


class EInvoicingStatus(StrEnum):
    """Whether the structured e-invoice was produced with the PDF: `generated`, or `failed` when
    the document did not satisfy the standard (the PDF was issued all the same)."""

    GENERATED = "generated"
    FAILED = "failed"


EInvoicingStatusLiteral: t.TypeAlias = t.Literal["generated", "failed"]
"""The values of :class:`EInvoicingStatus`, which arguments take as plain strings too."""
