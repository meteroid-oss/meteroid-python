# this file is @generated
from __future__ import annotations

import dataclasses
from datetime import datetime

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class OnboardingLink(BaseModel):
    """A one-time link the account's owner onboards with, until it expires or a newer one is made."""

    expires_at: datetime
    """It stops working then, or earlier once used or replaced by a newer link."""

    url: str
    """The onboarding page, a bearer credential: send it to the account's owner only."""
