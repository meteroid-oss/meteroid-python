# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .metric_usage import MetricUsage
    from .usage_amount import UsageAmount


@dataclasses.dataclass(kw_only=True)
class UsageReport(BaseModel):
    """Usage by metric over `[from, to)`."""

    _JSON_KEYS: t.ClassVar[t.Mapping[str, str]] = {
        "from_": "from",
    }

    from_: datetime
    """The start, inclusive."""

    metrics: list[MetricUsage]
    """The usage of each metric."""

    to: datetime
    """The end, exclusive."""

    computed_at: datetime | None = None
    """On a subscription's current period only: when the reading, quantities included, was
    computed; it is shared for up to 30 seconds."""

    projected_totals: list[UsageAmount] | None = None
    """Beta: the metrics' projected costs added up; absent unless every metric has one."""

    totals: list[UsageAmount] | None = None
    """Beta: the metrics' costs added up, per currency or credit unit."""
