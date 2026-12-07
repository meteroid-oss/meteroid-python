# this file is @generated
from __future__ import annotations

import dataclasses

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class PlanOption(BaseModel):
    """What a buyer picks when buying the version ("Monthly", "Annual", "Startup")."""

    alias: str
    """The handle prices and subscriptions name it by, kept across versions."""

    default: bool
    """Sold when no option is named; always the first, never hidden."""

    hidden: bool
    """Sold when named, never advertised (off the pricing page and the portal)."""

    name: str
    """What a buyer reads, on the pricing page, the portal and invoices."""
