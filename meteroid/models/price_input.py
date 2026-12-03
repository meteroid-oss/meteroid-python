# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .billing_period_enum import BillingPeriodEnum, BillingPeriodEnumLiteral
    from .pricing import Pricing, PricingParam


@dataclasses.dataclass(kw_only=True)
class PriceInput(BaseModel):
    """The `PriceInput` object."""

    cadence: BillingPeriodEnum | BillingPeriodEnumLiteral

    currency: str

    pricing: Pricing | PricingParam

    type: t.Literal["NEW"] = "NEW"


class PriceInputParam(t.TypedDict):
    """The JSON of :class:`PriceInput` as a dict, keyed by its JSON names: methods take either."""

    cadence: BillingPeriodEnum | BillingPeriodEnumLiteral

    currency: str

    pricing: Pricing | PricingParam

    type: t.Literal["NEW"]
