# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .auto_top_up_input import AutoTopUpInput, AutoTopUpInputParam
    from .usage_at_zero import UsageAtZero, UsageAtZeroLiteral


@dataclasses.dataclass(kw_only=True)
class UpdateWallet(BaseModel):
    """A merge patch of a wallet's settings: a field left out is unchanged. `null` clears the
    thresholds, turns automatic top-up off (removing its terms) and returns the customer to the
    unit's list price; an `auto_top_up` object replaces the terms whole."""

    auto_top_up: AutoTopUpInput | AutoTopUpInputParam | None | Unset = UNSET
    """The terms of its automatic top-up, replaced whole; `null` turns it off and removes them."""

    low_balance_thresholds: list[int] | None | Unset = UNSET
    """Ascending, distinct, non-negative, at most 5."""

    unit_price: Decimal | None | Unset = UNSET
    """Credit unit wallets: a decimal string, in major units of the customer's currency."""

    usage_at_zero: UsageAtZero | UsageAtZeroLiteral | str | None | Unset = UNSET
    """What the customer's usage does once the credit runs out."""


class UpdateWalletParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdateWallet` as a dict, keyed by its JSON names: methods take either."""

    auto_top_up: AutoTopUpInput | AutoTopUpInputParam | None
    """The terms of its automatic top-up, replaced whole; `null` turns it off and removes them."""

    low_balance_thresholds: list[int] | None
    """Ascending, distinct, non-negative, at most 5."""

    unit_price: Decimal | None
    """Credit unit wallets: a decimal string, in major units of the customer's currency."""

    usage_at_zero: UsageAtZero | UsageAtZeroLiteral | str | None
    """What the customer's usage does once the credit runs out."""
