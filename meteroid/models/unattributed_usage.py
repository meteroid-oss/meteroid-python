# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .unattributed_metric_usage import UnattributedMetricUsage


@dataclasses.dataclass(kw_only=True)
class UnattributedUsage(BaseModel):
    """A customer's usage over `[from, to)` that no subscription bills."""

    _JSON_KEYS: t.ClassVar[t.Mapping[str, str]] = {
        "from_": "from",
    }

    from_: datetime
    """The start, inclusive."""

    metrics: list[UnattributedMetricUsage]
    """The stretches of usage no subscription bills, by metric."""

    to: datetime
    """The end, exclusive."""
