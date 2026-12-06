# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date, datetime
from decimal import Decimal

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .activation import Activation, ActivationLiteral
    from .create_charges import CreateCharges, CreateChargesParam
    from .create_phase import CreatePhase, CreatePhaseParam
    from .create_subscription_add_on import (
        CreateSubscriptionAddOn,
        CreateSubscriptionAddOnParam,
    )
    from .customer_actions import CustomerActions, CustomerActionsParam
    from .payment_methods import PaymentMethods, PaymentMethodsParam
    from .quote_invoicing_input import QuoteInvoicingInput, QuoteInvoicingInputParam
    from .quote_minimum_input import QuoteMinimumInput, QuoteMinimumInputParam
    from .quote_section import QuoteSection, QuoteSectionParam
    from .quote_signers import QuoteSigners, QuoteSignersParam
    from .quote_term import QuoteTerm, QuoteTermParam
    from .quote_trial import QuoteTrial, QuoteTrialParam
    from .subscription_offer_input import (
        SubscriptionOfferInput,
        SubscriptionOfferInputParam,
    )


@dataclasses.dataclass(kw_only=True)
class CreateQuote(BaseModel):
    """A quote written whole: on create, and to replace a draft or a pending quote nobody signed.
    What it sells is named as `POST /subscriptions` names it."""

    customer: str
    """The customer's id or external id."""

    plan: str
    """The plan, by code or id."""

    activation: Activation | ActivationLiteral | str | None = None

    add_ons: (
        t.Sequence[CreateSubscriptionAddOn | CreateSubscriptionAddOnParam] | None
    ) = None
    """Add-ons, each at its catalog price or its own (`override`), 100 at most."""

    billing_day_anchor: int | None | Unset = UNSET
    """1 to 31."""

    charges: CreateCharges | CreateChargesParam | None = None
    """How its charges differ from its plan's."""

    coupons: list[str] | None = None
    """Coupon codes, 20 at most."""

    create_subscription_on_acceptance: bool | None = None
    """Accepted, it converts into its subscription at once; true when left out. False: it is
    converted by `POST /quotes/{id}/convert`."""

    currency: str | None | Unset = UNSET
    """Checked when sent: a quote is in its plan's currency; of a plan that bills nothing, in its
    customer's currency, else the tenant's."""

    custom_properties: dict[str, t.Any] | None | Unset = UNSET
    """Validated against the tenant's quote property definitions."""

    customer_actions: CustomerActions | CustomerActionsParam | None | Unset = UNSET

    end_date: date | None | Unset = UNSET

    expires_at: datetime | None | Unset = UNSET
    """Past it, an unsigned quote expires."""

    hubspot_deal_id: str | None | Unset = UNSET
    """The HubSpot deal it is linked to, by id (advanced quoting)."""

    internal_notes: str | None | Unset = UNSET

    invoicing: QuoteInvoicingInput | QuoteInvoicingInputParam | None = None

    levels: dict[str, Decimal] | None = None
    """The level of each usage-levels charge, by product code."""

    minimum: QuoteMinimumInput | QuoteMinimumInputParam | None | Unset = UNSET
    """Its own minimum in place of the plan's (Enterprise); the plan's when left out."""

    number: str | None | Unset = UNSET
    """Its number; the next of the tenant's when left out."""

    offer: SubscriptionOfferInput | SubscriptionOfferInputParam | None | Unset = UNSET
    """The offer it gives with its subscription: its plan's start offer when left out; `none`
    for none; a catalog offer by id."""

    option: str | None | Unset = UNSET
    """The option's alias; the first the plan's currency sells when left out."""

    overview: str | None | Unset = UNSET
    """Markdown before the pricing."""

    payment_methods: PaymentMethods | PaymentMethodsParam | None | Unset = UNSET
    """How its subscription's invoices are paid, as `POST /subscriptions` takes it; as the
    invoicing entity offers when left out on create. A replace keeps the quote's when left
    out, and clears it on `null`."""

    phases: t.Sequence[CreatePhase | CreatePhaseParam] | None | Unset = UNSET
    """Its price schedule (Enterprise), as a subscription's creation names it."""

    quantities: dict[str, Decimal] | None = None
    """The starting count of each managed quantity its seat charges count, by code."""

    sections: t.Sequence[QuoteSection | QuoteSectionParam] | None = None

    signers: QuoteSigners | QuoteSignersParam | None = None

    start_date: date | None | Unset = UNSET
    """The day its subscription starts; the acceptance's when left out."""

    term: QuoteTerm | QuoteTermParam | None | Unset = UNSET
    """Its contract term (Enterprise); a quote with a term has no end date. A lock-in or an
    early-termination fee (`cancellation`) is Enterprise's full contract terms."""

    terms: str | None | Unset = UNSET
    """Markdown after the pricing."""

    trial: QuoteTrial | QuoteTrialParam | None | Unset = UNSET

    version: int | None | Unset = UNSET
    """A published version's number; the active one when left out."""

    volume_agreement: str | None | Unset = UNSET
    """The volume agreement its subscription joins on conversion, by id (Enterprise); none when
    left out or `null`."""


