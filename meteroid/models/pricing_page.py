# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .page_option import PageOption
    from .pricing_card import PricingCard
    from .product_family_ref import ProductFamilyRef


@dataclasses.dataclass(kw_only=True)
class PricingPage(BaseModel):
    """A product family's pricing page: its self-serve ladder, one card per plan, priced in one
    currency and one option."""

    cards: list[PricingCard]
    """One per plan of the ladder sold in the currency or by contacting sales, in ladder order;
    none for an unlisted plan (`listing.unlisted`)."""

    currencies: list[str]
    """The currencies a visitor switches between: those the ladder is sold in."""

    currency: str
    """The currency the page is priced in (ISO 4217)."""

    family: ProductFamilyRef
    """The product family."""

    name: str
    """The product family's name."""

    options: list[PageOption]
    """The options a visitor switches between."""

    option: str | None = None
    """The alias of the option shown; none when no plan is sold in the currency."""
