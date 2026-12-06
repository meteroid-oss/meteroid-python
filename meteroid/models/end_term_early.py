# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class EndTermEarly(BaseModel):
    """An operator ending a contract term before the day it lets the subscription end."""

    reason: str
    """Why the term ends early, 1 to 500 characters."""

    refund_unused: bool | None = None
    """Give back the unused time billed in advance for the period it ends in, which an early
    ending keeps otherwise."""

    waive_charges: bool | None = None
    """Bill neither the early-termination fee nor the milestones of the payment schedule not
    billed yet."""


class _EndTermEarlyParamRequired(t.TypedDict):
    reason: str
    """Why the term ends early, 1 to 500 characters."""


class EndTermEarlyParam(_EndTermEarlyParamRequired, total=False):
    """The JSON of :class:`EndTermEarly` as a dict, keyed by its JSON names: methods take either."""

    refund_unused: bool
    """Give back the unused time billed in advance for the period it ends in, which an early
    ending keeps otherwise."""

    waive_charges: bool
    """Bill neither the early-termination fee nor the milestones of the payment schedule not
    billed yet."""
