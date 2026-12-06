# this file is @generated
import typing as t

from ..serialization import StrEnum


class RetentionOutcome(StrEnum):
    """How a portal cancel flow ended."""

    SAVED = "saved"
    CONTACT_REQUESTED = "contact_requested"
    CANCELLED = "cancelled"


RetentionOutcomeLiteral: t.TypeAlias = t.Literal[
    "saved", "contact_requested", "cancelled"
]
"""The values of :class:`RetentionOutcome`, which arguments take as plain strings too."""
