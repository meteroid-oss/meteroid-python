# this file is @generated
import typing as t

from ..serialization import StrEnum


class RefundStatus(StrEnum):
    """Where the money of a refund note stands: `not_started`, no refund was made (the note was
    issued without `refund`, or its refund was refused); `pending`, on its way through the
    payment provider; `succeeded`, all of `refunded` given back; `failed`, the provider refused
    it. A provider's webhook moves it from `pending`; `refund.*` webhooks follow each step."""

    NOT_STARTED = "not_started"
    PENDING = "pending"
    SUCCEEDED = "succeeded"
    FAILED = "failed"


RefundStatusLiteral: t.TypeAlias = t.Literal[
    "not_started", "pending", "succeeded", "failed"
]
"""The values of :class:`RefundStatus`, which arguments take as plain strings too."""
