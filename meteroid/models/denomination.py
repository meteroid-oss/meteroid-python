# this file is @generated
import typing as t

from ..serialization import StrEnum


class Denomination(StrEnum):
    """What a card's rates are in: `money`, a rate per currency on each key; `credit_unit`, rates in
    the card's one credit unit."""

    MONEY = "money"
    CREDIT_UNIT = "credit_unit"


DenominationLiteral: t.TypeAlias = t.Literal["money", "credit_unit"]
"""The values of :class:`Denomination`, which arguments take as plain strings too."""
