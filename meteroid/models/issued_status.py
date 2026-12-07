# this file is @generated
import typing as t

from ..serialization import StrEnum


class IssuedStatus(StrEnum):
    """The status a credit note is issued in."""

    FINALIZED = "finalized"
    DRAFT = "draft"


IssuedStatusLiteral: t.TypeAlias = t.Literal["finalized", "draft"]
"""The values of :class:`IssuedStatus`, which arguments take as plain strings too."""
