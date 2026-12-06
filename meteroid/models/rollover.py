# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .expiry import Expiry, ExpiryParam


@dataclasses.dataclass(kw_only=True)
class Rollover(BaseModel):
    """Included credit left at expiry, carried once into a new grant."""

    expires_after: Expiry
    """When the rolled-over credit expires."""

    max_amount_decimal: Decimal | None = None
    """Cap per rolled grant, positive, a decimal string in the grant's currency (major unit) or
    credit unit; none carries all that is left."""


class _RolloverParamRequired(t.TypedDict):
    expires_after: Expiry | ExpiryParam
    """When the rolled-over credit expires."""


class RolloverParam(_RolloverParamRequired, total=False):
    """The JSON of :class:`Rollover` as a dict, keyed by its JSON names: methods take either."""

    max_amount_decimal: Decimal | None
    """Cap per rolled grant, positive, a decimal string in the grant's currency (major unit) or
    credit unit; none carries all that is left."""
