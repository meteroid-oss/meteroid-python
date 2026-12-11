# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .when import When, WhenParam


@dataclasses.dataclass(kw_only=True)
class CancelSubscription(BaseModel):
    """A cancellation of the subscription."""

    reason: str | None | Unset = UNSET
    """Why it is cancelled, kept with the cancellation; blank reads as none."""

    when: When | WhenParam | None | Unset = UNSET
    """Required: `immediate`, `period_end` or `date` (today or later, not after the
    subscription's own end)."""


class CancelSubscriptionParam(t.TypedDict, total=False):
    """The JSON of :class:`CancelSubscription` as a dict, keyed by its JSON names: methods take either."""

    reason: str | None
    """Why it is cancelled, kept with the cancellation; blank reads as none."""

    when: When | WhenParam | None
    """Required: `immediate`, `period_end` or `date` (today or later, not after the
    subscription's own end)."""
