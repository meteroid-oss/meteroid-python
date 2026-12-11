# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .when import When, WhenParam


@dataclasses.dataclass(kw_only=True)
class EndTermEarlyInput(BaseModel):
    """An operator ending a contract term before the day it lets the subscription end."""

    reason: str
    """Why the term ends early, 1 to 500 characters; kept with the cancellation and recorded on
    the subscription's activity."""

    refund_unused: bool | None = None
    """Give back the unused time billed in advance for the period it ends in, which an early
    ending keeps otherwise."""

    waive_charges: bool | None = None
    """Bill neither the early-termination fee nor the milestones of the payment schedule not
    billed yet."""

    when: When | WhenParam | None | Unset = UNSET
    """Required: `immediate`, `period_end` or `date`, as a cancellation's."""


class _EndTermEarlyInputParamRequired(t.TypedDict):
    reason: str
    """Why the term ends early, 1 to 500 characters; kept with the cancellation and recorded on
    the subscription's activity."""


class EndTermEarlyInputParam(_EndTermEarlyInputParamRequired, total=False):
    """The JSON of :class:`EndTermEarlyInput` as a dict, keyed by its JSON names: methods take either."""

    refund_unused: bool
    """Give back the unused time billed in advance for the period it ends in, which an early
    ending keeps otherwise."""

    waive_charges: bool
    """Bill neither the early-termination fee nor the milestones of the payment schedule not
    billed yet."""

    when: When | WhenParam | None
    """Required: `immediate`, `period_end` or `date`, as a cancellation's."""
