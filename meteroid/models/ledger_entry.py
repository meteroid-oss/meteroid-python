# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .applies_to import AppliesTo
    from .credit_grant_id import CreditGrantId
    from .credit_note_ref import CreditNoteRef
    from .credit_unit_ref import CreditUnitRef
    from .invoice_ref import InvoiceRef
    from .ledger_entry_id import LedgerEntryId
    from .ledger_entry_type import LedgerEntryType
    from .money import Money
    from .subscription_ref import SubscriptionRef


@dataclasses.dataclass(kw_only=True)
class LedgerEntry(BaseModel):
    """One movement of the customer's credit."""

    amount: int
    """Signed change of the credit on account."""

    applies_to: AppliesTo
    """What the grant's credit pays."""

    balance_after: int
    """The credit on account after it."""

    effective_at: datetime
    """When the movement took effect: the ledger's order."""

    grant: CreditGrantId
    """The grant the credit moved in or out of."""

    id: LedgerEntryId
    """The movement's id."""

    reason: str
    """Why the credit moved, as the ledger shows it."""

    recorded_at: datetime
    """When it was recorded."""

    sequence: int
    """Position in the wallet's ledger, from 1, in the order movements took effect."""

    type: LedgerEntryType
    """What moved the credit."""

    cost: Money | None = None
    """The share of its grant's cost it moved, signed like `amount`."""

    credit_note: CreditNoteRef | None = None
    """The credit note that gave the credit back or removed it."""

    credit_unit: CreditUnitRef | None = None
    """The credit unit its amounts are in; absent for a currency."""

    credit_unit_precision: int | None = None
    """Decimal places of `credit_unit`: amounts are integers of 10^-precision credit."""

    currency: str | None = None
    """The currency of its amounts (ISO 4217); absent for a credit unit ledger."""

    invoice: InvoiceRef | None = None
    """The invoice the credit was applied to or given back by."""

    reference: str | None = None
    """Your own reference, e.g. a contract or support ticket."""

    subscription: SubscriptionRef | None = None
    """The subscription the grant belongs to, when it belongs to one."""
