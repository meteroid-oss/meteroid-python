# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .limit_counted_by import LimitCountedBy, LimitCountedByLiteral


@dataclasses.dataclass(kw_only=True)
class FeatureLimitSpec(BaseModel):
    """How a `LIMIT` feature is counted."""

    counted_by: LimitCountedBy

    credit_unit_id: str | None = None
    """`CREDITS` only."""

    metric_id: str | None = None


class _FeatureLimitSpecParamRequired(t.TypedDict):
    counted_by: LimitCountedBy | LimitCountedByLiteral


class FeatureLimitSpecParam(_FeatureLimitSpecParamRequired, total=False):
    """The JSON of :class:`FeatureLimitSpec` as a dict, keyed by its JSON names: methods take either."""

    credit_unit_id: str | None
    """`CREDITS` only."""

    metric_id: str | None
