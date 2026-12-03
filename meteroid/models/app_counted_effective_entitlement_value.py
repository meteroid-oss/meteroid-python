# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class AppCountedEffectiveEntitlementValue(BaseModel):
    """A limit counted by your app: its value and the count reported."""

    enabled: bool

    type: t.Literal["APP_COUNTED"] = "APP_COUNTED"

    limit: Decimal | None = None

    used: Decimal | None = None
