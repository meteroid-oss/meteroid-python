# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .retention_offer_kind import RetentionOfferKind


@dataclasses.dataclass(kw_only=True)
class RetentionOffer(BaseModel):
    """An offer of the cancel flow, as the customer was shown it."""

    kind: RetentionOfferKind

    title: str | None = None
