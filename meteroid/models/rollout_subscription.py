# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date, datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_ref import CustomerRef
    from .price_change import PriceChange
    from .rollout_review import RolloutReview
    from .rollout_segment import RolloutSegment
    from .rollout_segment_reason import RolloutSegmentReason
    from .rollout_subscription_status import RolloutSubscriptionStatus
    from .rollout_track import RolloutTrack
    from .subscription_ref import SubscriptionRef


@dataclasses.dataclass(kw_only=True)
class RolloutSubscription(BaseModel):
    """One subscription of a rollout: where it stands and what it is, or was, written."""

    customer: CustomerRef

    notify: bool
    """Whether its customer is sent the notice."""

    review: RolloutReview

    segment_reasons: list[RolloutSegmentReason]

    status: RolloutSubscriptionStatus

    subscription: SubscriptionRef

    applied_at: datetime | None = None

    detail: str | None = None
    """Why it is left out, blocked, changed or withdrawn."""

    notice_on: date | None = None
    """The day its customer is told."""

    notice_sent_at: datetime | None = None

    price_change: PriceChange | None = None
    """What it is proposed, or was written; absent when left out or blocked."""

    segment: RolloutSegment | None = None

    track: RolloutTrack | None = None

    written_at: datetime | None = None
