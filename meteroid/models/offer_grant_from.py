# this file is @generated
import typing as t

from ..serialization import StrEnum


class OfferGrantFrom(StrEnum):
    """What a grant's window counts from: `start` the subscription's start, its trial's first day
    when it has one; `billing_start` when billing starts, a free trial's end."""

    START = "start"
    BILLING_START = "billing_start"


OfferGrantFromLiteral: t.TypeAlias = t.Literal["start", "billing_start"]
"""The values of :class:`OfferGrantFrom`, which arguments take as plain strings too."""
