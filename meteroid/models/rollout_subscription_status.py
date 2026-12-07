# this file is @generated
import typing as t

from ..serialization import StrEnum


class RolloutSubscriptionStatus(StrEnum):
    """Where a subscription of a rollout stands: `preparing` its proposal, `ready` to be written,
    `left_out` or `blocked` with why, `written` on it, `applied`, `changed` since scheduled,
    `withdrawn`, `superseded`, or `failed`."""

    PREPARING = "preparing"
    READY = "ready"
    LEFT_OUT = "left_out"
    BLOCKED = "blocked"
    WRITTEN = "written"
    APPLIED = "applied"
    CHANGED = "changed"
    WITHDRAWN = "withdrawn"
    SUPERSEDED = "superseded"
    FAILED = "failed"


RolloutSubscriptionStatusLiteral: t.TypeAlias = t.Literal[
    "preparing",
    "ready",
    "left_out",
    "blocked",
    "written",
    "applied",
    "changed",
    "withdrawn",
    "superseded",
    "failed",
]
"""The values of :class:`RolloutSubscriptionStatus`, which arguments take as plain strings too."""
