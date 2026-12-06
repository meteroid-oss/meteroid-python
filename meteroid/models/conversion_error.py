# this file is @generated
from __future__ import annotations

import dataclasses
from datetime import datetime

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class ConversionError(BaseModel):
    """Why converting the accepted quote into its subscription failed, until it converts."""

    failed_at: datetime

    message: str
