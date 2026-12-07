# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class CreateRetentionReason(BaseModel):
    """A reason, last in the flow; 20 live at most."""

    label: str
    """1 to 120 characters."""

    offer: str | None | Unset = UNSET
    """A live retention offer, by its id (`rofr_…`); none: the customer confirms the cancellation."""


class _CreateRetentionReasonParamRequired(t.TypedDict):
    label: str
    """1 to 120 characters."""


class CreateRetentionReasonParam(_CreateRetentionReasonParamRequired, total=False):
    """The JSON of :class:`CreateRetentionReason` as a dict, keyed by its JSON names: methods take either."""

    offer: str | None
    """A live retention offer, by its id (`rofr_…`); none: the customer confirms the cancellation."""
