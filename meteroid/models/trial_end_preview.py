# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .document import Document
    from .preview_part import PreviewPart
    from .subscription import Subscription
    from .trial_status import TrialStatus


@dataclasses.dataclass(kw_only=True)
class TrialEndPreview(BaseModel):
    """What ending a trial today would do, nothing written."""

    documents: list[Document]
    """What it would issue today: the opening invoice of a conversion, or what a switch of plan
    issues."""

    effective_date: date
    """The day it would end: today."""

    incomplete: bool
    """True when a part of the preview could not be priced and is left out (`missing` names it)."""

    status: TrialStatus
    """Where it would stand: its end action applied today (one awaiting a decision converts)."""

    subscription_after: Subscription
    """The subscription as it would read once its trial ended."""

    missing: list[PreviewPart] | None = None
    """What is left out, when `incomplete`."""
