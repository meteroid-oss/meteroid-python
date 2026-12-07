# this file is @generated
from __future__ import annotations

import dataclasses

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class Listing(BaseModel):
    """How the plan reads on its product family's pricing page and self-serve ladder. Live, never
    versioned."""

    hide_price: bool
    """A sales-led plan's price stays off the page."""

    popular: bool
    """Highlighted on the pricing page."""

    sales_led: bool
    """Sold by contacting sales: on the page, never self-serve."""

    unlisted: bool
    """Left off pricing pages; still on the self-serve ladder, so its subscribers change plans as
    before."""

    contact_url: str | None = None
    """Where a sales-led plan's button leads."""

    cta_label: str | None = None
    """The label of the plan's button on the pricing page; none: the page's default."""

    self_serve_rank: int | None = None
    """Its rung on the self-serve ladder (1 first), the family's pricing page; none: not offered
    self-serve, nor on the page."""

    tagline: str | None = None
    """A line under the plan's name on the pricing page."""
