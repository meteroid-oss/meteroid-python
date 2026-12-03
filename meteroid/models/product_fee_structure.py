# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .capacity_fee_structure import CapacityFeeStructure, CapacityFeeStructureParam
from .credit_fee_structure import CreditFeeStructure, CreditFeeStructureParam
from .extra_recurring_fee_structure import (
    ExtraRecurringFeeStructure,
    ExtraRecurringFeeStructureParam,
)
from .one_time_fee_structure import OneTimeFeeStructure, OneTimeFeeStructureParam
from .rate_fee_structure import RateFeeStructure, RateFeeStructureParam
from .slot_fee_structure import SlotFeeStructure, SlotFeeStructureParam
from .usage_fee_structure import UsageFeeStructure, UsageFeeStructureParam

ProductFeeStructure: t.TypeAlias = t.Annotated[
    RateFeeStructure
    | SlotFeeStructure
    | CapacityFeeStructure
    | UsageFeeStructure
    | ExtraRecurringFeeStructure
    | OneTimeFeeStructure
    | CreditFeeStructure
    | UnknownVariant,
    Discriminator(
        "type",
        {
            "RATE": RateFeeStructure,
            "SLOT": SlotFeeStructure,
            "CAPACITY": CapacityFeeStructure,
            "USAGE": UsageFeeStructure,
            "EXTRA_RECURRING": ExtraRecurringFeeStructure,
            "ONE_TIME": OneTimeFeeStructure,
            "CREDIT": CreditFeeStructure,
        },
    ),
]
"""Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

ProductFeeStructureParam: t.TypeAlias = (
    RateFeeStructureParam
    | SlotFeeStructureParam
    | CapacityFeeStructureParam
    | UsageFeeStructureParam
    | ExtraRecurringFeeStructureParam
    | OneTimeFeeStructureParam
    | CreditFeeStructureParam
)
"""The JSON of a :data:`ProductFeeStructure` variant as a dict, its `type` naming it: methods take either."""
