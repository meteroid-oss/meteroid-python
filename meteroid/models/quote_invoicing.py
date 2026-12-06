# this file is @generated
from __future__ import annotations

import dataclasses

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class QuoteInvoicing(BaseModel):
    """How the subscription it converts to is invoiced."""

    auto_finalize: bool

    charge_automatically: bool

    net_terms: int

    memo: str | None = None

    purchase_order: str | None = None
