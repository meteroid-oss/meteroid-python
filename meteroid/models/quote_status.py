# this file is @generated
import typing as t

from ..serialization import StrEnum


class QuoteStatus(StrEnum):
    """Where the quote is: `draft` being written; `pending` sent, waiting for its signatures;
    `accepted` signed; `declined` by the customer; `expired` unsigned past its expiry;
    `cancelled` withdrawn."""

    DRAFT = "draft"
    PENDING = "pending"
    ACCEPTED = "accepted"
    DECLINED = "declined"
    EXPIRED = "expired"
    CANCELLED = "cancelled"


QuoteStatusLiteral: t.TypeAlias = t.Literal[
    "draft", "pending", "accepted", "declined", "expired", "cancelled"
]
"""The values of :class:`QuoteStatus`, which arguments take as plain strings too."""
