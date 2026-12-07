# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .projected_invoice import ProjectedInvoice


@dataclasses.dataclass(kw_only=True)
class ProjectionOut(BaseModel):
    """The invoices the subscription's facts bill after today, fixed fees before tax and credits;
    usage to come is not projected."""

    end_date: date
    """How far it reads, exclusive."""

    invoices: list[ProjectedInvoice]

    total: int
    """Minor units: the contract value up to `until`."""
