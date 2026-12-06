# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class ReportMilestone(BaseModel):
    """A milestone your product reports."""

    code: str
    """The code of one of your `reported` milestones."""

    idempotency_key: str | None | Unset = UNSET
    """Kept with the stamp, for your own reconciliation."""

    occurred_at: str | None | Unset = UNSET
    """When it happened (RFC 3339); now when left out. Not in the future."""

    properties: dict[str, t.Any] | None | Unset = UNSET
    """Kept with the stamp."""


class _ReportMilestoneParamRequired(t.TypedDict):
    code: str
    """The code of one of your `reported` milestones."""


class ReportMilestoneParam(_ReportMilestoneParamRequired, total=False):
    """The JSON of :class:`ReportMilestone` as a dict, keyed by its JSON names: methods take either."""

    idempotency_key: str | None
    """Kept with the stamp, for your own reconciliation."""

    occurred_at: str | None
    """When it happened (RFC 3339); now when left out. Not in the future."""

    properties: dict[str, t.Any] | None
    """Kept with the stamp."""
