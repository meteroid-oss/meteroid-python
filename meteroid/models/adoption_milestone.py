# this file is @generated
from __future__ import annotations

import dataclasses

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class AdoptionMilestone(BaseModel):
    """A step of the customer's way to its first payment."""

    applicable: bool
    """False when the step cannot apply to the customer (no quote, no seats…): it is skipped."""

    code: str
    """A built-in (`FIRST_INVOICE_PAID`) or one of yours by its code."""

    kind: str
    """`built_in`, `usage` or `reported`."""

    name: str

    outside_definition: bool
    """Recorded, but not one of the steps of your adoption definition."""

    required: bool
    """Missing it stops the customer there."""

    occurred_at: str | None = None
    """When it was first reached; absent when it was not."""
