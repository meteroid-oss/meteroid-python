# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_credit_grant import CustomerCreditGrant
    from .customer_ref import CustomerRef
    from .wallet import Wallet


@dataclasses.dataclass(kw_only=True)
class CreditGrantUpdatedEventData(BaseModel):
    """A grant not in effect yet was dated again, as the trial its offer counts from moved; no credit
    moved."""

    credit_grant: CustomerCreditGrant
    """The grant, as `GET /customers/{id_or_external_id}/credit-grants/{id}` reads it."""

    customer: CustomerRef

    effective_at: datetime
    """When its credit becomes usable, as dated again."""

    wallet: Wallet
    """The wallet, as `GET /customers/{id}/wallets/{wallet}` reads it."""

    expires_at: datetime | None = None
    """When its credit expires, as dated again; absent when it never does."""
