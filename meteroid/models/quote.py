# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date, datetime
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .activation import Activation
    from .conversion_error import ConversionError
    from .coupon_ref import CouponRef
    from .customer_actions import CustomerActions
    from .customer_ref import CustomerRef
    from .minimum import Minimum
    from .payment_methods import PaymentMethods
    from .plan_ref import PlanRef
    from .quote_approval import QuoteApproval
    from .quote_charge import QuoteCharge
    from .quote_id import QuoteId
    from .quote_invoicing import QuoteInvoicing
    from .quote_offer_grants import QuoteOfferGrants
    from .quote_phase import QuotePhase
    from .quote_section import QuoteSection
    from .quote_signature import QuoteSignature
    from .quote_signers import QuoteSigners
    from .quote_status import QuoteStatus
    from .quote_term import QuoteTerm
    from .quote_totals import QuoteTotals
    from .quote_trial import QuoteTrial
    from .quoted_add_on import QuotedAddOn
    from .subscription_offer_input import SubscriptionOfferInput
    from .subscription_ref import SubscriptionRef
    from .volume_agreement_ref import VolumeAgreementRef


@dataclasses.dataclass(kw_only=True)
class Quote(BaseModel):
    """A quote. Lists carry what the quote itself holds; `charges`, `add_ons`, `coupons`,
    `minimum`, `phases`, `term`, `signatures` and `totals` are read on a single one."""

    activation: Activation

    approval: QuoteApproval

    create_subscription_on_acceptance: bool
    """Accepted, it converts into its subscription at once."""

    created_at: datetime

    currency: str

    custom_properties: dict[str, t.Any]
    """Values of the tenant's quote properties, by key."""

    customer: CustomerRef

    customer_actions: CustomerActions

    id: QuoteId
    """The quote's id, `quo_…`."""

    invoicing: QuoteInvoicing

    number: str

    plan: PlanRef
    """The plan, with the version and option it sells."""

    sections: list[QuoteSection]

    signers: QuoteSigners

    status: QuoteStatus

    updated_at: datetime

    accepted_at: datetime | None = None

    add_ons: list[QuotedAddOn] | None = None

    billing_day_anchor: int | None = None

    charges: list[QuoteCharge] | None = None

    conversion_error: ConversionError | None = None

    converted_at: datetime | None = None

    coupons: list[CouponRef] | None = None

    decline_reason: str | None = None

    declined_at: datetime | None = None

    end_date: date | None = None

    expires_at: datetime | None = None

    hubspot_deal_id: str | None = None

    internal_notes: str | None = None
    """Never shown to the customer."""

    levels: dict[str, Decimal] | None = None
    """The level of each usage-levels charge, by product code, as the usage it includes:
    `{"api": "10000"}`."""

    minimum: Minimum | None = None

    offer: SubscriptionOfferInput | None = None
    """The offer it states, as written: its plan's start offer (`plan`), `none`, or a catalog
    offer. Read on a single one."""

    offer_grants: QuoteOfferGrants | None = None
    """What its offer gives the subscription: frozen when the quote is sent, else as the offer
    stands. Absent when it states none; read on a single one."""

    overview: str | None = None
    """Markdown before the pricing."""

    payment_methods: PaymentMethods | None = None
    """How its subscription's invoices are paid; absent: as its invoicing entity offers."""

    phases: list[QuotePhase] | None = None
    """Its price schedule."""

    quantities: dict[str, Decimal] | None = None
    """The starting count of each managed quantity its seat charges count, by code:
    `{"users": "12"}`."""

    sent_at: datetime | None = None

    signatures: list[QuoteSignature] | None = None

    start_date: date | None = None
    """The day its subscription starts; the acceptance's when absent."""

    subscription: SubscriptionRef | None = None
    """The subscription it converted to."""

    term: QuoteTerm | None = None

    terms: str | None = None
    """Markdown after the pricing."""

    totals: QuoteTotals | None = None

    trial: QuoteTrial | None = None

    volume_agreement: VolumeAgreementRef | None = None
    """The volume agreement its subscription joins; read on a single one."""

    warnings: list[str] | None = None
    """What its subscription would be accepted with, as created or replaced:
    `plan_sold_for_mismatch`, `metric_not_attributed`."""
