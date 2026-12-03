# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .usage_pricing_model import UsagePricingModel, UsagePricingModelParam


@dataclasses.dataclass(kw_only=True)
class UsagePricing(BaseModel):
    """The `UsagePricing` object."""

    model: UsagePricingModel | UsagePricingModelParam

    type: t.Literal["USAGE"] = "USAGE"


class UsagePricingParam(t.TypedDict):
    """The JSON of :class:`UsagePricing` as a dict, keyed by its JSON names: methods take either."""

    model: UsagePricingModel | UsagePricingModelParam

    type: t.Literal["USAGE"]
