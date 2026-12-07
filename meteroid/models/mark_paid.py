# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class MarkPaid(BaseModel):
    """The whole amount due received outside Meteroid."""

    paid_at: datetime | None | Unset = UNSET
    """When it was received, at most a day ahead; now when left out."""

    reference: str | None | Unset = UNSET
    """The transfer's reference."""


class MarkPaidParam(t.TypedDict, total=False):
    """The JSON of :class:`MarkPaid` as a dict, keyed by its JSON names: methods take either."""

    paid_at: datetime | None
    """When it was received, at most a day ahead; now when left out."""

    reference: str | None
    """The transfer's reference."""
