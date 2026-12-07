# this file is @generated
import typing as t

from ..serialization import StrEnum


class LevelKind(StrEnum):
    """Where a value applies: for the customer as a whole (across all its resources), or for each
    resource of `resource_type` (per site)."""

    CUSTOMER = "customer"
    RESOURCE_TYPE = "resource_type"


LevelKindLiteral: t.TypeAlias = t.Literal["customer", "resource_type"]
"""The values of :class:`LevelKind`, which arguments take as plain strings too."""
