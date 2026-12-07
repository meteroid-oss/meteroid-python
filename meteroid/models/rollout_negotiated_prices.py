# this file is @generated
import typing as t

from ..serialization import StrEnum


class RolloutNegotiatedPrices(StrEnum):
    """How a negotiated price moves: `keep_discount` (the target's price less the discount held),
    `keep` (the same amount), `list` (the target's price)."""

    KEEP_DISCOUNT = "keep_discount"
    KEEP = "keep"
    LIST = "list"


RolloutNegotiatedPricesLiteral: t.TypeAlias = t.Literal["keep_discount", "keep", "list"]
"""The values of :class:`RolloutNegotiatedPrices`, which arguments take as plain strings too."""
