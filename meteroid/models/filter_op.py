# this file is @generated
import typing as t

from ..serialization import StrEnum


class FilterOp(StrEnum):
    """How a filter compares an event's property with its `values`: `equal` and `in` keep an event
    whose property is one of them, `not_equal` and `not_in` one whose property is none of them."""

    EQUAL = "equal"
    NOT_EQUAL = "not_equal"
    IN = "in"
    NOT_IN = "not_in"


FilterOpLiteral: t.TypeAlias = t.Literal["equal", "not_equal", "in", "not_in"]
"""The values of :class:`FilterOp`, which arguments take as plain strings too."""
