# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .credit_overage_price import CreditOveragePrice, CreditOveragePriceParam
    from .granted_credit_amount import GrantedCreditAmount, GrantedCreditAmountParam


@dataclasses.dataclass(kw_only=True)
class GrantedCredits(BaseModel):
    """What a plan version's or an add-on's credit charges grant of a limit's credit unit. Read
    only: the credits are written on the charges."""

    unit: str
    """The credit unit, by code."""

    once: GrantedCreditAmount | None = None
    """Those granted once, on the subscription's first invoice; absent without one."""

    overage_prices: list[CreditOveragePrice] | None = None
    """A plan version's, when the feature allows overage: one per currency its usage in the
    unit is priced in."""

    per_cycle: GrantedCreditAmount | None = None
    """Included credits and credit packs granted every billing period; absent without one."""


class _GrantedCreditsParamRequired(t.TypedDict):
    unit: str
    """The credit unit, by code."""


class GrantedCreditsParam(_GrantedCreditsParamRequired, total=False):
    """The JSON of :class:`GrantedCredits` as a dict, keyed by its JSON names: methods take either."""

    once: GrantedCreditAmount | GrantedCreditAmountParam | None
    """Those granted once, on the subscription's first invoice; absent without one."""

    overage_prices: t.Sequence[CreditOveragePrice | CreditOveragePriceParam]
    """A plan version's, when the feature allows overage: one per currency its usage in the
    unit is priced in."""

    per_cycle: GrantedCreditAmount | GrantedCreditAmountParam | None
    """Included credits and credit packs granted every billing period; absent without one."""
