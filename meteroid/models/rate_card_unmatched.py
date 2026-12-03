# this file is @generated
import typing as t

from ..serialization import StrEnum


class RateCardUnmatched(StrEnum):
    """What usage no key rates does."""

    HOLD = "HOLD"
    IGNORE = "IGNORE"


RateCardUnmatchedLiteral: t.TypeAlias = t.Literal["HOLD", "IGNORE"]
"""The values of :class:`RateCardUnmatched`, which arguments take as plain strings too."""
