# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .expiry_unit import ExpiryUnit, ExpiryUnitLiteral


@dataclasses.dataclass(kw_only=True)
class Expiry(BaseModel):
    """When granted credit expires: so many days or months after it is granted, or at the end of
    the period invoiced."""

    unit: ExpiryUnit
    """Days, months, or the billing period."""

    value: int | None = None
    """How many days or months; required with them, refused with `billing_period`."""


class _ExpiryParamRequired(t.TypedDict):
    unit: ExpiryUnit | ExpiryUnitLiteral | str
    """Days, months, or the billing period."""


class ExpiryParam(_ExpiryParamRequired, total=False):
    """The JSON of :class:`Expiry` as a dict, keyed by its JSON names: methods take either."""

    value: int | None
    """How many days or months; required with them, refused with `billing_period`."""
