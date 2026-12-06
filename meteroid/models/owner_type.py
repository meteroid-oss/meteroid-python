# this file is @generated
import typing as t

from ..serialization import StrEnum


class OwnerType(StrEnum):
    """What a row belongs to, which gives the order rows apply in."""

    FEATURE = "feature"
    FEATURE_EVERYONE = "feature_everyone"
    PLAN = "plan"
    PLAN_VERSION = "plan_version"
    ADD_ON = "add_on"
    SUBSCRIPTION = "subscription"
    QUOTE = "quote"
    CUSTOMER = "customer"


OwnerTypeLiteral: t.TypeAlias = t.Literal[
    "feature",
    "feature_everyone",
    "plan",
    "plan_version",
    "add_on",
    "subscription",
    "quote",
    "customer",
]
"""The values of :class:`OwnerType`, which arguments take as plain strings too."""
