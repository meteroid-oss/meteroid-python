# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .invoice_id import InvoiceId


@dataclasses.dataclass(kw_only=True)
class DeletedInvoice(BaseModel):
    """The draft invoice `invoice.deleted` is about: it is gone, so only its id is known."""

    id: InvoiceId
