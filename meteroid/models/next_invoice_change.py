# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .money import Money


@dataclasses.dataclass(kw_only=True)
class NextInvoiceChange(BaseModel):
    """The next invoice, before and after the offer, tax excluded."""

    after: Money

    before: Money
