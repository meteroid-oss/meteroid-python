# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .billing_cycle_reset_period import (
    BillingCycleResetPeriod,
    BillingCycleResetPeriodParam,
)
from .calendar_reset_period import CalendarResetPeriod, CalendarResetPeriodParam
from .fixed_window_reset_period import (
    FixedWindowResetPeriod,
    FixedWindowResetPeriodParam,
)
from .never_reset_period import NeverResetPeriod, NeverResetPeriodParam
from .sliding_window_reset_period import (
    SlidingWindowResetPeriod,
    SlidingWindowResetPeriodParam,
)

ResetPeriod: t.TypeAlias = t.Annotated[
    BillingCycleResetPeriod
    | CalendarResetPeriod
    | FixedWindowResetPeriod
    | SlidingWindowResetPeriod
    | NeverResetPeriod
    | UnknownVariant,
    Discriminator(
        "type",
        {
            "BILLING_CYCLE": BillingCycleResetPeriod,
            "CALENDAR": CalendarResetPeriod,
            "FIXED_WINDOW": FixedWindowResetPeriod,
            "SLIDING_WINDOW": SlidingWindowResetPeriod,
            "NEVER": NeverResetPeriod,
        },
    ),
]
"""Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

ResetPeriodParam: t.TypeAlias = (
    BillingCycleResetPeriodParam
    | CalendarResetPeriodParam
    | FixedWindowResetPeriodParam
    | SlidingWindowResetPeriodParam
    | NeverResetPeriodParam
)
"""The JSON of a :data:`ResetPeriod` variant as a dict, its `type` naming it: methods take either."""
