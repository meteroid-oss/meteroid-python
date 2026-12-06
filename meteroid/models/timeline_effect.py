# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .timeline_entry import TimelineEntry
    from .timeline_invoice import TimelineInvoice


@dataclasses.dataclass(kw_only=True)
class TimelineEffect(BaseModel):
    """A subscription's timeline written again over a change."""

    entries: list[TimelineEntry]

    invoices_after: list[TimelineInvoice]
    """The same with the change."""

    invoices_before: list[TimelineInvoice]
    """The invoices ahead without the change, fixed fees before tax and credits."""

    total_after: int

    total_before: int
