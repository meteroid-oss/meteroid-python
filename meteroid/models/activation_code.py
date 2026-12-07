# this file is @generated
from __future__ import annotations

import dataclasses

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class ActivationCode(BaseModel):
    """A license's activation code, a credential: the installation activates the license with it."""

    activation_code: str
    """Online: the one-time code the customer enters in their installation. Ephemeral: the
    reusable code."""
