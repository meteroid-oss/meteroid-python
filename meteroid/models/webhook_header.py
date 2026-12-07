# this file is @generated
from __future__ import annotations

import dataclasses

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class WebhookHeader(BaseModel):
    """A header sent with every delivery. A sensitive one never reads its value back: `set` says
    whether it has one."""

    name: str
    """The header's name, as sent."""

    sensitive: bool
    """Write-only: its value is stored encrypted and never read back."""

    set: bool
    """Whether it has a value. A sensitive header without one keeps the endpoint from being
    enabled (`needs_setup`)."""

    value: str | None = None
    """Its value; absent on a sensitive header."""
