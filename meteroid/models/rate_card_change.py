# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date, datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .change_actor import ChangeActor
    from .entity_activity_id import EntityActivityId
    from .rate import Rate
    from .rate_card_change_kind import RateCardChangeKind
    from .rate_change import RateChange


@dataclasses.dataclass(kw_only=True)
class RateCardChange(BaseModel):
    """One change of a rate card, from its activity."""

    actor: ChangeActor

    id: EntityActivityId

    kind: RateCardChangeKind

    occurred_at: datetime

    effective_from: date | None = None
    """The day a batch takes effect."""

    rates: list[RateChange] | None = None
    """What a batch changed."""

    withdrawn: list[Rate] | None = None
    """Scheduled rates a batch withdrew before their day."""
