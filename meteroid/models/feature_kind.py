# this file is @generated
import typing as t

from ..serialization import StrEnum


class FeatureKind(StrEnum):
    """The values of `FeatureKind`; others are kept as received."""

    BOOLEAN = "BOOLEAN"
    VALUE = "VALUE"
    LIMIT = "LIMIT"


FeatureKindLiteral: t.TypeAlias = t.Literal["BOOLEAN", "VALUE", "LIMIT"]
"""The values of :class:`FeatureKind`, which arguments take as plain strings too."""
