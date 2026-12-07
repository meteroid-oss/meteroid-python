# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date
from decimal import Decimal

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .rollout_contract_cap import RolloutContractCap, RolloutContractCapLiteral
    from .rollout_negotiated_prices import (
        RolloutNegotiatedPrices,
        RolloutNegotiatedPricesLiteral,
    )
    from .rollout_review_default import (
        RolloutReviewDefault,
        RolloutReviewDefaultLiteral,
    )
    from .rollout_sales_led import RolloutSalesLed, RolloutSalesLedLiteral


@dataclasses.dataclass(kw_only=True)
class RolloutSettingsInput(BaseModel):
    """A setting left out takes its default."""

    cap_percent: Decimal | None | Unset = UNSET
    """No cap when left out."""

    contract_cap: (
        RolloutContractCap | RolloutContractCapLiteral | str | None | Unset
    ) = UNSET
    """`contract_uplift` by default."""

    delay_months: int | None | Unset = UNSET
    """6 by default, at most 36."""

    negotiated: (
        RolloutNegotiatedPrices | RolloutNegotiatedPricesLiteral | str | None | Unset
    ) = UNSET
    """`keep_discount` by default."""

    notice_days: int | None | Unset = UNSET
    """30 by default, at most 365."""

    notify: bool | None | Unset = UNSET
    """True by default: customers are told of their change."""

    ramp: bool | None | Unset = UNSET
    """False by default."""

    review_days: int | None | Unset = UNSET
    """14 by default, at most 90."""

    review_default: (
        RolloutReviewDefault | RolloutReviewDefaultLiteral | str | None | Unset
    ) = UNSET
    """`keep` by default."""

    sales_led: RolloutSalesLed | RolloutSalesLedLiteral | str | None | Unset = UNSET
    """`owner_review` by default."""

    shock_percent: int | None | Unset = UNSET
    """Left out, no increase is delayed."""

    start_after: date | None | Unset = UNSET


class RolloutSettingsInputParam(t.TypedDict, total=False):
    """The JSON of :class:`RolloutSettingsInput` as a dict, keyed by its JSON names: methods take either."""

    cap_percent: Decimal | None
    """No cap when left out."""

    contract_cap: RolloutContractCap | RolloutContractCapLiteral | str | None
    """`contract_uplift` by default."""

    delay_months: int | None
    """6 by default, at most 36."""

    negotiated: RolloutNegotiatedPrices | RolloutNegotiatedPricesLiteral | str | None
    """`keep_discount` by default."""

    notice_days: int | None
    """30 by default, at most 365."""

    notify: bool | None
    """True by default: customers are told of their change."""

    ramp: bool | None
    """False by default."""

    review_days: int | None
    """14 by default, at most 90."""

    review_default: RolloutReviewDefault | RolloutReviewDefaultLiteral | str | None
    """`keep` by default."""

    sales_led: RolloutSalesLed | RolloutSalesLedLiteral | str | None
    """`owner_review` by default."""

    shock_percent: int | None
    """Left out, no increase is delayed."""

    start_after: date | None
