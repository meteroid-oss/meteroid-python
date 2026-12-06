# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .retention_offer_definition import RetentionOfferDefinition


@dataclasses.dataclass(kw_only=True)
class RetentionOfferList(BaseModel):
    """The tenant's retention offers, newest first; never paged (a flow has a handful)."""

    data: list[RetentionOfferDefinition]
