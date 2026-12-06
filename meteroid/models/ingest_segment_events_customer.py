# this file is @generated
import typing as t

from ..serialization import StrEnum


class IngestSegmentEventsCustomer(StrEnum):
    """The values of `IngestSegmentEventsCustomer`; others are kept as received."""

    GROUP = "group"
    USER = "user"


IngestSegmentEventsCustomerLiteral: t.TypeAlias = t.Literal["group", "user"]
"""The values of :class:`IngestSegmentEventsCustomer`, which arguments take as plain strings too."""
