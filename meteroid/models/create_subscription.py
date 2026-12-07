# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date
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
    from .entitlement_input import EntitlementInput, EntitlementInputParam
    from .invoicing_input import InvoicingInput, InvoicingInputParam
    from .payment_methods import PaymentMethods, PaymentMethodsParam
    from .quote_term import QuoteTerm, QuoteTermParam
    from .resource_name import ResourceName, ResourceNameParam
    from .subscription_minimum_input import (
        SubscriptionMinimumInput,
        SubscriptionMinimumInputParam,
    )
    from .subscription_offer_input import (
        SubscriptionOfferInput,
        SubscriptionOfferInputParam,
    )
    from .subscription_portal_input import (
        SubscriptionPortalInput,
        SubscriptionPortalInputParam,
    )
    from .subscription_trial_input import (
        SubscriptionTrialInput,
        SubscriptionTrialInputParam,
    )


@dataclasses.dataclass(kw_only=True)
class CreateSubscription(BaseModel):
    """A subscription to create: a customer on a published version of a plan, in one of its
    options, with its seats, levels, price overrides, own charges, add-ons and coupons."""

    customer: str
    """The customer's id, or its external id."""

    plan: str
    """The plan, by code or id."""

    activation: Activation | ActivationLiteral | str | None = None
    """What starts it; `on_start` when left out."""

    add_ons: (
        t.Sequence[CreateSubscriptionAddOn | CreateSubscriptionAddOnParam] | None
    ) = None
    """Add-ons bought with it, 100 at most."""

    billing_day_anchor: int | None | Unset = UNSET
    """The day of the month periods start on, 1 to 31; the start date's when left out."""

    charges: CreateCharges | CreateChargesParam | None = None
    """How its charges differ from its plan's: prices overridden, charges added or left out."""

    coupons: list[str] | None = None
    """Coupons, by id (`cou_…`) or code, 20 at most, each checked as a creation redeems it
    (a refusal at `/coupons/*`)."""

    currency: str | None | Unset = UNSET
    """What it is sold in (ISO 4217): its customer's, another refused (no need to send it). A
    customer without one buys in the one sent, required unless the plan bills nothing, and
    adopts it once billed."""

    custom_properties: dict[str, t.Any] | None | Unset = UNSET
    """Validated against the tenant's custom property definitions."""

    end_date: date | None | Unset = UNSET
    """The day it stops renewing and completes; it renews until cancelled when left out."""

    entitlement_overrides: (
        t.Sequence[EntitlementInput | EntitlementInputParam] | None
    ) = None
    """The subscription's own entitlement rows, above its plan's (`set` only)."""

    external_id: str | None | Unset = UNSET
    """The integrator's own id, unique per tenant, 1 to 255 bytes; paths take it in place of the
    id. One taken answers `409 code_taken`."""

    invoicing: InvoicingInput | InvoicingInputParam | None = None
    """How it is invoiced."""

    levels: dict[str, Decimal] | None = None
    """The level of each usage-levels charge, by product code, as the usage it includes:
    `{"api": "10000"}`. The lowest when left out."""

    minimum: SubscriptionMinimumInput | SubscriptionMinimumInputParam | None | Unset = (
        UNSET
    )
    """Its minimum: the plan's when left out, none, or its own (Enterprise)."""

    offer: SubscriptionOfferInput | SubscriptionOfferInputParam | None | Unset = UNSET
    """What it is given beside its plan: its trial and grants. Left out, the plan's start offer,
    nothing when the customer already had it; `plan` or a catalog offer the
    customer already had is refused (`already_redeemed` at `/offer`)."""

    option: str | None | Unset = UNSET
    """The option's alias; the first the currency sells when left out."""

    payment_methods: PaymentMethods | PaymentMethodsParam | None | Unset = UNSET
    """How its invoices are paid; as its invoicing entity offers when left out."""

    phases: t.Sequence[CreatePhase | CreatePhaseParam] | None | Unset = UNSET
    """Its phases, in place of its plan version's: the plan's when left out, none when empty.
    Phases of its own are Enterprise."""

    portal: SubscriptionPortalInput | SubscriptionPortalInputParam | None | Unset = (
        UNSET
    )
    """How the customer portal treats it (a plan feature): a portal policy in place of its
    plan's default, and actions set over the policy. Left out, it follows its plan's default."""

    quantities: dict[str, Decimal] | None = None
    """The starting count of each managed quantity its seat charges count, by code: `{"users": "12"}`."""

    resource: ResourceName | ResourceNameParam | None | Unset = UNSET
    """A stored resource of the customer to subscribe for, `{"id": …}` or
    `{"type": …, "key": …}`; the whole customer when left out."""

    skip_past_invoices: bool | None = None
    """With a past `start_date`: no invoice for the periods before the current one, which it
    starts in (a subscription moved from another system). False when left out."""

    start_date: date | None | Unset = UNSET
    """The day it starts; today when left out. A past date bills the periods since, unless
    `skip_past_invoices`."""

    term: QuoteTerm | QuoteTermParam | None | Unset = UNSET
    """Its contract term, in place of its plan version's default (Enterprise): the plan's when
    left out, none when `null`."""

    trial: SubscriptionTrialInput | SubscriptionTrialInputParam | None | Unset = UNSET
    """A trial in place of the chosen offer's: none, or one of its own terms. Left out (or
    `null`), the chosen offer's."""

    version: int | None | Unset = UNSET
    """A published version's number; the active one when left out."""


