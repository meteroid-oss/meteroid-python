# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class RateRemoval(BaseModel):
    """A key to remove from the batch's day: its usage is then rated by the other keys it matches,
    or is unmatched. Its rates scheduled after that day are withdrawn."""

    key: list[str]
    """The key as its rates were set."""

    currency: str | None | Unset = UNSET
    """The currency it is removed in, on a money card; left out on a credit unit card."""


class _RateRemovalParamRequired(t.TypedDict):
    key: list[str]
    """The key as its rates were set."""


class RateRemovalParam(_RateRemovalParamRequired, total=False):
    """The JSON of :class:`RateRemoval` as a dict, keyed by its JSON names: methods take either."""

    currency: str | None
    """The currency it is removed in, on a money card; left out on a credit unit card."""
