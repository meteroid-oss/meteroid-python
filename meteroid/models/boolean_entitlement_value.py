# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class BooleanEntitlementValue(BaseModel):
    """The `BooleanEntitlementValue` object."""

    enabled: bool

    type: t.Literal["BOOLEAN"] = "BOOLEAN"


class BooleanEntitlementValueParam(t.TypedDict):
    """The JSON of :class:`BooleanEntitlementValue` as a dict, keyed by its JSON names: methods take either."""

    enabled: bool

    type: t.Literal["BOOLEAN"]
