# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .billing import Billing, BillingLiteral
    from .recurrence import Recurrence, RecurrenceLiteral


@dataclasses.dataclass(kw_only=True)
class Timing(BaseModel):
    """When a charge bills. Left out of a request, a metered charge bills recurring in arrears
    (in advance when priced in levels), any other recurring in advance."""

    billing: Billing
    """At the start of the period, or at its end. A one-time charge, seats and usage levels
    bill in advance; other usage in arrears."""

    recurrence: Recurrence
    """Each period, or once."""


class TimingParam(t.TypedDict):
    """The JSON of :class:`Timing` as a dict, keyed by its JSON names: methods take either."""

    billing: Billing | BillingLiteral | str
    """At the start of the period, or at its end. A one-time charge, seats and usage levels
    bill in advance; other usage in arrears."""

    recurrence: Recurrence | RecurrenceLiteral | str
    """Each period, or once."""
