# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date, datetime
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .plan_ref import PlanRef
    from .rollout_counts import RolloutCounts
    from .rollout_kind import RolloutKind
    from .rollout_settings import RolloutSettings
    from .rollout_status import RolloutStatus
    from .rollout_total import RolloutTotal


@dataclasses.dataclass(kw_only=True)
class Rollout(BaseModel):
    """A price change carried to the live subscriptions of a plan's versions."""

    counts: RolloutCounts

    created_at: datetime

    currencies: list[str]
    """The currencies it is limited to; empty: every currency."""

    id: str

    kind: RolloutKind

    name: str

    retire_source: bool
    """A plan move archiving its source plan when scheduled."""

    revision: int
    """Bumped by each edit of its settings, its subscriptions prepared again."""

    settings: RolloutSettings

    source_plan: PlanRef
    """The plan whose subscriptions move."""

    source_versions: list[int]
    """The versions whose subscriptions move; empty: every version but the target."""

    status: RolloutStatus

    totals: list[RolloutTotal]

    finished_at: datetime | None = None

    first_date: date | None = None
    """The first and last dates a subscription moves on."""

    index_percent: Decimal | None = None

    last_date: date | None = None

    scheduled_at: datetime | None = None

    target_plan: PlanRef | None = None
    """What a move moves to, at its version."""
