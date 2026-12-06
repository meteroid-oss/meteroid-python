# this file is @generated
import typing as t

from ..serialization import StrEnum


class RolloutReviewDefault(StrEnum):
    """What an owner's silence decides at the review deadline: `keep` where it is, or `accept`."""

    KEEP = "keep"
    ACCEPT = "accept"


RolloutReviewDefaultLiteral: t.TypeAlias = t.Literal["keep", "accept"]
"""The values of :class:`RolloutReviewDefault`, which arguments take as plain strings too."""
