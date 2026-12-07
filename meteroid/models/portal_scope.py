# this file is @generated
import typing as t

from ..serialization import StrEnum


class PortalScope(StrEnum):
    """What a portal token may do: `read` the customer's billing state, or `manage` it too."""

    READ = "read"
    MANAGE = "manage"


PortalScopeLiteral: t.TypeAlias = t.Literal["read", "manage"]
"""The values of :class:`PortalScope`, which arguments take as plain strings too."""
