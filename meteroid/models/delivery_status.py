# this file is @generated
import typing as t

from ..serialization import StrEnum


class DeliveryStatus(StrEnum):
    """Where a delivery is in its retry cycle."""

    PENDING = "pending"
    IN_FLIGHT = "in_flight"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    CANCELLED = "cancelled"


DeliveryStatusLiteral: t.TypeAlias = t.Literal[
    "pending", "in_flight", "succeeded", "failed", "cancelled"
]
"""The values of :class:`DeliveryStatus`, which arguments take as plain strings too."""
