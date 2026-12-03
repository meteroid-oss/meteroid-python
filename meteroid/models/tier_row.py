# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class TierRow(BaseModel):
    """The `TierRow` object."""

    first_unit: int

    rate: Decimal

    flat_cap: Decimal | None = None

    flat_fee: Decimal | None = None


class _TierRowParamRequired(t.TypedDict):
    first_unit: int

    rate: Decimal


class TierRowParam(_TierRowParamRequired, total=False):
    """The JSON of :class:`TierRow` as a dict, keyed by its JSON names: methods take either."""

    flat_cap: Decimal | None

    flat_fee: Decimal | None
