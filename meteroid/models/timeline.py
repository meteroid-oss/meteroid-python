# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .dated_add_on import DatedAddOn
    from .dated_discount import DatedDiscount
    from .phase import Phase
    from .projection_out import ProjectionOut
    from .term import Term


@dataclasses.dataclass(kw_only=True)
class Timeline(BaseModel):
    """The `Timeline` object."""

    add_ons: list[DatedAddOn]

    discounts: list[DatedDiscount]

    phases: list[Phase]
    """In order; a creation's phase at offset 0 included, from the billing start."""

    projection: ProjectionOut

    term: Term | None
