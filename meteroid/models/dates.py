# this file is @generated
from __future__ import annotations

import dataclasses
from datetime import date, datetime

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class Dates(BaseModel):
    """The subscription's dates. Days are ISO 8601 dates, moments RFC 3339."""

    start_date: date
    """When its benefits start, a trial included: the `start_date` it was created with, a UTC
    day."""

    activated_at: datetime | None = None
    """When it was first activated (its start, its checkout or a manual activation); absent
    before."""

    billing_start_date: date | None = None
    """When it is billed from: its start, after a free trial."""

    end_date: date | None = None
    """When it ends, the `end_date` it holds; none: until cancelled."""

    ended_at: datetime | None = None
    """When it ended (cancelled, completed)."""
