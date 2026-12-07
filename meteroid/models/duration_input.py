# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .days_duration import DaysDuration, DaysDurationParam
from .forever_duration import ForeverDuration, ForeverDurationParam
from .months_duration import MonthsDuration, MonthsDurationParam
from .until_billing_starts_duration import (
    UntilBillingStartsDuration,
    UntilBillingStartsDurationParam,
)

DurationInput: t.TypeAlias = t.Annotated[
    ForeverDuration
    | DaysDuration
    | MonthsDuration
    | UntilBillingStartsDuration
    | UnknownVariant,
    Discriminator(
        "type",
        {
            "forever": ForeverDuration,
            "days": DaysDuration,
            "months": MonthsDuration,
            "until_billing_starts": UntilBillingStartsDuration,
        },
    ),
]
"""How long something lasts, as written: `forever`, `days`, `months` or `until_billing_starts`.
Each use takes some of them.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

DurationInputParam: t.TypeAlias = (
    ForeverDurationParam
    | DaysDurationParam
    | MonthsDurationParam
    | UntilBillingStartsDurationParam
)
"""The JSON of a :data:`DurationInput` variant as a dict, its `type` naming it: methods take either."""
