# this file is @generated
import typing as t

from ..serialization import StrEnum


class TierMode(StrEnum):
    """How a tiered price reads its tiers: `graduated`, each unit at the price of the tier it falls
    in; `volume`, every unit at the price of the tier the whole quantity falls in."""

    GRADUATED = "graduated"
    VOLUME = "volume"


TierModeLiteral: t.TypeAlias = t.Literal["graduated", "volume"]
"""The values of :class:`TierMode`, which arguments take as plain strings too."""
