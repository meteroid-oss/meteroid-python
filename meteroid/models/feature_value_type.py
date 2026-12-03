# this file is @generated
import typing as t

from ..serialization import StrEnum


class FeatureValueType(StrEnum):
    """The values of `FeatureValueType`; others are kept as received."""

    NUMBER = "NUMBER"
    TEXT = "TEXT"
    SELECT = "SELECT"
    JSON = "JSON"


FeatureValueTypeLiteral: t.TypeAlias = t.Literal["NUMBER", "TEXT", "SELECT", "JSON"]
"""The values of :class:`FeatureValueType`, which arguments take as plain strings too."""
