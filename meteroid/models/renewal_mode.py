# this file is @generated
import typing as t

from ..serialization import StrEnum


class RenewalMode(StrEnum):
    """What the date of a renewal notice is."""

    RENEWING = "renewing"
    ENDING = "ending"
    CANCELLING = "cancelling"


RenewalModeLiteral: t.TypeAlias = t.Literal["renewing", "ending", "cancelling"]
"""The values of :class:`RenewalMode`, which arguments take as plain strings too."""
