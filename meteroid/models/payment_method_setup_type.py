# this file is @generated
import typing as t

from ..serialization import StrEnum


class PaymentMethodSetupType(StrEnum):
    """What a customer sets up: a card, or a direct debit mandate on their bank account."""

    CARD = "card"
    DIRECT_DEBIT = "direct_debit"


PaymentMethodSetupTypeLiteral: t.TypeAlias = t.Literal["card", "direct_debit"]
"""The values of :class:`PaymentMethodSetupType`, which arguments take as plain strings too."""
