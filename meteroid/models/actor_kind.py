# this file is @generated
import typing as t

from ..serialization import StrEnum


class ActorKind(StrEnum):
    """Who made a change: `system` (Meteroid itself), a dashboard `user`, an `api_key`, a
    `customer` in its portal, a `quote_recipient`, or an `oauth_app` acting for a connected
    account."""

    SYSTEM = "system"
    USER = "user"
    API_KEY = "api_key"
    CUSTOMER = "customer"
    QUOTE_RECIPIENT = "quote_recipient"
    OAUTH_APP = "oauth_app"
    WORKFLOW = "workflow"


ActorKindLiteral: t.TypeAlias = t.Literal[
    "system", "user", "api_key", "customer", "quote_recipient", "oauth_app", "workflow"
]
"""The values of :class:`ActorKind`, which arguments take as plain strings too."""
