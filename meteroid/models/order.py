# this file is @generated
import typing as t

from ..serialization import StrEnum


class Order(StrEnum):
    """The order a list keyed by id reads in, by creation."""

    DESC = "desc"
    ASC = "asc"


OrderLiteral: t.TypeAlias = t.Literal["desc", "asc"]
"""The values of :class:`Order`, which arguments take as plain strings too."""
