# this file is @generated
import typing as t

from ..serialization import StrEnum


class EntitlementTier(StrEnum):
    """Where a row sits in the order rows apply in, first to last: the feature's defaults for
    everyone, its defaults where held, the plan, the plan version, the subscription, its add-ons,
    the customer's override, and an override for one resource."""

    DEFAULT_FOR_EVERYONE = "default_for_everyone"
    DEFAULT = "default"
    PLAN = "plan"
    PLAN_VERSION = "plan_version"
    SUBSCRIPTION = "subscription"
    ADD_ON = "add_on"
    CUSTOMER_OVERRIDE = "customer_override"
    OVERRIDE_FOR_RESOURCE = "override_for_resource"


EntitlementTierLiteral: t.TypeAlias = t.Literal[
    "default_for_everyone",
    "default",
    "plan",
    "plan_version",
    "subscription",
    "add_on",
    "customer_override",
    "override_for_resource",
]
"""The values of :class:`EntitlementTier`, which arguments take as plain strings too."""
