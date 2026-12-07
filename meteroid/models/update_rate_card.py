# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .unmatched import Unmatched, UnmatchedLiteral


@dataclasses.dataclass(kw_only=True)
class UpdateRateCard(BaseModel):
    """A merge patch of what a card may change: its name and what unmatched usage does."""

    name: str | None | Unset = UNSET

    on_unmatched: Unmatched | UnmatchedLiteral | str | None | Unset = UNSET
    """What usage no key matches does from then on."""


class UpdateRateCardParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdateRateCard` as a dict, keyed by its JSON names: methods take either."""

    name: str | None

    on_unmatched: Unmatched | UnmatchedLiteral | str | None
    """What usage no key matches does from then on."""
