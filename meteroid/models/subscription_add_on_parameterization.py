# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .billing_period_enum import BillingPeriodEnum, BillingPeriodEnumLiteral


@dataclasses.dataclass(kw_only=True)
class SubscriptionAddOnParameterization(BaseModel):
    """The `SubscriptionAddOnParameterization` object."""

    type: t.Literal["PARAMETERIZATION"] = "PARAMETERIZATION"

    billing_period: BillingPeriodEnum | BillingPeriodEnumLiteral | None | Unset = UNSET

    committed_capacity: int | None | Unset = UNSET

    initial_slot_count: int | None | Unset = UNSET


class _SubscriptionAddOnParameterizationParamRequired(t.TypedDict):
    type: t.Literal["PARAMETERIZATION"]


class SubscriptionAddOnParameterizationParam(
    _SubscriptionAddOnParameterizationParamRequired, total=False
):
    """The JSON of :class:`SubscriptionAddOnParameterization` as a dict, keyed by its JSON names: methods take either."""

    billing_period: BillingPeriodEnum | BillingPeriodEnumLiteral | None

    committed_capacity: int | None

    initial_slot_count: int | None
