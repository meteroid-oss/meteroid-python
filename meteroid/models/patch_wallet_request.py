# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .auto_top_up_write_request import (
        AutoTopUpWriteRequest,
        AutoTopUpWriteRequestParam,
    )
    from .usage_at_zero import UsageAtZero, UsageAtZeroLiteral


@dataclasses.dataclass(kw_only=True)
class PatchWalletRequest(BaseModel):
    """Partial update of a wallet's configuration: omit a field to leave it unchanged."""

    auto_top_up: AutoTopUpWriteRequest | AutoTopUpWriteRequestParam | None | Unset = (
        UNSET
    )
    """Omit to leave the automatic top-up unchanged; `null` turns it off and removes its terms and
    the customer's confirmation; an object replaces the terms. Sending the stored terms
    unchanged changes nothing: a stopped rule stays stopped. Terms the customer confirmed in
    their portal and that this request changes stop until the customer confirms them again.
    Terms you created run as sent, and changing them lifts a stop caused by failed or reversed
    payments; otherwise such a stop lifts when the customer confirms the terms in their portal.
    Terms sent after a `null` are yours: an earlier confirmation does not carry over. Terms
    that turn automatic top-up on, or change what it charges, without the customer's
    confirmation need `customer_consent_attested`."""

    low_balance_thresholds: list[int] | None | Unset = UNSET
    """Ascending, distinct, at most 5, non-negative. Omit to leave unchanged; an empty list
    clears every threshold."""

    unit_price: str | None | Unset = UNSET
    """Credit unit wallets: the price this customer agreed for one credit, in major units of the
    customer's currency, as a decimal string (positive, at most 12 decimal places). Purchases
    and automatic top-ups default to it instead of the list price. Omit to leave it unchanged;
    `null` returns the customer to the list price. A change applies to purchases quoted after
    it. An automatic top-up keeps running at the new price when it is at or below the price
    its terms were authorized at, and stops until they are confirmed again when it is above."""

    usage_at_zero: UsageAtZero | UsageAtZeroLiteral | None | Unset = UNSET
    """See `Wallet.usage_at_zero`. Omit to leave unchanged."""


class PatchWalletRequestParam(t.TypedDict, total=False):
    """The JSON of :class:`PatchWalletRequest` as a dict, keyed by its JSON names: methods take either."""

    auto_top_up: AutoTopUpWriteRequest | AutoTopUpWriteRequestParam | None
    """Omit to leave the automatic top-up unchanged; `null` turns it off and removes its terms and
    the customer's confirmation; an object replaces the terms. Sending the stored terms
    unchanged changes nothing: a stopped rule stays stopped. Terms the customer confirmed in
    their portal and that this request changes stop until the customer confirms them again.
    Terms you created run as sent, and changing them lifts a stop caused by failed or reversed
    payments; otherwise such a stop lifts when the customer confirms the terms in their portal.
    Terms sent after a `null` are yours: an earlier confirmation does not carry over. Terms
    that turn automatic top-up on, or change what it charges, without the customer's
    confirmation need `customer_consent_attested`."""

    low_balance_thresholds: list[int] | None
    """Ascending, distinct, at most 5, non-negative. Omit to leave unchanged; an empty list
    clears every threshold."""

    unit_price: str | None
    """Credit unit wallets: the price this customer agreed for one credit, in major units of the
    customer's currency, as a decimal string (positive, at most 12 decimal places). Purchases
    and automatic top-ups default to it instead of the list price. Omit to leave it unchanged;
    `null` returns the customer to the list price. A change applies to purchases quoted after
    it. An automatic top-up keeps running at the new price when it is at or below the price
    its terms were authorized at, and stops until they are confirmed again when it is above."""

    usage_at_zero: UsageAtZero | UsageAtZeroLiteral | None
    """See `Wallet.usage_at_zero`. Omit to leave unchanged."""
