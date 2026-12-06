# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class EstimateUsage(BaseModel):
    """An event to price without ingesting it."""

    code: str
    """The event code (`api_calls`): every metric of this code the subscription bills prices it."""

    properties: dict[str, str | float | bool] | None = None
    """As ingested: what metrics filter, group and aggregate by."""

    timestamp: datetime | None | Unset = UNSET
    """RFC 3339, within the subscription's current period; now when left out."""


class _EstimateUsageParamRequired(t.TypedDict):
    code: str
    """The event code (`api_calls`): every metric of this code the subscription bills prices it."""


class EstimateUsageParam(_EstimateUsageParamRequired, total=False):
    """The JSON of :class:`EstimateUsage` as a dict, keyed by its JSON names: methods take either."""

    properties: dict[str, str | float | bool]
    """As ingested: what metrics filter, group and aggregate by."""

    timestamp: datetime | None
    """RFC 3339, within the subscription's current period; now when left out."""
