# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .applies_to import AppliesTo
    from .credit_grant_id import CreditGrantId
    from .credit_note_ref import CreditNoteRef
    from .credit_unit_ref import CreditUnitRef
    from .grant_kind import GrantKind
    from .grant_source import GrantSource
    from .grant_status import GrantStatus
    from .grant_type import GrantType
    from .invoice_ref import InvoiceRef
    from .money import Money
    from .product_ref import ProductRef
    from .subscription_ref import SubscriptionRef


@dataclasses.dataclass(kw_only=True)
class CustomerCreditGrant(BaseModel):
    """A lot of credit given to or bought by the customer."""

    amount: int
    """Credit granted, in minor units of `currency` or `credit_unit`."""

    applies_to: AppliesTo
    """What the credit pays, combined with `products`."""

    created_at: datetime
    """When the grant was recorded."""

    effective_at: datetime
    """When the credit became, or becomes, spendable."""

    id: CreditGrantId
    """The grant's id."""

    kind: GrantKind
    """The group the grant is shown in."""

    kind_label: str
    """The group's name as shown: "Included with Pro", "Purchased credit"…"""

    priority: int
    """Lower is drawn first among grants paying the same charges."""

    products: list[ProductRef]
    """The products whose charges it pays; empty for every product."""

    reason: str
    """Shown on the credit ledger."""

    remaining: int
    """Not spent yet, in the same minor units."""

    source: GrantSource
    """Where the credit came from."""

    status: GrantStatus
    """Where the grant is."""

    type: GrantType
    """Whether it applies after tax (`paid`) or before (`promotional`)."""

    bonus_grant: CreditGrantId | None = None
    """On the response that created paid credit costing less than its amount: the promotional
    grant made beside it for the difference."""

    cost: Money | None = None
    """What the whole grant was paid, net of tax."""

    cost_basis: Decimal | None = None
    """`cost` per one credit, in major units of its currency (`"0.008"`)."""

    credit_note: CreditNoteRef | None = None
    """The credit note that gave the credit back."""

    credit_unit: CreditUnitRef | None = None
    """The credit unit its amounts are in; absent for a currency."""

    credit_unit_precision: int | None = None
    """Decimal places of `credit_unit`: amounts are integers of 10^-precision credit."""

    currency: str | None = None
    """The currency of its amounts (ISO 4217); absent for a credit unit grant."""

    ended_at: datetime | None = None
    """When the subscription it belongs to ended: unspent credit lapses then, even before
    `expires_at`."""

    expired_amount: int | None = None
    """Lost to expiry; present only on an expired grant."""

    expires_at: datetime | None = None
    """When unspent credit lapses; absent when it never does."""

    invoice: InvoiceRef | None = None
    """The invoice that sold the credit, or whose void or negative total gave it back."""

    reference: str | None = None
    """Your own reference, e.g. a contract or support ticket."""

    subscription: SubscriptionRef | None = None
    """The subscription it belongs to: it pays that subscription's charges only."""
