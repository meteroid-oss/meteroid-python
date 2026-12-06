# this file is @generated
import typing as t

from ..serialization import StrEnum


class FeatureValueType(StrEnum):
    """A value feature's type: a `number`, a `text`, one of a `select`'s options, or `json`."""

    NUMBER = "number"
    TEXT = "text"
    SELECT = "select"
    JSON = "json"


FeatureValueTypeLiteral: t.TypeAlias = t.Literal["number", "text", "select", "json"]
"""The values of :class:`FeatureValueType`, which arguments take as plain strings too."""
