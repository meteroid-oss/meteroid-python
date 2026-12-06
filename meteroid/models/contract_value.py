# this file is @generated
from __future__ import annotations

import dataclasses

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class ContractValue(BaseModel):
    """What the subscription the quote converts to is worth, in minor units, before tax and usage."""

    annual: int
    """A year's worth of `total`."""

    committed_total: int
    """`total` with the minimum commitments' shortfalls at no usage."""

    months: int
    """The months valued: the term, else at least the first year and the last phase's."""

    phases: list[int | None]
    """By phase of the price schedule; none for an open-ended last phase."""

    total: int

    years: list[int]
    """By contract year from the start; the last one may be partial."""

    term_months: int | None = None
    """From its start to its end; absent when it has none."""
