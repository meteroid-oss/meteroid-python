# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class BillingCycleResetPeriod(BaseModel):
    """Resets each time your subscription renews — anchored to your billing cycle."""

    type: t.Literal["BILLING_CYCLE"] = "BILLING_CYCLE"


class BillingCycleResetPeriodParam(t.TypedDict):
    """The JSON of :class:`BillingCycleResetPeriod` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["BILLING_CYCLE"]
