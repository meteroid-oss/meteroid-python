# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class CheckCoupon(BaseModel):
    """What a code is checked for. With `subscription`, its redemption on that running subscription;
    else with `plan`, a new subscription's; else the code alone, and the customer's when named."""

    add_ons: list[str] | None = None
    """The add-ons bought with it, by code or id."""

    currency: str | None | Unset = UNSET
    """ISO 4217; with `plan`, the currency the subscription would be sold in when left out."""

    customer: str | None | Unset = UNSET
    """The customer redeeming it, by id or external id: its eligibility and its past
    redemptions are checked."""

    option: str | None | Unset = UNSET
    """With `plan`: the option sold, by alias."""

    plan: str | None | Unset = UNSET
    """The plan of a new subscription, by code or id."""

    subscription: str | None | Unset = UNSET
    """A running subscription it would be redeemed on, by id or external id; its customer,
    plan, currency and add-ons are the subscription's."""

    version: int | None | Unset = UNSET
    """With `plan`: a published version's number; the active one when left out."""


class CheckCouponParam(t.TypedDict, total=False):
    """The JSON of :class:`CheckCoupon` as a dict, keyed by its JSON names: methods take either."""

    add_ons: list[str]
    """The add-ons bought with it, by code or id."""

    currency: str | None
    """ISO 4217; with `plan`, the currency the subscription would be sold in when left out."""

    customer: str | None
    """The customer redeeming it, by id or external id: its eligibility and its past
    redemptions are checked."""

    option: str | None
    """With `plan`: the option sold, by alias."""

    plan: str | None
    """The plan of a new subscription, by code or id."""

    subscription: str | None
    """A running subscription it would be redeemed on, by id or external id; its customer,
    plan, currency and add-ons are the subscription's."""

    version: int | None
    """With `plan`: a published version's number; the active one when left out."""
