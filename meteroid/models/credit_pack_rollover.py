# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .credit_pack_expiry import CreditPackExpiry, CreditPackExpiryParam


@dataclasses.dataclass(kw_only=True)
class CreditPackRollover(BaseModel):
    """Unspent included credit carried once into a new grant when it expires, spent before the next
    period's credit."""

    expiry: CreditPackExpiry
    """Term of the rolled credit from the original expiry: DAY or MONTH."""

    max_amount: Decimal | None = None
    """Cap per pack, in the pack's credit; absent carries all that is left."""


class _CreditPackRolloverParamRequired(t.TypedDict):
    expiry: CreditPackExpiry | CreditPackExpiryParam
    """Term of the rolled credit from the original expiry: DAY or MONTH."""


class CreditPackRolloverParam(_CreditPackRolloverParamRequired, total=False):
    """The JSON of :class:`CreditPackRollover` as a dict, keyed by its JSON names: methods take either."""

    max_amount: Decimal | None
    """Cap per pack, in the pack's credit; absent carries all that is left."""
