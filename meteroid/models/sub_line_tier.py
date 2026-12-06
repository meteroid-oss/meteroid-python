# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .tier_mode import TierMode


@dataclasses.dataclass(kw_only=True)
class SubLineTier(BaseModel):
    """The tier a subline prices."""

    first_unit: int
    """The unit the tier starts at."""

    mode: TierMode
    """How the price reads its tiers."""

    flat_cap: Decimal | None = None
    """The most the tier bills, its flat fee included, in the currency's major unit."""

    flat_fee: Decimal | None = None
    """The tier's flat fee, billed once the quantity reaches it, in the currency's major unit."""

    last_unit: int | None = None
    """Absent for the last tier, which has no upper end."""
