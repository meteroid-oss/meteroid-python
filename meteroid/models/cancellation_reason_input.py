# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class CancellationReasonInput(BaseModel):
    """The reason the customer gives."""

    reason: str
    """One of the session's `reasons`."""

    comment: str | None | Unset = UNSET
    """What the customer wrote, at most 2000 characters."""


class _CancellationReasonInputParamRequired(t.TypedDict):
    reason: str
    """One of the session's `reasons`."""


class CancellationReasonInputParam(_CancellationReasonInputParamRequired, total=False):
    """The JSON of :class:`CancellationReasonInput` as a dict, keyed by its JSON names: methods take either."""

    comment: str | None
    """What the customer wrote, at most 2000 characters."""
