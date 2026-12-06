# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class TimelineOpRemoveVariant(BaseModel):
    """A dated add-on or discount withdrawn before it starts, by its id (`tli_…`)."""

    id: str

    type: t.Literal["remove"] = "remove"


class TimelineOpRemoveVariantParam(t.TypedDict):
    """The JSON of :class:`TimelineOpRemoveVariant` as a dict, keyed by its JSON names: methods take either."""

    id: str

    type: t.Literal["remove"]
