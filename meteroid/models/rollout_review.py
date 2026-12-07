# this file is @generated
import typing as t

from ..serialization import StrEnum


class RolloutReview(StrEnum):
    """A sales-led subscription's review by its owner: `pending`, `accepted`, `adjusted` (its prices
    or date), `kept` where it is; `none` when it needs none."""

    NONE = "none"
    PENDING = "pending"
    ACCEPTED = "accepted"
    ADJUSTED = "adjusted"
    KEPT = "kept"


RolloutReviewLiteral: t.TypeAlias = t.Literal[
    "none", "pending", "accepted", "adjusted", "kept"
]
"""The values of :class:`RolloutReview`, which arguments take as plain strings too."""
