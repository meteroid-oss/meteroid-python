# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .adoption_milestone import AdoptionMilestone


@dataclasses.dataclass(kw_only=True)
class CustomerAdoption(BaseModel):
    """Where the customer stands."""

    activated_step: str
    """The step your definition calls Activated."""

    definition_version: int
    """The definition the state was computed under; 0 is the default one."""

    milestones: list[AdoptionMilestone]

    activated_at: str | None = None

    computed_at: str | None = None
    """When the states were last computed; absent before the first pass."""

    first_paid_at: str | None = None

    next_step: str | None = None
    """The step the customer has not reached."""

    stage: str | None = None
    """The last step reached."""

    stall_reason: str | None = None
    """`payment_failed`, `invoice_overdue`, `checkout_abandoned`, `signed_not_billing`,
    `quote_idle`, `no_usage` or `no_progress`, when stalled."""

    stalled_since: str | None = None

    status: str | None = None
    """`in_progress`, `stalled` or `completed`; absent until it is first computed (hourly)."""
