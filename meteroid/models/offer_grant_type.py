# this file is @generated
import typing as t

from ..serialization import StrEnum


class OfferGrantType(StrEnum):
    """What a grant gives."""

    DISCOUNT = "DISCOUNT"
    CREDIT = "CREDIT"
    ENTITLEMENT = "ENTITLEMENT"
    ADD_ON = "ADD_ON"


OfferGrantTypeLiteral: t.TypeAlias = t.Literal[
    "DISCOUNT", "CREDIT", "ENTITLEMENT", "ADD_ON"
]
"""The values of :class:`OfferGrantType`, which arguments take as plain strings too."""
