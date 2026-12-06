# this file is @generated
import typing as t

from ..serialization import StrEnum


class NewInvoiceStatus(StrEnum):
    """The status a one-off invoice is created in."""

    DRAFT = "draft"
    FINALIZED = "finalized"


NewInvoiceStatusLiteral: t.TypeAlias = t.Literal["draft", "finalized"]
"""The values of :class:`NewInvoiceStatus`, which arguments take as plain strings too."""
