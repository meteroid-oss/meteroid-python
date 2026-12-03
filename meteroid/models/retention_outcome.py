# this file is @generated
import typing as t

from ..serialization import StrEnum


class RetentionOutcome(StrEnum):
    """The values of `RetentionOutcome`; others are kept as received."""

    SAVED = "SAVED"
    CONTACT_REQUESTED = "CONTACT_REQUESTED"
    CANCELLED = "CANCELLED"


RetentionOutcomeLiteral: t.TypeAlias = t.Literal[
    "SAVED", "CONTACT_REQUESTED", "CANCELLED"
]
"""The values of :class:`RetentionOutcome`, which arguments take as plain strings too."""
