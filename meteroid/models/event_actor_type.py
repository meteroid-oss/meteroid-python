# this file is @generated
import typing as t

from ..serialization import StrEnum


class EventActorType(StrEnum):
    """Who changed something: a user, the customer, an API key, an OAuth app, or Meteroid itself."""

    USER = "user"
    CUSTOMER = "customer"
    SYSTEM = "system"
    API_KEY = "api_key"
    OAUTH_APP = "oauth_app"
    WORKFLOW = "workflow"


EventActorTypeLiteral: t.TypeAlias = t.Literal[
    "user", "customer", "system", "api_key", "oauth_app", "workflow"
]
"""The values of :class:`EventActorType`, which arguments take as plain strings too."""
