# this file is @generated
from __future__ import annotations

import dataclasses

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class LitellmRejection(BaseModel):
    """A payload not billed."""

    index: int
    """Its position in the batch."""

    message: str
