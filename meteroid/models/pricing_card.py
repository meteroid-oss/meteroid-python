# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .after_trial import AfterTrial
    from .card_price import CardPrice
    from .custom_card_price import CustomCardPrice
    from .plan_ref import PlanRef


@dataclasses.dataclass(kw_only=True)
class PricingCard(BaseModel):
    """A plan of the ladder as its card reads."""

    free: bool
    """Its price is 0 with no other item: nothing to pay."""

    hide_price: bool
    """The price is not shown: `price` is none and the card reads "Custom pricing"."""

    highlights: list[str]
    """The lines listed on the card."""

    name: str
    """The plan's name."""

    options: list[str]
    """The aliases of the options the plan sells in the currency."""

    plan: PlanRef
    """The plan, without version or option."""

    popular: bool
    """Highlighted."""

    sales_led: bool
    """Sold by contacting sales."""

    after_trial: AfterTrial | None = None
    """With a trial started today: what is billed each period once it ends, the card's base
    price; none when the price is not shown or has no base."""

    contact_url: str | None = None
    """Where a sales-led card's button leads."""

    cta_label: str | None = None
    """The label of the card's button."""

    cta_url: str | None = None
    """Where a self-serve card's button leads: the product family's sign-up URL or Meteroid's
    hosted checkout, with `plan`, `currency` and `option` (when the plan sells the option
    shown) as query parameters. For a card with `price.levels`, append `capacity`, the
    `included` of the level picked. Append the visitor's `utm_*` parameters too, so the
    purchase is attributed to its campaign. Absent on a sales-led card (see `contact_url`), or
    while the product family has no sign-up URL."""

    custom_price: CustomCardPrice | None = None
    """The price as the operator wrote it, to show in place of `price` (and of "Custom pricing"
    when the price is hidden)."""

    includes_plan_name: str | None = None
    """"Everything in <plan>, plus"."""

    option_note: str | None = None
    """Under the price when the plan does not sell the option shown ("Billed monthly")."""

    price: CardPrice | None = None
    """Absent when the plan is not sold in the currency, or its price is hidden."""

    tagline: str | None = None
    """The plan's listing tagline."""

    trial_days: int | None = None
    """The trial's length in days, when the plan has one."""
