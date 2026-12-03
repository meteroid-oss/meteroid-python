# this file is @generated
import typing as t

from ..serialization import StrEnum


class EntitlementTier(StrEnum):
    """The values of `EntitlementTier`; others are kept as received."""

    DEFAULT = "DEFAULT"
    PLAN = "PLAN"
    PLAN_VERSION = "PLAN_VERSION"
    SUBSCRIPTION = "SUBSCRIPTION"
    ADD_ON = "ADD_ON"
    CUSTOMER = "CUSTOMER"
    RESOURCE_OVERRIDE = "RESOURCE_OVERRIDE"


EntitlementTierLiteral: t.TypeAlias = t.Literal[
    "DEFAULT",
    "PLAN",
    "PLAN_VERSION",
    "SUBSCRIPTION",
    "ADD_ON",
    "CUSTOMER",
    "RESOURCE_OVERRIDE",
]
"""The values of :class:`EntitlementTier`, which arguments take as plain strings too."""
