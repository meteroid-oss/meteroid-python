# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class UpdateRetentionReason(BaseModel):
    """A merge patch of a reason: a field left out is unchanged, `offer: null` makes none."""

    label: str | None | Unset = UNSET

    offer: str | None | Unset = UNSET


class UpdateRetentionReasonParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdateRetentionReason` as a dict, keyed by its JSON names: methods take either."""

    label: str | None

    offer: str | None
