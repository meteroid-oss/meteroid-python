# this file is @generated
import typing as t

from ..serialization import StrEnum


class PlanStatus(StrEnum):
    """Where a plan is in its life: `draft`, never published; `active`, published and sold;
    `inactive`, published but off pricing pages and checkout links (no v2 write sets it);
    `archived`, no longer sold, its subscriptions keeping it."""

    DRAFT = "draft"
    ACTIVE = "active"
    INACTIVE = "inactive"
    ARCHIVED = "archived"


PlanStatusLiteral: t.TypeAlias = t.Literal["draft", "active", "inactive", "archived"]
"""The values of :class:`PlanStatus`, which arguments take as plain strings too."""
