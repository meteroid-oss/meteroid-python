# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .usage_pricing_model import UsagePricingModel


@dataclasses.dataclass(kw_only=True)
class SlotFee(BaseModel):
    """The `SlotFee` object."""

    initial_slots: int

    type: t.Literal["SLOT"] = "SLOT"

    unit: str

    unit_rate: Decimal
    """The price of each seat, or of the first tier or package when `model` prices the count."""

    max_slots: int | None = None

    min_slots: int | None = None

    model: UsagePricingModel | None = None
    """Tiered, volume or package pricing of the seat count; per seat at `unit_rate` when absent."""
