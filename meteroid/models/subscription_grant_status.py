# this file is @generated
import typing as t

from ..serialization import StrEnum


class SubscriptionGrantStatus(StrEnum):
    """Where a subscription's grant stands: `scheduled` its window, or the subscription, has not
    started; `active`; `ended` its window is over, it was ended early, or it ended with the
    subscription; `withdrawn` the subscription never started."""

    SCHEDULED = "scheduled"
    ACTIVE = "active"
    ENDED = "ended"
    WITHDRAWN = "withdrawn"


SubscriptionGrantStatusLiteral: t.TypeAlias = t.Literal[
    "scheduled", "active", "ended", "withdrawn"
]
"""The values of :class:`SubscriptionGrantStatus`, which arguments take as plain strings too."""
