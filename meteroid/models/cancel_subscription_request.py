# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class CancelSubscriptionRequest(BaseModel):
    """The `CancelSubscriptionRequest` object."""

    effective_date: date | None | Unset = UNSET
    """If not provided, the cancellation will be effective at the end of the current billing or committed period."""

    reason: str | None | Unset = UNSET


class CancelSubscriptionRequestParam(t.TypedDict, total=False):
    """The JSON of :class:`CancelSubscriptionRequest` as a dict, keyed by its JSON names: methods take either."""

    effective_date: date | None
    """If not provided, the cancellation will be effective at the end of the current billing or committed period."""

    reason: str | None
