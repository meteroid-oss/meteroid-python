# this file is @generated
import typing as t

from ..serialization import StrEnum


class CreditScope(StrEnum):
    """Which subscriptions promotional credit pays: any of the `customer`'s, or only the
    `subscription` it is given on, ending with it."""

    CUSTOMER = "customer"
    SUBSCRIPTION = "subscription"


CreditScopeLiteral: t.TypeAlias = t.Literal["customer", "subscription"]
"""The values of :class:`CreditScope`, which arguments take as plain strings too."""
