# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .capacity_plan_fee import CapacityPlanFee, CapacityPlanFeeParam
from .credit_plan_fee import CreditPlanFee, CreditPlanFeeParam
from .extra_recurring_plan_fee import ExtraRecurringPlanFee, ExtraRecurringPlanFeeParam
from .one_time_plan_fee import OneTimePlanFee, OneTimePlanFeeParam
from .rate_plan_fee import RatePlanFee, RatePlanFeeParam
from .slot_plan_fee import SlotPlanFee, SlotPlanFeeParam
from .usage_plan_fee import UsagePlanFee, UsagePlanFeeParam

Fee: t.TypeAlias = t.Annotated[
    RatePlanFee
    | SlotPlanFee
    | CapacityPlanFee
    | UsagePlanFee
    | ExtraRecurringPlanFee
    | OneTimePlanFee
    | CreditPlanFee
    | UnknownVariant,
    Discriminator(
        "type",
        {
            "RATE": RatePlanFee,
            "SLOT": SlotPlanFee,
            "CAPACITY": CapacityPlanFee,
            "USAGE": UsagePlanFee,
            "EXTRA_RECURRING": ExtraRecurringPlanFee,
            "ONE_TIME": OneTimePlanFee,
            "CREDIT": CreditPlanFee,
        },
    ),
]
"""Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

FeeParam: t.TypeAlias = (
    RatePlanFeeParam
    | SlotPlanFeeParam
    | CapacityPlanFeeParam
    | UsagePlanFeeParam
    | ExtraRecurringPlanFeeParam
    | OneTimePlanFeeParam
    | CreditPlanFeeParam
)
"""The JSON of a :data:`Fee` variant as a dict, its `type` naming it: methods take either."""
