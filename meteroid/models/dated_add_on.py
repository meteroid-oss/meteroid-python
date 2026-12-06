# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .add_on_end import AddOnEnd
    from .add_on_id import AddOnId
    from .subscription_add_on_id import SubscriptionAddOnId
    from .timeline_item_id import TimelineItemId


@dataclasses.dataclass(kw_only=True)
class DatedAddOn(BaseModel):
    """An add-on for a window: three months of an assistant, a free trial of one converting to paid."""

    add_on: AddOnId

    at_end: AddOnEnd

    end_date: date
    """Exclusive."""

    free: bool

    id: TimelineItemId

    label: str | None

    prorated: bool

    reason: str | None

    start_date: date

    subscription_add_on: SubscriptionAddOnId
