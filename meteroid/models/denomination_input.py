# this file is @generated
import typing as t

from ..serialization import StrEnum


class DenominationInput(StrEnum):
    """What a card's rates are in: `money` (the default), a rate per currency on each key;
    `credit_unit`, rates in the card's `credit_unit`."""

    MONEY = "money"
    CREDIT_UNIT = "credit_unit"


DenominationInputLiteral: t.TypeAlias = t.Literal["money", "credit_unit"]
"""The values of :class:`DenominationInput`, which arguments take as plain strings too."""
