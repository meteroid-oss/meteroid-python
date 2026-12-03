# this file is @generated
import typing as t

from ..serialization import StrEnum


class SubscriptionOrigin(StrEnum):
    """What created a subscription, on a `subscription.created` it was not asked for alone."""

    SIGNUP_PLAN_BACKFILL = "signup_plan_backfill"


SubscriptionOriginLiteral: t.TypeAlias = t.Literal["signup_plan_backfill"]
"""The values of :class:`SubscriptionOrigin`, which arguments take as plain strings too."""
