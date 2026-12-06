# this file is @generated
import typing as t

from ..serialization import StrEnum


class AppliesTo(StrEnum):
    """What the credit pays: `all`, any charge (the default), or `usage` charges only."""

    ALL = "all"
    USAGE = "usage"


AppliesToLiteral: t.TypeAlias = t.Literal["all", "usage"]
"""The values of :class:`AppliesTo`, which arguments take as plain strings too."""
