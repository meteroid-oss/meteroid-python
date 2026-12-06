# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .days_duration import DaysDuration
from .forever_duration import ForeverDuration
from .invoices_duration import InvoicesDuration
from .months_duration import MonthsDuration
from .until_billing_starts_duration import UntilBillingStartsDuration

Duration: t.TypeAlias = t.Annotated[
    ForeverDuration
    | DaysDuration
    | MonthsDuration
    | UntilBillingStartsDuration
    | InvoicesDuration
    | UnknownVariant,
    Discriminator(
        "type",
        {
            "forever": ForeverDuration,
            "days": DaysDuration,
            "months": MonthsDuration,
            "until_billing_starts": UntilBillingStartsDuration,
            "invoices": InvoicesDuration,
        },
    ),
]
"""How long something lasts from where it counts: `forever`, `days`, `months`,
`until_billing_starts`, or the first `invoices` (coupons made before durations in months).

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""
