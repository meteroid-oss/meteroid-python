# this file is @generated
from __future__ import annotations

import dataclasses

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class CancellationReason(BaseModel):
    """A reason to offer the customer, in the tenant's order."""

    id: str

    label: str
