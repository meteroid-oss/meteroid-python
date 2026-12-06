# this file is @generated
import typing as t

from ..serialization import StrEnum


class FeatureRequestStatus(StrEnum):
    """The values of `FeatureRequestStatus`; others are kept as received."""

    OPEN = "open"
    ACCEPTED = "accepted"
    DECLINED = "declined"


FeatureRequestStatusLiteral: t.TypeAlias = t.Literal["open", "accepted", "declined"]
"""The values of :class:`FeatureRequestStatus`, which arguments take as plain strings too."""
