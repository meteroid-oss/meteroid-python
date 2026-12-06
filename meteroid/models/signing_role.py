# this file is @generated
import typing as t

from ..serialization import StrEnum


class SigningRole(StrEnum):
    """Whose signing link it is."""

    RECIPIENT = "recipient"
    COUNTERSIGNER = "countersigner"


SigningRoleLiteral: t.TypeAlias = t.Literal["recipient", "countersigner"]
"""The values of :class:`SigningRole`, which arguments take as plain strings too."""
