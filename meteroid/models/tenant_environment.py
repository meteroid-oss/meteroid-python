# this file is @generated
import typing as t

from ..serialization import StrEnum


class TenantEnvironment(StrEnum):
    """The tenant's environment: `production` bills for real; the others are for tests."""

    PRODUCTION = "production"
    STAGING = "staging"
    QA = "qa"
    DEVELOPMENT = "development"
    SANDBOX = "sandbox"
    DEMO = "demo"


TenantEnvironmentLiteral: t.TypeAlias = t.Literal[
    "production", "staging", "qa", "development", "sandbox", "demo"
]
"""The values of :class:`TenantEnvironment`, which arguments take as plain strings too."""
