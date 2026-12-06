# this file is @generated
import typing as t

from ..serialization import StrEnum


class FeatureRequestSource(StrEnum):
    """Where the request was made."""

    DASHBOARD = "dashboard"
    API = "api"
    CLIENT = "client"
    PORTAL = "portal"
    LICENSE = "license"


FeatureRequestSourceLiteral: t.TypeAlias = t.Literal[
    "dashboard", "api", "client", "portal", "license"
]
"""The values of :class:`FeatureRequestSource`, which arguments take as plain strings too."""
