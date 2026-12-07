# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .quote_trial_at_end import QuoteTrialAtEnd, QuoteTrialAtEndParam


@dataclasses.dataclass(kw_only=True)
class QuoteTrial(BaseModel):
    """The trial the subscription starts with: `days` free, with the features of `features_of`
    (a plan, by code or id) when named."""

    days: int
    """1 to 3650."""

    at_end: QuoteTrialAtEnd | None = None
    """What its end does; `convert` when left out."""

    features_of: str | None = None


class _QuoteTrialParamRequired(t.TypedDict):
    days: int
    """1 to 3650."""


class QuoteTrialParam(_QuoteTrialParamRequired, total=False):
    """The JSON of :class:`QuoteTrial` as a dict, keyed by its JSON names: methods take either."""

    at_end: QuoteTrialAtEnd | QuoteTrialAtEndParam
    """What its end does; `convert` when left out."""

    features_of: str
