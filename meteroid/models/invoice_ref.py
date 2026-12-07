# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .invoice_id import InvoiceId


@dataclasses.dataclass(kw_only=True)
class InvoiceRef(BaseModel):
    """An invoice named by another resource."""

    id: InvoiceId
    """The invoice's id."""

    number: str
    """Its invoice number."""
