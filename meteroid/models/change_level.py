# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .when import When, WhenParam


@dataclasses.dataclass(kw_only=True)
class ChangeLevel(BaseModel):
    """A move of a usage-levels charge to another of its levels."""

    included: Decimal
    """The usage the level includes, one of the charge's levels."""

    when: When | WhenParam | None | Unset = UNSET
    """A higher level applies `immediate`, a lower one at `period_end`; checked when sent, and
    as the direction says when left out."""


class _ChangeLevelParamRequired(t.TypedDict):
    included: Decimal
    """The usage the level includes, one of the charge's levels."""


class ChangeLevelParam(_ChangeLevelParamRequired, total=False):
    """The JSON of :class:`ChangeLevel` as a dict, keyed by its JSON names: methods take either."""

    when: When | WhenParam | None
    """A higher level applies `immediate`, a lower one at `period_end`; checked when sent, and
    as the direction says when left out."""
