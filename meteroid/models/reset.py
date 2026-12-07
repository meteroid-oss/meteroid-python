# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .billing_cycle_reset import BillingCycleReset, BillingCycleResetParam
from .calendar_reset import CalendarReset, CalendarResetParam
from .fixed_window_reset import FixedWindowReset, FixedWindowResetParam
from .never_reset import NeverReset, NeverResetParam
from .sliding_window_reset import SlidingWindowReset, SlidingWindowResetParam

Reset: t.TypeAlias = t.Annotated[
    BillingCycleReset
    | NeverReset
    | CalendarReset
    | FixedWindowReset
    | SlidingWindowReset
    | UnknownVariant,
    Discriminator(
        "type",
        {
            "billing_cycle": BillingCycleReset,
            "never": NeverReset,
            "calendar": CalendarReset,
            "fixed_window": FixedWindowReset,
            "sliding_window": SlidingWindowReset,
        },
    ),
]
"""When the usage counted against a limit starts again from zero.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

ResetParam: t.TypeAlias = (
    BillingCycleResetParam
    | NeverResetParam
    | CalendarResetParam
    | FixedWindowResetParam
    | SlidingWindowResetParam
)
"""The JSON of a :data:`Reset` variant as a dict, its `type` naming it: methods take either."""
