# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .credited_sub_line import CreditedSubLine, CreditedSubLineParam


@dataclasses.dataclass(kw_only=True)
class CreditedLine(BaseModel):
    """An invoice line credited, by exactly one of `quantity`, `amount` and `sub_lines`."""

    line: str
    """The invoice line, by its `id` (`lines[].id` of the invoice)."""

    amount: int | None | Unset = UNSET
    """An amount credited before tax, in minor units, at most what is left of the line: for a
    line no unit price expresses (a minimum's shortfall, usage priced in credits)."""

    quantity: Decimal | None | Unset = UNSET
    """Units credited at the line's unit price; a line priced by tiers, a volume or a package
    credits what its model priced less what it prices the units kept. The note's line keeps
    the invoice line's `quantity` and reads the rate that amounts to: 2 of 3 units at 11.99
    read `quantity` 3 at `unit_price` 7.99333…, 23.98 in all."""

    sub_lines: t.Sequence[CreditedSubLine | CreditedSubLineParam] | None = None
    """Sub-lines credited; the line's other sub-lines are not."""


class _CreditedLineParamRequired(t.TypedDict):
    line: str
    """The invoice line, by its `id` (`lines[].id` of the invoice)."""


class CreditedLineParam(_CreditedLineParamRequired, total=False):
    """The JSON of :class:`CreditedLine` as a dict, keyed by its JSON names: methods take either."""

    amount: int | None
    """An amount credited before tax, in minor units, at most what is left of the line: for a
    line no unit price expresses (a minimum's shortfall, usage priced in credits)."""

    quantity: Decimal | None
    """Units credited at the line's unit price; a line priced by tiers, a volume or a package
    credits what its model priced less what it prices the units kept. The note's line keeps
    the invoice line's `quantity` and reads the rate that amounts to: 2 of 3 units at 11.99
    read `quantity` 3 at `unit_price` 7.99333…, 23.98 in all."""

    sub_lines: t.Sequence[CreditedSubLine | CreditedSubLineParam]
    """Sub-lines credited; the line's other sub-lines are not."""
