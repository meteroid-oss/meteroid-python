# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .document_coupon import DocumentCoupon
    from .document_line import DocumentLine
    from .document_tax import DocumentTax
    from .document_type import DocumentType


@dataclasses.dataclass(kw_only=True)
class Document(BaseModel):
    """A document a change issues, its amounts in minor units, its lines as an invoice's read."""

    currency: str
    """ISO 4217."""

    lines: list[DocumentLine]
    """Its lines, as an invoice's read."""

    total: int
    """The total, tax included, in minor units."""

    type: DocumentType
    """What the document is."""

    amount_due: int | None = None
    """What is left to pay once the customer's credit applies, in minor units."""

    coupons: list[DocumentCoupon] | None = None
    """The coupons it applies; absent when none."""

    discount: int | None = None
    """What discounts and coupons take off, in minor units."""

    subtotal: int | None = None
    """The lines' total before discounts, credit and tax, in minor units."""

    tax: int | None = None
    """The tax, in minor units."""

    taxes: list[DocumentTax] | None = None
    """Its tax by rate; absent when it has none."""
