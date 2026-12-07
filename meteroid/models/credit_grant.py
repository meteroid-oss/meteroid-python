# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .expiry import Expiry, ExpiryParam
    from .rollover import Rollover, RolloverParam


@dataclasses.dataclass(kw_only=True)
class CreditGrant(BaseModel):
    """The credit one unit of a credit pack grants once paid."""

    amount_decimal: Decimal
    """Positive, a decimal string in the price's currency (major unit), or in `credit_unit`
    when set."""

    credit_unit: str | None = None
    """The credit unit granted, by code or id; responses name it by code. Left out: credit in the
    price's currency."""

    expires_after: Expiry | None = None
    """When the granted credit expires; none: never."""

    products: list[str] | None = None
    """The products whose charges the credit pays, by code or id; responses name them by code.
    Empty pays for any. Not for credit units."""

    rollover: Rollover | None = None
    """What is left at expiry carried into a new grant; none: nothing carries."""


class _CreditGrantParamRequired(t.TypedDict):
    amount_decimal: Decimal
    """Positive, a decimal string in the price's currency (major unit), or in `credit_unit`
    when set."""


class CreditGrantParam(_CreditGrantParamRequired, total=False):
    """The JSON of :class:`CreditGrant` as a dict, keyed by its JSON names: methods take either."""

    credit_unit: str | None
    """The credit unit granted, by code or id; responses name it by code. Left out: credit in the
    price's currency."""

    expires_after: Expiry | ExpiryParam | None
    """When the granted credit expires; none: never."""

    products: list[str]
    """The products whose charges the credit pays, by code or id; responses name them by code.
    Empty pays for any. Not for credit units."""

    rollover: Rollover | RolloverParam | None
    """What is left at expiry carried into a new grant; none: nothing carries."""
