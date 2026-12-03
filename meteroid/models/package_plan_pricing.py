# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class PackagePlanPricing(BaseModel):
    """The `PackagePlanPricing` object."""

    block_size: int

    rate: Decimal

    type: t.Literal["PACKAGE"] = "PACKAGE"


class PackagePlanPricingParam(t.TypedDict):
    """The JSON of :class:`PackagePlanPricing` as a dict, keyed by its JSON names: methods take either."""

    block_size: int

    rate: Decimal

    type: t.Literal["PACKAGE"]
