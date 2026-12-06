# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .plan_id import PlanId


@dataclasses.dataclass(kw_only=True)
class PlanRef(BaseModel):
    """A plan named by another resource: a subscription's and a checkout's at the version and the
    option bought, a pricing card's as the plan alone."""

    code: str
    """The plan's code; its id when the code cannot be read."""

    id: PlanId
    """The plan's id."""

    option: str | None = None
    """The option, by alias; none for a subscription older than options, or the plan named
    alone."""

    version: int | None = None
    """The version number; none where the plan is named alone (a pricing card)."""