class _CreateSubscriptionParamRequired(t.TypedDict):
    customer: str
    """The customer's id, or its external id."""

    plan: str
    """The plan, by code or id."""


class CreateSubscriptionParam(_CreateSubscriptionParamRequired, total=False):
    """The JSON of :class:`CreateSubscription` as a dict, keyed by its JSON names: methods take either."""

    activation: Activation | ActivationLiteral | str
    """What starts it; `on_start` when left out."""

    add_ons: t.Sequence[CreateSubscriptionAddOn | CreateSubscriptionAddOnParam]
    """Add-ons bought with it, 100 at most."""

    billing_day_anchor: int | None
    """The day of the month periods start on, 1 to 31; the start date's when left out."""

    charges: CreateCharges | CreateChargesParam
    """How its charges differ from its plan's: prices overridden, charges added or left out."""

    coupons: list[str]
    """Coupons, by id (`cou_…`) or code, 20 at most, each checked as a creation redeems it
    (a refusal at `/coupons/*`)."""

    currency: str | None
    """What it is sold in (ISO 4217): its customer's, another refused (no need to send it). A
    customer without one buys in the one sent, required unless the plan bills nothing, and
    adopts it once billed."""

    custom_properties: dict[str, t.Any] | None
    """Validated against the tenant's custom property definitions."""

    end_date: date | None
    """The day it stops renewing and completes; it renews until cancelled when left out."""

    entitlement_overrides: t.Sequence[EntitlementInput | EntitlementInputParam]
    """The subscription's own entitlement rows, above its plan's (`set` only)."""

    external_id: str | None
    """The integrator's own id, unique per tenant, 1 to 255 bytes; paths take it in place of the
    id. One taken answers `409 code_taken`."""

    invoicing: InvoicingInput | InvoicingInputParam
    """How it is invoiced."""

    levels: dict[str, Decimal]
    """The level of each usage-levels charge, by product code, as the usage it includes:
    `{"api": "10000"}`. The lowest when left out."""

    minimum: SubscriptionMinimumInput | SubscriptionMinimumInputParam | None
    """Its minimum: the plan's when left out, none, or its own (Enterprise)."""

    offer: SubscriptionOfferInput | SubscriptionOfferInputParam | None
    """What it is given beside its plan: its trial and grants. Left out, the plan's start offer,
    nothing when the customer already had it; `plan` or a catalog offer the
    customer already had is refused (`already_redeemed` at `/offer`)."""

    option: str | None
    """The option's alias; the first the currency sells when left out."""

    payment_methods: PaymentMethods | PaymentMethodsParam | None
    """How its invoices are paid; as its invoicing entity offers when left out."""

    phases: t.Sequence[CreatePhase | CreatePhaseParam] | None
    """Its phases, in place of its plan version's: the plan's when left out, none when empty.
    Phases of its own are Enterprise."""

    portal: SubscriptionPortalInput | SubscriptionPortalInputParam | None
    """How the customer portal treats it (a plan feature): a portal policy in place of its
    plan's default, and actions set over the policy. Left out, it follows its plan's default."""

    quantities: dict[str, Decimal]
    """The starting count of each managed quantity its seat charges count, by code: `{"users": "12"}`."""

    resource: ResourceName | ResourceNameParam | None
    """A stored resource of the customer to subscribe for, `{"id": …}` or
    `{"type": …, "key": …}`; the whole customer when left out."""

    skip_past_invoices: bool
    """With a past `start_date`: no invoice for the periods before the current one, which it
    starts in (a subscription moved from another system). False when left out."""

    start_date: date | None
    """The day it starts; today when left out. A past date bills the periods since, unless
    `skip_past_invoices`."""

    term: QuoteTerm | QuoteTermParam | None
    """Its contract term, in place of its plan version's default (Enterprise): the plan's when
    left out, none when `null`."""

    trial: SubscriptionTrialInput | SubscriptionTrialInputParam | None
    """A trial in place of the chosen offer's: none, or one of its own terms. Left out (or
    `null`), the chosen offer's."""

    version: int | None
    """A published version's number; the active one when left out."""
