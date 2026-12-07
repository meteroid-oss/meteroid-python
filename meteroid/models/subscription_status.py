# this file is @generated
import typing as t

from ..serialization import StrEnum


class SubscriptionStatus(StrEnum):
    """Where the subscription is in its life: `pending_activation` before its start, or waiting for
    its checkout or a manual activation; `trial_active` in its trial; `active` billing;
    `trial_expired` a free trial ended without the checkout that starts billing; `cancelled`
    ended by a cancellation; `aborted` cancelled before it was ever active; `completed` ended on
    its end date."""

    PENDING_ACTIVATION = "pending_activation"
    TRIAL_ACTIVE = "trial_active"
    ACTIVE = "active"
    TRIAL_EXPIRED = "trial_expired"
    CANCELLED = "cancelled"
    ABORTED = "aborted"
    COMPLETED = "completed"


SubscriptionStatusLiteral: t.TypeAlias = t.Literal[
    "pending_activation",
    "trial_active",
    "active",
    "trial_expired",
    "cancelled",
    "aborted",
    "completed",
]
"""The values of :class:`SubscriptionStatus`, which arguments take as plain strings too."""
