# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class PhaseMinimumEndedVariant(BaseModel):
    """No minimum from the phase's start."""

    type: t.Literal["ended"] = "ended"


class PhaseMinimumEndedVariantParam(t.TypedDict):
    """The JSON of :class:`PhaseMinimumEndedVariant` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["ended"]
