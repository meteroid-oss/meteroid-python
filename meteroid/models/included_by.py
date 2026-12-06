# this file is @generated
import typing as t

from ..serialization import StrEnum


class IncludedBy(StrEnum):
    """Which subscriptions include a feature: the customer's (its value holds for the whole
    customer), or only its resources' (it is answered per resource: name one)."""

    CUSTOMER = "customer"
    RESOURCES = "resources"


IncludedByLiteral: t.TypeAlias = t.Literal["customer", "resources"]
"""The values of :class:`IncludedBy`, which arguments take as plain strings too."""
