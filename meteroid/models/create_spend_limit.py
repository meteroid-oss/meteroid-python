# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .spend_limit_action import SpendLimitAction, SpendLimitActionLiteral
    from .spend_limit_set_by import SpendLimitSetBy, SpendLimitSetByLiteral


@dataclasses.dataclass(kw_only=True)
class CreateSpendLimit(BaseModel):
    """A spend limit to set on the customer."""

    amount: int
    """In minor units of the currency."""

    currency: str
    """An ISO 4217 currency the customer is billed in. A customer has one live limit per
    currency set by you, and one set by the customer."""

    action: SpendLimitAction | SpendLimitActionLiteral | str | None | Unset = UNSET
    """`notify` when left out."""

    notify_customer: bool | None | Unset = UNSET
    """Whether the customer receives its alerts by email; by default, only for a limit
    `set_by` the customer."""

    set_by: SpendLimitSetBy | SpendLimitSetByLiteral | str | None | Unset = UNSET
    """`tenant` when left out; `customer` sets it on the customer's behalf, as if from the
    portal, so they can change it there."""

    threshold_percents: list[str] | None | Unset = UNSET
    """Whole percents of the amount (1 to 1000, at most 10); 50, 80 and 100 when left out.
    Reaching the amount always sends an alert."""


class _CreateSpendLimitParamRequired(t.TypedDict):
    amount: int
    """In minor units of the currency."""

    currency: str
    """An ISO 4217 currency the customer is billed in. A customer has one live limit per
    currency set by you, and one set by the customer."""


class CreateSpendLimitParam(_CreateSpendLimitParamRequired, total=False):
    """The JSON of :class:`CreateSpendLimit` as a dict, keyed by its JSON names: methods take either."""

    action: SpendLimitAction | SpendLimitActionLiteral | str | None
    """`notify` when left out."""

    notify_customer: bool | None
    """Whether the customer receives its alerts by email; by default, only for a limit
    `set_by` the customer."""

    set_by: SpendLimitSetBy | SpendLimitSetByLiteral | str | None
    """`tenant` when left out; `customer` sets it on the customer's behalf, as if from the
    portal, so they can change it there."""

    threshold_percents: list[str] | None
    """Whole percents of the amount (1 to 1000, at most 10); 50, 80 and 100 when left out.
    Reaching the amount always sends an alert."""
