# this file is @generated
import typing as t

from ..serialization import StrEnum


class RenewalMode(StrEnum):
    """The values of `RenewalMode`; others are kept as received."""

    RENEWING = "RENEWING"
    ENDING = "ENDING"
    CANCELLING = "CANCELLING"


RenewalModeLiteral: t.TypeAlias = t.Literal["RENEWING", "ENDING", "CANCELLING"]
"""The values of :class:`RenewalMode`, which arguments take as plain strings too."""
