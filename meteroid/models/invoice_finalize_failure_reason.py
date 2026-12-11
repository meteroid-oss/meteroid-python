# this file is @generated
import typing as t

from ..serialization import StrEnum


class InvoiceFinalizeFailureReason(StrEnum):
    """Why a draft could not be issued."""

    USAGE = "usage"
    TAX = "tax"
    CREDIT = "credit"
    UNRATED = "unrated"
    OTHER = "other"


InvoiceFinalizeFailureReasonLiteral: t.TypeAlias = t.Literal[
    "usage", "tax", "credit", "unrated", "other"
]
"""The values of :class:`InvoiceFinalizeFailureReason`, which arguments take as plain strings too."""
