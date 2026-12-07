# this file is @generated
import typing as t

from ..serialization import StrEnum


class InvoiceStatus(StrEnum):
    """Where an invoice is in its life: `draft`, still computed, its lines following the usage until
    it is finalized; `finalized`, issued; `uncollectible`, issued then written off; `void`, issued
    then cancelled; `closed`, never issued (a period that settled with nothing to bill, or a draft
    deleted)."""

    DRAFT = "draft"
    FINALIZED = "finalized"
    UNCOLLECTIBLE = "uncollectible"
    VOID = "void"
    CLOSED = "closed"


InvoiceStatusLiteral: t.TypeAlias = t.Literal[
    "draft", "finalized", "uncollectible", "void", "closed"
]
"""The values of :class:`InvoiceStatus`, which arguments take as plain strings too."""
