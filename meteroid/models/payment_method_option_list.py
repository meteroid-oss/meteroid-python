# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .payment_method_option import PaymentMethodOption


@dataclasses.dataclass(kw_only=True)
class PaymentMethodOptionList(BaseModel):
    """The `PaymentMethodOptionList` object."""

    data: list[PaymentMethodOption]
    """Only the types offered; none when the customer pays by bank transfer only."""
