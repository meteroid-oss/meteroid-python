# this file is @generated
from __future__ import annotations

import dataclasses
import datetime as _datetime
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .projected_line import ProjectedLine


@dataclasses.dataclass(kw_only=True)
class ProjectedInvoice(BaseModel):
    """The `ProjectedInvoice` object."""

    date: _datetime.date

    lines: list[ProjectedLine]

    total: int
    """Minor units, before tax and credits."""
