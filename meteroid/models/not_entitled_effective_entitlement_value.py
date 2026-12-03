# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class NotEntitledEffectiveEntitlementValue(BaseModel):
    """A value feature the customer isn't entitled to, or one read without the resource it needs."""

    type: t.Literal["NOT_ENTITLED"] = "NOT_ENTITLED"
