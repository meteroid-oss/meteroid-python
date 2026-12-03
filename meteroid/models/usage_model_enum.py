# this file is @generated
import typing as t

from ..serialization import StrEnum


class UsageModelEnum(StrEnum):
    """The values of `UsageModelEnum`; others are kept as received."""

    PER_UNIT = "PER_UNIT"
    TIERED = "TIERED"
    VOLUME = "VOLUME"
    PACKAGE = "PACKAGE"
    MATRIX = "MATRIX"
    RATE_CARD = "RATE_CARD"
    DIMENSION_RATES = "DIMENSION_RATES"
    PERCENTAGE = "PERCENTAGE"
    DYNAMIC = "DYNAMIC"


UsageModelEnumLiteral: t.TypeAlias = t.Literal[
    "PER_UNIT",
    "TIERED",
    "VOLUME",
    "PACKAGE",
    "MATRIX",
    "RATE_CARD",
    "DIMENSION_RATES",
    "PERCENTAGE",
    "DYNAMIC",
]
"""The values of :class:`UsageModelEnum`, which arguments take as plain strings too."""
