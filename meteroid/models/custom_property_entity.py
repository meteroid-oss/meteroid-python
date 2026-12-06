# this file is @generated
import typing as t

from ..serialization import StrEnum


class CustomPropertyEntity(StrEnum):
    """The resource a definition applies to."""

    CUSTOMER = "customer"
    SUBSCRIPTION = "subscription"
    INVOICE = "invoice"
    CREDIT_NOTE = "credit_note"
    QUOTE = "quote"
    FEATURE = "feature"


CustomPropertyEntityLiteral: t.TypeAlias = t.Literal[
    "customer", "subscription", "invoice", "credit_note", "quote", "feature"
]
"""The values of :class:`CustomPropertyEntity`, which arguments take as plain strings too."""
