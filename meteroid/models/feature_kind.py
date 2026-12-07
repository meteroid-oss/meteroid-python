# this file is @generated
import typing as t

from ..serialization import StrEnum


class FeatureKind(StrEnum):
    """What a feature grants: `boolean` on or off, a `value`, or a `limit` on usage."""

    BOOLEAN = "boolean"
    VALUE = "value"
    LIMIT = "limit"


FeatureKindLiteral: t.TypeAlias = t.Literal["boolean", "value", "limit"]
"""The values of :class:`FeatureKind`, which arguments take as plain strings too."""
