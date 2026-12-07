# this file is @generated
import typing as t

from ..serialization import StrEnum


class GrantLapseReason(StrEnum):
    """Why a grant's credit lapsed."""

    EXPIRED = "expired"
    SUBSCRIPTION_ENDED = "subscription_ended"


GrantLapseReasonLiteral: t.TypeAlias = t.Literal["expired", "subscription_ended"]
"""The values of :class:`GrantLapseReason`, which arguments take as plain strings too."""
