# this file is @generated
import typing as t

from ..serialization import StrEnum


class GrantStatus(StrEnum):
    """Where a grant is: `pending` until its `effective_at`, then `active`, `depleted` once spent,
    or `expired` once lapsed."""

    PENDING = "pending"
    ACTIVE = "active"
    DEPLETED = "depleted"
    EXPIRED = "expired"


GrantStatusLiteral: t.TypeAlias = t.Literal["pending", "active", "depleted", "expired"]
"""The values of :class:`GrantStatus`, which arguments take as plain strings too."""
