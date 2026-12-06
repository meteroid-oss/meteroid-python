# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .billed_first import BilledFirst
    from .document_coupon import DocumentCoupon
    from .document_line import DocumentLine
    from .document_tax import DocumentTax
    from .plan_ref import PlanRef
    from .subscription_ref import SubscriptionRef
    from .upcoming_credit import UpcomingCredit
    from .upcoming_invoice_change import UpcomingInvoiceChange


@dataclasses.dataclass(kw_only=True)
class UpcomingInvoice(BaseModel):
    """A subscription's next invoice as it would be issued today: its fixed charges for the next
    period, the usage of the current one so far, the changes scheduled by its date, and the credit
    it would draw once every invoice billed before it drew its own. Amounts in minor units."""

    amount_due: int
    """What is left to pay once credit applies."""

    applied_credits: int
    """Credit drawn on the taxed total."""

    credit_estimate_shared: bool
    """The credit is shared with other pending invoices, so the amounts after it are estimates."""

    credits: list[UpcomingCredit]
    """The credit drawn, by kind, in draw order."""

    currency: str
    """ISO 4217."""

    discount: int
    """What discounts and coupons take off."""

    due_date: date
    """`finalized_on` plus `net_terms`."""

    finalized_on: date
    """When it is finalized, issued and dated (and charged, when charged automatically):
    `invoice_date` plus the invoicing entity's grace period (24 hours unless set otherwise),
    which leaves time for late usage events."""

    invoice_date: date
    """The boundary it bills at: the current period's end, or the end date of a final invoice
    (`change: ends`). The invoice is issued, and dated, on `finalized_on`."""

    invoiced: bool
    """False when nothing will be invoiced: a subscription that never activated ends without one."""

    lines: list[DocumentLine]

    net_terms: int

    period_end: date
    """The day after the last its lines bill, exclusive."""

    period_start: date
    """The first day its lines bill, as on the invoice it becomes: a fee billed in advance bills
    the next period, usage the current one. The current period's start when it bills no days."""

    plan: PlanRef
    """The plan the subscription is on now."""

    promotional_credits: int
    """Promotional credit drawn before tax."""

    subscription: SubscriptionRef

    subtotal: int
    """The lines' total before discounts, credit and tax."""

    tax: int

    total: int
    """The total, tax included."""

    billed_first: list[BilledFirst] | None = None
    """The pending invoices billed first that draw on the same credit."""

    change: UpcomingInvoiceChange | None = None
    """What it settles besides a renewal; absent for a plain renewal."""

    coupons: list[DocumentCoupon] | None = None

    new_plan: PlanRef | None = None
    """The plan a scheduled plan change moves to."""

    taxes: list[DocumentTax] | None = None
