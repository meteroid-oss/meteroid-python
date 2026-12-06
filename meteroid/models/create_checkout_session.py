# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date
from decimal import Decimal

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .add_on_purchase import AddOnPurchase, AddOnPurchaseParam
    from .create_charges import CreateCharges, CreateChargesParam
    from .invoicing_input import InvoicingInput, InvoicingInputParam
    from .resource_name import ResourceName, ResourceNameParam
    from .subscription_offer_input import (
        SubscriptionOfferInput,
        SubscriptionOfferInputParam,
    )
    from .subscription_trial_input import (
        SubscriptionTrialInput,
        SubscriptionTrialInputParam,
    )


@dataclasses.dataclass(kw_only=True)
class CreateCheckoutSession(BaseModel):
    """A hosted checkout of a plan to create, its purchase named as `POST /subscriptions` names it."""

    customer: str
    """The customer's id, or its external id."""

    plan: str
    """The plan, by code or id."""

    add_ons: t.Sequence[AddOnPurchase | AddOnPurchaseParam] | None = None
    """Add-ons bought with it, 100 at most."""

    billing_day_anchor: int | None | Unset = UNSET
    """The day of the month periods start on, 1 to 31; the start date's when left out."""

    cancel_url: str | None | Unset = UNSET
    """Absolute http(s) URL offered to the customer to leave without paying."""

    charges: CreateCharges | CreateChargesParam | None = None
    """How its charges differ from its plan's: prices overridden, charges added or left out."""

    coupons: list[str] | None = None
    """Coupons, by id (`cou_…`) or code, 20 at most, each checked at `/coupons/*` and redeemed
    when it is paid."""

    currency: str | None | Unset = UNSET
    """What it is sold in (ISO 4217): its customer's, another refused (no need to send it). A
    customer without one buys in the one sent, required unless the plan bills nothing, and
    takes it on with the session."""

    end_date: date | None | Unset = UNSET
    """The day the subscription stops renewing; it renews until cancelled when left out."""

    expires_in_hours: int | None | Unset = UNSET
    """Hours before it expires, 1 to 8760: 1 by default, 0 for never."""

    invoicing: InvoicingInput | InvoicingInputParam | None = None
    """How the subscription it creates is invoiced."""

    levels: dict[str, Decimal] | None = None
    """The level of each usage-levels charge, by product code, as the usage it includes."""

    metadata: dict[str, t.Any] | None | Unset = UNSET
    """The integrator's own key-value data, kept with the session and read back as sent."""

    offer: SubscriptionOfferInput | SubscriptionOfferInputParam | None | Unset = UNSET
    """What the subscription it creates is given beside its plan: its trial and grants. Left
    out, the plan's start offer, nothing when the customer already had it; `plan` or a
    catalog offer the customer already had is refused (`already_redeemed`)."""

    option: str | None | Unset = UNSET
    """The option's alias; the first the currency sells when left out."""

    quantities: dict[str, Decimal] | None = None
    """The starting count of each managed quantity its seat charges count, by code."""

    resource: ResourceName | ResourceNameParam | None | Unset = UNSET
    """A stored resource of the customer the subscription is for, `{"id": …}` or
    `{"type": …, "key": …}`; the whole customer when left out."""

    start_date: date | None | Unset = UNSET
    """When billing starts, today or later; the day it is paid when left out or passed by then."""

    success_url: str | None | Unset = UNSET
    """Absolute http(s) URL the customer is sent to once paid, `checkout_session_id` appended."""

    trial: SubscriptionTrialInput | SubscriptionTrialInputParam | None | Unset = UNSET
    """A trial in place of the chosen offer's: none, or one of its own terms. Left out, the
    chosen offer's."""

    version: int | None | Unset = UNSET
    """A published version's number; the active one when left out."""


class _CreateCheckoutSessionParamRequired(t.TypedDict):
    customer: str
    """The customer's id, or its external id."""

    plan: str
    """The plan, by code or id."""


class CreateCheckoutSessionParam(_CreateCheckoutSessionParamRequired, total=False):
    """The JSON of :class:`CreateCheckoutSession` as a dict, keyed by its JSON names: methods take either."""

    add_ons: t.Sequence[AddOnPurchase | AddOnPurchaseParam]
    """Add-ons bought with it, 100 at most."""

    billing_day_anchor: int | None
    """The day of the month periods start on, 1 to 31; the start date's when left out."""

    cancel_url: str | None
    """Absolute http(s) URL offered to the customer to leave without paying."""

    charges: CreateCharges | CreateChargesParam
    """How its charges differ from its plan's: prices overridden, charges added or left out."""

    coupons: list[str]
    """Coupons, by id (`cou_…`) or code, 20 at most, each checked at `/coupons/*` and redeemed
    when it is paid."""

    currency: str | None
    """What it is sold in (ISO 4217): its customer's, another refused (no need to send it). A
    customer without one buys in the one sent, required unless the plan bills nothing, and
    takes it on with the session."""

    end_date: date | None
    """The day the subscription stops renewing; it renews until cancelled when left out."""

    expires_in_hours: int | None
    """Hours before it expires, 1 to 8760: 1 by default, 0 for never."""

    invoicing: InvoicingInput | InvoicingInputParam
    """How the subscription it creates is invoiced."""

    levels: dict[str, Decimal]
    """The level of each usage-levels charge, by product code, as the usage it includes."""

    metadata: dict[str, t.Any] | None
    """The integrator's own key-value data, kept with the session and read back as sent."""

    offer: SubscriptionOfferInput | SubscriptionOfferInputParam | None
    """What the subscription it creates is given beside its plan: its trial and grants. Left
    out, the plan's start offer, nothing when the customer already had it; `plan` or a
    catalog offer the customer already had is refused (`already_redeemed`)."""

    option: str | None
    """The option's alias; the first the currency sells when left out."""

    quantities: dict[str, Decimal]
    """The starting count of each managed quantity its seat charges count, by code."""

    resource: ResourceName | ResourceNameParam | None
    """A stored resource of the customer the subscription is for, `{"id": …}` or
    `{"type": …, "key": …}`; the whole customer when left out."""

    start_date: date | None
    """When billing starts, today or later; the day it is paid when left out or passed by then."""

    success_url: str | None
    """Absolute http(s) URL the customer is sent to once paid, `checkout_session_id` appended."""

    trial: SubscriptionTrialInput | SubscriptionTrialInputParam | None
    """A trial in place of the chosen offer's: none, or one of its own terms. Left out, the
    chosen offer's."""

    version: int | None
    """A published version's number; the active one when left out."""
