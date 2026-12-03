# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .event_id import EventId
    from .event_type import EventType
    from .plan_id import PlanId
    from .plan_status_enum import PlanStatusEnum
    from .plan_type_enum import PlanTypeEnum


@dataclasses.dataclass(kw_only=True)
class PlanEvent(BaseModel):
    """The `PlanEvent` object."""

    created_at: datetime

    currency: str

    name: str

    plan_id: PlanId

    plan_type: PlanTypeEnum

    status: PlanStatusEnum

    version: int

    id: EventId

    timestamp: datetime

    type: EventType

    description: str | None = None
