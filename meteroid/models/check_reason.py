# this file is @generated
import typing as t

from ..serialization import StrEnum


class CheckReason(StrEnum):
    """Why the check, or a level, refuses. When several apply, the first in this list is given.
    New reasons may be added: treat an unknown one as a refusal."""

    RESOURCE_REQUIRED = "resource_required"
    METRIC_NOT_FOUND = "metric_not_found"
    NOT_SUBSCRIBED = "not_subscribed"
    NOT_ENTITLED = "not_entitled"
    USAGE_UNAVAILABLE = "usage_unavailable"
    LIMIT_REACHED = "limit_reached"
    CREDIT_EXHAUSTED = "credit_exhausted"


CheckReasonLiteral: t.TypeAlias = t.Literal[
    "resource_required",
    "metric_not_found",
    "not_subscribed",
    "not_entitled",
    "usage_unavailable",
    "limit_reached",
    "credit_exhausted",
]
"""The values of :class:`CheckReason`, which arguments take as plain strings too."""
