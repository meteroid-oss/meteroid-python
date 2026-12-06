# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .applies_to import AppliesTo, AppliesToLiteral
    from .cost_input import CostInput, CostInputParam
    from .grant_type import GrantType, GrantTypeLiteral


@dataclasses.dataclass(kw_only=True)
class CreateCreditGrant(BaseModel):
    """Credit granted without charging or invoicing."""

    amount: int
    """Positive, in minor units of the currency, or of `credit_unit`."""

    type: GrantType | GrantTypeLiteral | str
    """`promotional` gives credit; `paid` records credit the customer paid for outside of
    Meteroid (nothing is charged nor invoiced). Sell credit with a top-up."""

    applies_to: AppliesTo | AppliesToLiteral | str | None = None
    """What the credit pays; `all` by default."""

    cost: CostInput | CostInputParam | None | Unset = UNSET
    """Required for paid credit in a credit unit. Paid currency credit costing less than its
    amount is granted as paid for the cost and promotional for the rest (`bonus_grant`)."""

    credit_unit: str | None | Unset = UNSET
    """A credit unit (its code) instead of a currency; its credit pays any charge."""

    currency: str | None | Unset = UNSET
    """The customer's currency when left out (and no `credit_unit`)."""

    expires_at: datetime | None | Unset = UNSET
    """Unspent credit lapses then; never when left out."""

    priority: int | None | Unset = UNSET
    """100 by default; lower is drawn first."""

    products: list[str] | None | Unset = UNSET
    """Only these products' charges, by code or id; every product when left out."""

    reason: str | None | Unset = UNSET
    """Shown on the credit ledger."""

    reference: str | None | Unset = UNSET
    """Your own reference; required for paid credit costing more than zero when the customer's
    invoicing entity is French (the invoice or receipt of its payment)."""

    subscription: str | None | Unset = UNSET
    """The subscription it belongs to, by id or external id: it pays only that subscription's
    charges, and lapses when it ends."""


class _CreateCreditGrantParamRequired(t.TypedDict):
    amount: int
    """Positive, in minor units of the currency, or of `credit_unit`."""

    type: GrantType | GrantTypeLiteral | str
    """`promotional` gives credit; `paid` records credit the customer paid for outside of
    Meteroid (nothing is charged nor invoiced). Sell credit with a top-up."""


class CreateCreditGrantParam(_CreateCreditGrantParamRequired, total=False):
    """The JSON of :class:`CreateCreditGrant` as a dict, keyed by its JSON names: methods take either."""

    applies_to: AppliesTo | AppliesToLiteral | str
    """What the credit pays; `all` by default."""

    cost: CostInput | CostInputParam | None
    """Required for paid credit in a credit unit. Paid currency credit costing less than its
    amount is granted as paid for the cost and promotional for the rest (`bonus_grant`)."""

    credit_unit: str | None
    """A credit unit (its code) instead of a currency; its credit pays any charge."""

    currency: str | None
    """The customer's currency when left out (and no `credit_unit`)."""

    expires_at: datetime | None
    """Unspent credit lapses then; never when left out."""

    priority: int | None
    """100 by default; lower is drawn first."""

    products: list[str] | None
    """Only these products' charges, by code or id; every product when left out."""

    reason: str | None
    """Shown on the credit ledger."""

    reference: str | None
    """Your own reference; required for paid credit costing more than zero when the customer's
    invoicing entity is French (the invoice or receipt of its payment)."""

    subscription: str | None
    """The subscription it belongs to, by id or external id: it pays only that subscription's
    charges, and lapses when it ends."""
