# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_credit_grant import CustomerCreditGrant
    from .customer_ref import CustomerRef
    from .grant_lapse_reason import GrantLapseReason
    from .ledger_entry import LedgerEntry


@dataclasses.dataclass(kw_only=True)
class CreditGrantExpiredEventData(BaseModel):
    """What was left of a grant lapsed: it expired, or the subscription it was for ended."""

    credit_grant: CustomerCreditGrant
    """The grant, as `GET /customers/{id_or_external_id}/credit-grants/{id}` reads it."""

    customer: CustomerRef

    expired_amount: int
    """In minor units of the wallet."""

    expired_at: datetime

    ledger_entry: LedgerEntry
    """The lapse, as `GET /customers/{id}/credit-ledger` lists it."""

    reason: GrantLapseReason
