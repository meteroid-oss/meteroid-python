# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .credit_unit_id import CreditUnitId


@dataclasses.dataclass(kw_only=True)
class CreditUnitRef(BaseModel):
    """A credit unit named by another resource."""

    code: str
    """Its code; its id when the code cannot be read."""

    id: CreditUnitId
    """Its id."""
