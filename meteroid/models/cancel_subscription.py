# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .end_term_early import EndTermEarly, EndTermEarlyParam
    from .when import When, WhenParam


@dataclasses.dataclass(kw_only=True)
class CancelSubscription(BaseModel):
    """A cancellation of the subscription."""

    end_term_early: EndTermEarly | EndTermEarlyParam | None | Unset = UNSET
    """Ends the contract term early: a cancellation dated before the first day its term lets
    the subscription end, which a lock-in (`at_term_end`) refuses without it (`409`).
    Recorded with its reason on the subscription's activity. Refused when the term lets the
    subscription end then (`422`)."""

    reason: str | None | Unset = UNSET
    """Why it is cancelled, kept with the cancellation; blank reads as none (`end_term_early`'s
    reason then)."""

    when: When | WhenParam | None | Unset = UNSET
    """Required: `immediate`, `period_end` or `date` (today or later, not after the
    subscription's own end)."""


class CancelSubscriptionParam(t.TypedDict, total=False):
    """The JSON of :class:`CancelSubscription` as a dict, keyed by its JSON names: methods take either."""

    end_term_early: EndTermEarly | EndTermEarlyParam | None
    """Ends the contract term early: a cancellation dated before the first day its term lets
    the subscription end, which a lock-in (`at_term_end`) refuses without it (`409`).
    Recorded with its reason on the subscription's activity. Refused when the term lets the
    subscription end then (`422`)."""

    reason: str | None
    """Why it is cancelled, kept with the cancellation; blank reads as none (`end_term_early`'s
    reason then)."""

    when: When | WhenParam | None
    """Required: `immediate`, `period_end` or `date` (today or later, not after the
    subscription's own end)."""
