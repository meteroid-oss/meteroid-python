# this file is @generated
from __future__ import annotations

import dataclasses

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class RetentionSettings(BaseModel):
    """Whether the cancel flow runs, and how long a customer offered to stay waits for another offer."""

    enabled: bool
    """The flow runs for a cancelling subscription; `false`: it is cancelled directly."""

    offer_cooldown_days: int
    """Days after a customer was offered to stay before they may be offered again, 0 to 3650."""
