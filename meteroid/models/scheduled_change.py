# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .amendment_summary import AmendmentSummary
    from .plan_ref import PlanRef
    from .scheduled_change_type import ScheduledChangeType
    from .scheduled_event_id import ScheduledEventId


@dataclasses.dataclass(kw_only=True)
class ScheduledChange(BaseModel):
    """A change waiting for its date."""

    effective_date: date
    """The day it takes effect."""

    id: ScheduledEventId
    """The scheduled change's id, as a change made answers it in `scheduled_change`."""

    initiated_by_customer: bool
    """Asked by the customer, from the portal, rather than by the tenant."""

    type: ScheduledChangeType
    """What it does."""

    amendment: AmendmentSummary | None = None
    """What an amendment adds and removes."""

    plan: PlanRef | None = None
    """The plan a plan change moves to."""

    reason: str | None = None
    """A cancellation's reason."""
