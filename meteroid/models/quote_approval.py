# this file is @generated
import typing as t

from ..serialization import StrEnum


class QuoteApproval(StrEnum):
    """Whether the quote needs an approval before it is sent: `not_required`, `pending`,
    `approved`, `rejected`."""

    NOT_REQUIRED = "not_required"
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"


QuoteApprovalLiteral: t.TypeAlias = t.Literal[
    "not_required", "pending", "approved", "rejected"
]
"""The values of :class:`QuoteApproval`, which arguments take as plain strings too."""
