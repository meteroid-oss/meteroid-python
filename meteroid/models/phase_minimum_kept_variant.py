# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class PhaseMinimumKeptVariant(BaseModel):
    """The one before stays."""

    type: t.Literal["kept"] = "kept"


class PhaseMinimumKeptVariantParam(t.TypedDict):
    """The JSON of :class:`PhaseMinimumKeptVariant` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["kept"]
