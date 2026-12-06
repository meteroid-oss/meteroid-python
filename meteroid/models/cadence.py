# this file is @generated
import typing as t

from ..serialization import StrEnum


class Cadence(StrEnum):
    """How often a price bills: `monthly`, `quarterly`, `semiannual` (every 6 months) or `annual`.
    Usage and one-time prices read their usage or fee whatever it is."""

    MONTHLY = "monthly"
    QUARTERLY = "quarterly"
    SEMIANNUAL = "semiannual"
    ANNUAL = "annual"


CadenceLiteral: t.TypeAlias = t.Literal["monthly", "quarterly", "semiannual", "annual"]
"""The values of :class:`Cadence`, which arguments take as plain strings too."""
