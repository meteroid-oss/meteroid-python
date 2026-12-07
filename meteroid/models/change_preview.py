# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .direction import Direction
    from .document import Document
    from .early_termination import EarlyTermination
    from .preview_part import PreviewPart
    from .subscription import Subscription
    from .timeline_effect import TimelineEffect
    from .when_type import WhenType


@dataclasses.dataclass(kw_only=True)
class ChangePreview(BaseModel):
    """What a change would do, nothing written."""

    direction: Direction
    """Which way it goes."""

    documents: list[Document]
    """The documents it would issue: the invoice and credit note when it applies, the renewal
    under it."""

    effective_date: date
    """The day it would take effect."""

    incomplete: bool
    """True when a part of the preview could not be priced and is left out (`missing` names
    it): `documents` then never reads as the change billing nothing."""

    subscription_after: Subscription
    """The subscription as it would read once the change is in force: its plan and option,
    charges, add-ons, quantities, levels, minimum and MRR."""

    when: WhenType
    """When it takes effect, as asked or as its rules decide."""

    early_termination: EarlyTermination | None = None
    """A cancellation ending its contract term early: what that bills. Absent otherwise."""

    missing: list[PreviewPart] | None = None
    """What is left out, when `incomplete`."""

    timeline: TimelineEffect | None = None
    """What the change does to the subscription's timeline (its phases, dated add-ons and
    discounts, renewal), when one follows it: each written again over the change."""
