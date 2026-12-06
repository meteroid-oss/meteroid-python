# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .spend_limit_action import SpendLimitAction, SpendLimitActionLiteral


@dataclasses.dataclass(kw_only=True)
class UpdateSpendLimit(BaseModel):
    """A merge patch of the amount, the thresholds, the action or `notify_customer`; the currency
    and `set_by` are fixed at creation. No field can be removed (`null`)."""

    action: SpendLimitAction | SpendLimitActionLiteral | str | None | Unset = UNSET

    amount: int | None | Unset = UNSET
    """In minor units of the limit's currency."""

    expected_version: int | None | Unset = UNSET
    """Required: the `version` you read. A limit changed since (by the customer, from the
    portal) is refused with 409."""

    notify_customer: bool | None | Unset = UNSET

    threshold_percents: list[str] | None | Unset = UNSET
    """Whole percents of the amount (1 to 1000, at most 10), replacing the list."""


class UpdateSpendLimitParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdateSpendLimit` as a dict, keyed by its JSON names: methods take either."""

    action: SpendLimitAction | SpendLimitActionLiteral | str | None

    amount: int | None
    """In minor units of the limit's currency."""

    expected_version: int | None
    """Required: the `version` you read. A limit changed since (by the customer, from the
    portal) is refused with 409."""

    notify_customer: bool | None

    threshold_percents: list[str] | None
    """Whole percents of the amount (1 to 1000, at most 10), replacing the list."""
