# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .retention_reason import RetentionReason


@dataclasses.dataclass(kw_only=True)
class RetentionReasonList(BaseModel):
    """The tenant's reasons in the flow's order, the archived after; never paged (20 live at most)."""

    data: list[RetentionReason]
