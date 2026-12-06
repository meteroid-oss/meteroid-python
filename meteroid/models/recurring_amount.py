# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .cadence import Cadence


@dataclasses.dataclass(kw_only=True)
class RecurringAmount(BaseModel):
    """The recurring fees billed on one cadence."""

    amount: int
    """In minor units of the currency."""

    cadence: Cadence
    """How often it is billed."""
