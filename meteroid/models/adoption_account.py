# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_id import CustomerId
    from .money import Money
    from .named_ref import NamedRef


@dataclasses.dataclass(kw_only=True)
class AdoptionAccount(BaseModel):
    """One customer on its way to its first payment."""

    created_at: str
    """When the customer was created: the start of its activation."""

    customer: CustomerId

    days_stuck: int
    """Since the stall, else since the last step."""

    motion: str
    """`self_serve`, `sales` or `partner`; when none is recorded, inferred from a partner, then a
    quote or a creation in the dashboard, then a creation by a checkout; else `unknown`."""

    mrr: Money
    """Contracted MRR of its live subscriptions, in its own currency."""

    name: str

    status: str

    unpaid: Money
    """Finalized invoices not yet paid, in its own currency."""

    activated_at: str | None = None

    arr: Money | None = None
    """12 × MRR in the reporting currency; absent without an exchange rate."""

    campaign: str | None = None

    external_id: str | None = None

    first_paid_at: str | None = None

    next_step: str | None = None

    owner: NamedRef | None = None

    partner: str | None = None

    plan: NamedRef | None = None
    """The plan of its current subscription."""

    source: str | None = None

    stage: str | None = None

    stall_reason: str | None = None
