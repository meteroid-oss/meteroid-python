# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class CreditedSubLine(BaseModel):
    """A sub-line of an invoice line credited: how many of its units."""

    quantity: Decimal
    """Units of the sub-line credited, positive, as a decimal string."""

    sub_line: str
    """The sub-line, by its `id` (`lines[].sub_lines[].id` of the invoice)."""


class CreditedSubLineParam(t.TypedDict):
    """The JSON of :class:`CreditedSubLine` as a dict, keyed by its JSON names: methods take either."""

    quantity: Decimal
    """Units of the sub-line credited, positive, as a decimal string."""

    sub_line: str
    """The sub-line, by its `id` (`lines[].sub_lines[].id` of the invoice)."""
