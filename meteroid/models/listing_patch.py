# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class ListingPatch(BaseModel):
    """A merge patch of the listing: a field left out is unchanged, `null` clears it."""

    contact_url: str | None | Unset = UNSET
    """Where a sales-led plan's button leads."""

    cta_label: str | None | Unset = UNSET
    """The label of the plan's button on the pricing page."""

    hide_price: bool | None | Unset = UNSET
    """A sales-led plan's price stays off the page."""

    popular: bool | None | Unset = UNSET
    """Highlighted on the pricing page."""

    sales_led: bool | None | Unset = UNSET
    """Sold by contacting sales: on the page, never self-serve."""

    self_serve_rank: int | None | Unset = UNSET
    """Its rung on the self-serve ladder, 1 or more; `null` takes it off the ladder."""

    tagline: str | None | Unset = UNSET
    """A line under the plan's name on the pricing page."""

    unlisted: bool | None | Unset = UNSET
    """Left off pricing pages; still on the self-serve ladder, so its subscribers change plans as
    before."""


class ListingPatchParam(t.TypedDict, total=False):
    """The JSON of :class:`ListingPatch` as a dict, keyed by its JSON names: methods take either."""

    contact_url: str | None
    """Where a sales-led plan's button leads."""

    cta_label: str | None
    """The label of the plan's button on the pricing page."""

    hide_price: bool | None
    """A sales-led plan's price stays off the page."""

    popular: bool | None
    """Highlighted on the pricing page."""

    sales_led: bool | None
    """Sold by contacting sales: on the page, never self-serve."""

    self_serve_rank: int | None
    """Its rung on the self-serve ladder, 1 or more; `null` takes it off the ladder."""

    tagline: str | None
    """A line under the plan's name on the pricing page."""

    unlisted: bool | None
    """Left off pricing pages; still on the self-serve ladder, so its subscribers change plans as
    before."""
