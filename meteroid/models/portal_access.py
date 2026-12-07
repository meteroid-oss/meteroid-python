# this file is @generated
import typing as t

from ..serialization import StrEnum


class PortalAccess(StrEnum):
    """What a customer may do with a subscription in the customer portal: `allowed`; `ask_team`,
    shown, the customer is sent to your team; `hidden`."""

    ALLOWED = "allowed"
    ASK_TEAM = "ask_team"
    HIDDEN = "hidden"


PortalAccessLiteral: t.TypeAlias = t.Literal["allowed", "ask_team", "hidden"]
"""The values of :class:`PortalAccess`, which arguments take as plain strings too."""
