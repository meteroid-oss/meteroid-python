# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .card_level import CardLevel
    from .levels_more import LevelsMore
    from .metric_measure import MetricMeasure


@dataclasses.dataclass(kw_only=True)
class CardLevels(BaseModel):
    """The usage levels a visitor picks between."""

    levels: list[CardLevel]
    """By the usage they include, smallest first."""

    measures: MetricMeasure
    """What its metric measures: for money, a level is an amount in the page's currency and its
    overage rate a share of the amount past it."""

    name: str
    """The charge's name."""

    metric_name: str | None = None
    """What the charge counts, as its metric names it."""

    more: LevelsMore | None = None
    """A last stop past the largest level, sold by contacting sales; none when the ladder sells
    nothing so."""

    unit_plural: str | None = None
    """The metric's unit, for several ("tokens")."""

    unit_singular: str | None = None
    """The metric's unit, for one ("token")."""
