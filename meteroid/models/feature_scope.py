# this file is @generated
import typing as t

from ..serialization import StrEnum


class FeatureScope(StrEnum):
    """The values of `FeatureScope`; others are kept as received."""

    CUSTOMER = "customer"
    RESOURCE = "resource"


FeatureScopeLiteral: t.TypeAlias = t.Literal["customer", "resource"]
"""The values of :class:`FeatureScope`, which arguments take as plain strings too."""
