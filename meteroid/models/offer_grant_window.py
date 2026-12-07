# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .duration import Duration
    from .offer_grant_from import OfferGrantFrom


@dataclasses.dataclass(kw_only=True)
class OfferGrantWindow(BaseModel):
    """When a grant applies on a subscription: from `from`, for `duration`. `invoices` is how the
    grants of coupons made before durations in months read."""

    _JSON_KEYS: t.ClassVar[t.Mapping[str, str]] = {
        "from_": "from",
    }

    duration: Duration

    from_: OfferGrantFrom
