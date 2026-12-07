# this file is @generated
import typing as t

from ..serialization import StrEnum


class GrantType(StrEnum):
    """`paid` credit was bought and applies after tax, like a payment; `promotional` credit was given
    and applies before tax, like a discount."""

    PAID = "paid"
    PROMOTIONAL = "promotional"


GrantTypeLiteral: t.TypeAlias = t.Literal["paid", "promotional"]
"""The values of :class:`GrantType`, which arguments take as plain strings too."""
