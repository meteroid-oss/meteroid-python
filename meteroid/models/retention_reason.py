# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .retention_offer_id import RetentionOfferId
    from .retention_reason_id import RetentionReasonId


@dataclasses.dataclass(kw_only=True)
class RetentionReason(BaseModel):
    """A reason the cancel flow asks a customer leaving, and the offer it makes for it."""

    archived: bool

    archived_at: datetime | None

    created_at: datetime

    id: RetentionReasonId

    label: str

    offer: RetentionOfferId | None
    """The offer made for it; none: the customer confirms the cancellation."""

    position: int
    """Its place in the flow, 0 first."""

    updated_at: datetime
