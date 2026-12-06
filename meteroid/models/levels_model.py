# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .level import Level, LevelParam


@dataclasses.dataclass(kw_only=True)
class LevelsModel(BaseModel):
    """Levels a buyer picks between, fewest units first."""

    levels: list[Level]
    """1 to 100 levels, `included` strictly ascending."""

    type: t.Literal["levels"] = "levels"
    """`levels`: names this variant of `PriceModel`."""


class LevelsModelParam(t.TypedDict):
    """The JSON of :class:`LevelsModel` as a dict, keyed by its JSON names: methods take either."""

    levels: t.Sequence[Level | LevelParam]
    """1 to 100 levels, `included` strictly ascending."""

    type: t.Literal["levels"]
    """`levels`: names this variant of `PriceModel`."""
