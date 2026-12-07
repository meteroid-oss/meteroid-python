# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .cost_bucket import CostBucket
    from .granularity import Granularity
    from .metric_ref import MetricRef


@dataclasses.dataclass(kw_only=True)
class UsageCosts(BaseModel):
    """A metric's usage and cost per bucket over `[from, to)`, cut at UTC boundaries, within the
    billing periods pricing it."""

    _JSON_KEYS: t.ClassVar[t.Mapping[str, str]] = {
        "from_": "from",
    }

    buckets: list[CostBucket]
    """The buckets, oldest first."""

    from_: datetime
    """The start, inclusive."""

    granularity: Granularity
    """How long each bucket is."""

    metric: MetricRef
    """The metric."""

    to: datetime
    """The end, exclusive."""