class _CreateQuoteParamRequired(t.TypedDict):
    customer: str
    """The customer's id or external id."""

    plan: str
    """The plan, by code or id."""


class CreateQuoteParam(_CreateQuoteParamRequired, total=False):
    """The JSON of :class:`CreateQuote` as a dict, keyed by its JSON names: methods take either."""

    activation: Activation | ActivationLiteral | str

    add_ons: t.Sequence[CreateSubscriptionAddOn | CreateSubscriptionAddOnParam]
    """Add-ons, each at its catalog price or its own (`override`), 100 at most."""

    billing_day_anchor: int | None
    """1 to 31."""

    charges: CreateCharges | CreateChargesParam
    """How its charges differ from its plan's."""

    coupons: list[str]
    """Coupon codes, 20 at most."""

    create_subscription_on_acceptance: bool
    """Accepted, it converts into its subscription at once; true when left out. False: it is
    converted by `POST /quotes/{id}/convert`."""

    currency: str | None
    """Checked when sent: a quote is in its plan's currency; of a plan that bills nothing, in its
    customer's currency, else the tenant's."""

    custom_properties: dict[str, t.Any] | None
    """Validated against the tenant's quote property definitions."""

    customer_actions: CustomerActions | CustomerActionsParam | None

    end_date: date | None

    expires_at: datetime | None
    """Past it, an unsigned quote expires."""

    hubspot_deal_id: str | None
    """The HubSpot deal it is linked to, by id (advanced quoting)."""

    internal_notes: str | None

    invoicing: QuoteInvoicingInput | QuoteInvoicingInputParam

    levels: dict[str, Decimal]
    """The level of each usage-levels charge, by product code."""

    minimum: QuoteMinimumInput | QuoteMinimumInputParam | None
    """Its own minimum in place of the plan's (Enterprise); the plan's when left out."""

    number: str | None
    """Its number; the next of the tenant's when left out."""

    offer: SubscriptionOfferInput | SubscriptionOfferInputParam | None
    """The offer it gives with its subscription: its plan's start offer when left out; `none`
    for none; a catalog offer by id."""

    option: str | None
    """The option's alias; the first the plan's currency sells when left out."""

    overview: str | None
    """Markdown before the pricing."""

    payment_methods: PaymentMethods | PaymentMethodsParam | None
    """How its subscription's invoices are paid, as `POST /subscriptions` takes it; as the
    invoicing entity offers when left out on create. A replace keeps the quote's when left
    out, and clears it on `null`."""

    phases: t.Sequence[CreatePhase | CreatePhaseParam] | None
    """Its price schedule (Enterprise), as a subscription's creation names it."""

    quantities: dict[str, Decimal]
    """The starting count of each managed quantity its seat charges count, by code."""

    sections: t.Sequence[QuoteSection | QuoteSectionParam]

    signers: QuoteSigners | QuoteSignersParam

    start_date: date | None
    """The day its subscription starts; the acceptance's when left out."""

    term: QuoteTerm | QuoteTermParam | None
    """Its contract term (Enterprise); a quote with a term has no end date. A lock-in or an
    early-termination fee (`cancellation`) is Enterprise's full contract terms."""

    terms: str | None
    """Markdown after the pricing."""

    trial: QuoteTrial | QuoteTrialParam | None

    version: int | None
    """A published version's number; the active one when left out."""

    volume_agreement: str | None
    """The volume agreement its subscription joins on conversion, by id (Enterprise); none when
    left out or `null`."""
